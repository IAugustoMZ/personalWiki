"""Register chat-approved generate-questions items directly in the timesheet SQLite database.

This is the CLI alternative to POST /learning/questions/import (ADR-009). It writes the same rows
the endpoint writes: one learning_question row per item (difficulty upper-cased, source 'LLM',
explanation stored) plus four learning_choice rows, the correct one flagged.

Usage:
    # Dry run (default): validates the round and shows what would be written. Touches nothing.
    python questions/register_questions.py questions/<round>.json --approve 1 3 6 --topic-id 53

    # Create the topic first (under an existing subcategory), then insert the approved items.
    python questions/register_questions.py questions/<round>.json --approve all \
        --new-topic "Modelagem, Implementação e Governança de Data Warehouses" --subcategory-id 20 --apply

Exit codes: 0 success or dry run, 1 validation or lookup failure, 2 database error (nothing written).

Safety:
- Dry run unless --apply is passed.
- With --apply, the database is copied next to itself (personal_organizer.before-register-<UTC>.db)
  before the first write, and all writes happen in one transaction.
- Items whose normalized stem already exists in the topic are skipped, as the endpoint does.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sqlite3
import sys
from pathlib import Path

QUESTIONS_DIR = Path(__file__).resolve().parent
REPO_ROOT = QUESTIONS_DIR.parent
sys.path.insert(0, str(QUESTIONS_DIR))

import validate_questions as vq  # noqa: E402  (shared rules, imported after sys.path set)

#: Timesheet repo sits beside the Projects folder that holds this wiki: .../Projects/timesheet_appointment.
DEFAULT_DB = (
    REPO_ROOT.parent.parent
    / "timesheet_appointment"
    / "personal_organizer_back"
    / "database"
    / "personal_organizer.db"
)
DEFAULT_TENANT = "local"
DEFAULT_OWNER = "local:personal-organizer"
LETTERS = ("A", "B", "C", "D")
SOURCE_LLM = "LLM"


class RegisterError(RuntimeError):
    """Raised for input or lookup problems that must stop the run before any write."""


def normalize_stem(text: str) -> str:
    """Return the duplicate-detection key used by the import endpoint (whitespace-collapsed, lower-cased).

    Args:
        text: Question text as stored or submitted.

    Returns:
        The normalized stem.
    """
    return re.sub(r"\s+", " ", text).strip().lower()


def parse_approvals(tokens: list[str], available: list[int]) -> list[int]:
    """Turn the --approve tokens into a sorted list of question numbers.

    Args:
        tokens: Either ['all'] or numbers, separated by spaces or commas.
        available: Question numbers present in the round.

    Returns:
        Sorted approved numbers.

    Raises:
        RegisterError: When a number is not in the round or the list is empty.
    """
    joined = " ".join(tokens).strip().lower()
    if joined == "all":
        return sorted(available)
    numbers = sorted({int(part) for part in re.split(r"[\s,]+", joined) if part})
    if not numbers:
        raise RegisterError("--approve needs at least one question number, or 'all'.")
    unknown = sorted(set(numbers) - set(available))
    if unknown:
        raise RegisterError(f"--approve names numbers that are not in the round: {unknown}")
    return numbers


def utc_now_text() -> str:
    """Return the current UTC time in the format the timesheet tables already use.

    Returns:
        Timestamp such as '2026-12-14 09:30:00'.
    """
    return dt.datetime.now(dt.timezone.utc).replace(tzinfo=None).isoformat(sep=" ", timespec="seconds")


def load_round(path: Path) -> dict:
    """Read a round file and run the item-level checks (no flavor counts, since the approved subset is partial).

    Args:
        path: Path to the round JSON.

    Returns:
        The parsed round.

    Raises:
        RegisterError: When the file is unreadable or fails validation.
    """
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RegisterError(f"cannot read round file {path}: {exc}") from exc
    errors = vq.validate(data, per_flavor=None)
    if errors:
        raise RegisterError("round fails validation:\n  " + "\n  ".join(errors))
    return data


def backup_database(db: Path) -> Path:
    """Copy the database beside itself before the first write.

    Args:
        db: Path to the live SQLite file.

    Returns:
        Path of the backup copy.
    """
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%d%H%M%S")
    target = db.with_name(f"{db.stem}.before-register-{stamp}{db.suffix}")
    source = sqlite3.connect(db)
    try:
        destination = sqlite3.connect(target)
        try:
            source.backup(destination)
        finally:
            destination.close()
    finally:
        source.close()
    return target


def resolve_topic(conn: sqlite3.Connection, args: argparse.Namespace, tenant: str) -> tuple[int | None, str]:
    """Find the existing topic, or describe the one to create (no write happens here).

    Args:
        conn: Open connection.
        args: Parsed command-line arguments.
        tenant: Tenant id to scope the lookup.

    Returns:
        (topic_id, topic_name). topic_id is None when the topic will be created on apply.

    Raises:
        RegisterError: When the topic or subcategory is missing, or the name already exists.
    """
    if args.topic_id is not None:
        row = conn.execute(
            "SELECT id, name FROM learning_subsubcategory WHERE id = ? AND tenant_id = ?",
            (args.topic_id, tenant),
        ).fetchone()
        if row is None:
            raise RegisterError(f"topic id={args.topic_id} not found for tenant '{tenant}'.")
        return row[0], row[1]

    if args.subcategory_id is None:
        raise RegisterError("--new-topic needs --subcategory-id (the parent subcategory).")
    parent = conn.execute(
        "SELECT name FROM learning_subcategory WHERE id = ? AND tenant_id = ?",
        (args.subcategory_id, tenant),
    ).fetchone()
    if parent is None:
        raise RegisterError(f"subcategory id={args.subcategory_id} not found for tenant '{tenant}'.")
    clash = conn.execute(
        "SELECT id FROM learning_subsubcategory WHERE subcategory_id = ? AND name = ? AND tenant_id = ?",
        (args.subcategory_id, args.new_topic, tenant),
    ).fetchone()
    if clash is not None:
        raise RegisterError(
            f"a topic named '{args.new_topic}' already exists in subcategory {args.subcategory_id} "
            f"(id={clash[0]}); use --topic-id {clash[0]} instead."
        )
    return None, args.new_topic


def register(args: argparse.Namespace) -> dict:
    """Run one registration: validate, resolve the topic, skip duplicates, insert (or only report on dry run).

    Args:
        args: Parsed command-line arguments.

    Returns:
        A summary with the topic id, inserted items and skipped items.

    Raises:
        RegisterError: For input or lookup problems, before any write.
        sqlite3.Error: For database failures; the transaction is rolled back.
    """
    round_path = Path(args.round)
    data = load_round(round_path)
    by_number = {q["number"]: q for q in data["questions"]}
    approved = parse_approvals(args.approve, list(by_number))

    if (args.topic_id is None) == (args.new_topic is None):
        raise RegisterError("give exactly one of --topic-id or --new-topic.")

    db = Path(args.db)
    if not db.exists():
        raise RegisterError(f"database not found: {db}")

    conn = sqlite3.connect(db, isolation_level=None)  # explicit BEGIN/COMMIT below
    conn.execute("PRAGMA foreign_keys = ON")
    try:
        topic_id, topic_name = resolve_topic(conn, args, args.tenant)
        existing = set()
        if topic_id is not None:
            existing = {
                normalize_stem(text)
                for (text,) in conn.execute(
                    "SELECT text FROM learning_question "
                    "WHERE subsubcategory_id = ? AND tenant_id = ? AND owner_subject = ?",
                    (topic_id, args.tenant, args.owner),
                )
            }

        plan_inserted: list[dict] = []
        plan_skipped: list[dict] = []
        seen: set[str] = set()
        to_write = []
        for number in approved:
            item = by_number[number]
            stem = normalize_stem(item["question_text"])
            if stem in existing:
                plan_skipped.append({"number": number, "reason": "already in this topic"})
            elif stem in seen:
                plan_skipped.append({"number": number, "reason": "duplicate within this round"})
            else:
                seen.add(stem)
                to_write.append(item)

        if not args.apply:
            return {
                "mode": "dry-run",
                "topic_id": topic_id,
                "topic_name": topic_name,
                "would_insert": [q["number"] for q in to_write],
                "skipped": plan_skipped,
            }

        backup = backup_database(db)
        conn.execute("BEGIN IMMEDIATE")
        try:
            if topic_id is None:
                cursor = conn.execute(
                    "INSERT INTO learning_subsubcategory (name, subcategory_id, created_at, updated_at, tenant_id) "
                    "VALUES (?, ?, ?, ?, ?)",
                    (topic_name, args.subcategory_id, utc_now_text(), utc_now_text(), args.tenant),
                )
                topic_id = cursor.lastrowid

            for item in to_write:
                now = utc_now_text()
                cursor = conn.execute(
                    "INSERT INTO learning_question "
                    "(text, difficulty, subsubcategory_id, source, created_at, tenant_id, owner_subject, explanation) "
                    "VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                    (
                        item["question_text"].strip(),
                        item["difficulty"].upper(),
                        topic_id,
                        SOURCE_LLM,
                        now,
                        args.tenant,
                        args.owner,
                        item["explanation"].strip(),
                    ),
                )
                question_id = cursor.lastrowid
                for letter in LETTERS:
                    conn.execute(
                        "INSERT INTO learning_choice (question_id, text, is_correct) VALUES (?, ?, ?)",
                        (question_id, str(item["options"][letter]).strip(), int(letter == item["correct_option"])),
                    )
                plan_inserted.append({"number": item["number"], "question_id": question_id})
            conn.execute("COMMIT")
        except Exception:
            conn.execute("ROLLBACK")
            raise

        return {
            "mode": "applied",
            "backup": str(backup),
            "topic_id": topic_id,
            "topic_name": topic_name,
            "inserted": plan_inserted,
            "skipped": plan_skipped,
        }
    finally:
        conn.close()


def main(argv: list[str] | None = None) -> int:
    """Command-line entry point.

    Args:
        argv: Optional argument list (defaults to sys.argv).

    Returns:
        Process exit code: 0 ok, 1 input or lookup error, 2 database error.
    """
    parser = argparse.ArgumentParser(description="Register approved generate-questions items in the timesheet SQLite DB.")
    parser.add_argument("round", help="Round JSON file (questions/<folder>_roundN.json or a draft).")
    parser.add_argument("--approve", nargs="+", required=True, help="Question numbers to register, or 'all'.")
    parser.add_argument("--topic-id", type=int, help="Existing learning_subsubcategory id.")
    parser.add_argument("--new-topic", help="Name of a topic to create (requires --subcategory-id).")
    parser.add_argument("--subcategory-id", type=int, help="Parent learning_subcategory id for --new-topic.")
    parser.add_argument("--db", default=str(DEFAULT_DB), help="Path to personal_organizer.db.")
    parser.add_argument("--tenant", default=DEFAULT_TENANT)
    parser.add_argument("--owner", default=DEFAULT_OWNER)
    parser.add_argument("--apply", action="store_true", help="Write to the database. Without it, nothing is written.")
    args = parser.parse_args(argv)

    try:
        result = register(args)
    except RegisterError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    except sqlite3.Error as exc:
        print(f"DATABASE ERROR (nothing written): {exc}", file=sys.stderr)
        return 2

    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
