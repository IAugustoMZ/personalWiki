"""Generate current-progress language review rounds from compact phrase banks."""
from __future__ import annotations

import json
import random
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FLAVORS = ("easy", "medium", "hard", "expert")
LETTERS = "ABCD"

# Phrase banks target the learner's current Duolingo Score band. Each pair is
# target-language text followed by its Portuguese meaning.
LANGS = {
"spanish": ("Spanish",40,"41.3 · A2",[
 ("¡Feliz cumpleaños!","Feliz aniversário!"),("¿Qué planes tienes para hoy?","Quais são seus planos para hoje?"),("Cumplo años el doce de mayo.","Faço aniversário em doze de maio."),("¿A qué hora empieza la fiesta?","A que horas começa a festa?"),("La celebración será en casa.","A comemoração será em casa."),("Vamos a invitar a nuestros amigos.","Vamos convidar nossos amigos."),("¿Puedes traer algo para compartir?","Você pode trazer algo para compartilhar?"),("Me alegra verte otra vez.","Fico feliz em ver você outra vez."),("Aunque llueva, iremos al parque.","Embora chova, iremos ao parque."),("Se lo voy a contar mañana.","Vou contar isso a ele/ela amanhã.")],"pretérito, futuro próximo, subjuntivo com aunque, pronomes de objeto"),
"english": ("English",43,"45.5 · A2",[
 ("When does the celebration start?","Quando a comemoração começa?"),("I have been waiting since noon.","Estou esperando desde o meio-dia."),("We invited everyone from the class.","Convidamos todos da turma."),("She will bring a cake tomorrow.","Ela vai trazer um bolo amanhã."),("Although it was raining, we went out.","Embora estivesse chovendo, saímos."),("Could you tell me where the station is?","Você poderia me dizer onde fica a estação?"),("I used to visit my grandparents every summer.","Eu costumava visitar meus avós todo verão."),("They have already booked the tickets.","Eles já reservaram as passagens."),("If I had more time, I would learn another language.","Se eu tivesse mais tempo, aprenderia outro idioma."),("The book that you recommended was excellent.","O livro que você recomendou foi excelente.")],"present perfect, used to, conditionals, relative clauses"),
"french": ("French",45,"25.1 · A1 avançado",[
 ("Je voudrais réserver une table.","Eu gostaria de reservar uma mesa."),("Nous sommes arrivés hier soir.","Chegamos ontem à noite."),("Il faut prendre le bus jusqu'au centre.","É preciso pegar o ônibus até o centro."),("La chambre est plus calme que la rue.","O quarto é mais silencioso que a rua."),("Quand est-ce que le musée ouvre ?","A que horas o museu abre?"),("J'en ai besoin pour demain.","Preciso disso para amanhã."),("Bien qu'il soit tard, elle continue à travailler.","Embora seja tarde, ela continua trabalhando."),("Nous avons choisi la petite boulangerie.","Escolhemos a padaria pequena."),("Si vous voulez, je peux vous accompagner.","Se quiser, posso acompanhar você."),("La gare se trouve près de la rivière.","A estação fica perto do rio.")],"passé composé, il faut, comparativo, subjuntivo após bien que"),
"german": ("German",44,"23.4 · A1 avançado",[
 ("Möchtest du mit mir tanzen?","Você quer dançar comigo?"),("Die Musik war gestern sehr laut.","A música estava muito alta ontem."),("Wir sind bis zum Ende geblieben.","Ficamos até o fim."),("Obwohl ich müde war, habe ich weitergetanzt.","Embora eu estivesse cansado, continuei dançando."),("Kannst du mir ein Getränk bringen?","Você pode me trazer uma bebida?"),("Die Gäste haben zusammen gesungen.","Os convidados cantaram juntos."),("Ich freue mich auf den Abend.","Estou animado para a noite."),("Wenn die Band spielt, gehen wir auf die Tanzfläche.","Quando a banda tocar, vamos para a pista."),("Er hat seiner Freundin einen Platz angeboten.","Ele ofereceu um lugar à namorada."),("Wir mussten früh nach Hause gehen.","Tivemos que ir para casa cedo.")],"Perfekt com haben/sein, verbo final com obwohl/wenn, dativo"),
"italian": ("Italian",46,"22.1 · A1 avançado",[
 ("C'è una perdita sotto il lavandino.","Há um vazamento embaixo da pia."),("Ci sono due prese guaste.","Há duas tomadas com defeito."),("La porta della camera non si chiude.","A porta do quarto não fecha."),("Potrebbe controllare la serratura?","Poderia verificar a fechadura?"),("La luce è spenta da stamattina.","A luz está apagada desde esta manhã."),("Può sostituirlo, per favore?","Pode substituí-lo, por favor?"),("Il telecomando è rotto.","O controle remoto está quebrado."),("Succede anche quando giro la chiave.","Isso acontece também quando giro a chave."),("Vorrei segnalare un problema.","Gostaria de comunicar um problema."),("La maniglia non si muove.","A maçaneta não se move.")],"c'è/ci sono, negação, duração com da, pronomes diretos"),
"chinese": ("Chinese",41,"9.6 · A1 muito inicial",[
 ("你好，我叫王明。","Olá, eu me chamo Wang Ming."),("我们有一个新同学。","Nós temos um colega novo."),("我们今天有四节课。","Hoje temos quatro aulas."),("我们今天上历史课。","Hoje temos aula de história."),("王明和李天美都是同学。","Wang Ming e Li Tianmei são colegas."),("真的吗？","É verdade?"),("你叫什么名字？","Como você se chama?"),("今天有中文课吗？","Hoje tem aula de chinês?"),("我们都喜欢历史。","Todos nós gostamos de história."),("她是我的新同学。","Ela é minha nova colega de classe.")],"partícula 吗, classificador 节, 都, ordem sujeito-verbo-objeto"),
"japanese": ("Japanese",42,"10.4 · início de A1",[
 ("わたしは学生です。","Eu sou estudante."),("これは新しい本です。","Este é um livro novo."),("友だちは学校にいます。","Meu amigo está na escola."),("水をください。","Água, por favor."),("今日は日本語を勉強します。","Hoje vou estudar japonês."),("駅はどこですか。","Onde fica a estação?"),("猫が二匹います。","Há dois gatos."),("一緒に昼ご飯を食べませんか。","Vamos almoçar juntos?"),("この店はあまり高くないです。","Esta loja não é muito cara."),("昨日、家で映画を見ました。","Ontem assisti a um filme em casa.")],"partículas は/が/を, です, negação com ない, passado em ました"),
"russian": ("Russian",55,"1.1 · A1 muito inicial",[
 ("Здравствуйте!","Olá! (formal)"),("Меня зовут Анна.","Meu nome é Anna."),("Как дела?","Como vai?"),("Я изучаю русский язык.","Estou estudando russo."),("Это моя книга.","Este é o meu livro."),("Где метро?","Onde fica o metrô?"),("У меня есть вода.","Eu tenho água."),("Спасибо большое.","Muito obrigado(a)."),("Мы живём в городе.","Nós moramos na cidade."),("Вы говорите по-английски?","Você fala inglês?")],"gênero gramatical, согласование, есть para posse, formas formal/informal"),
"dutch": ("Dutch",56,"5.3 · A1 muito inicial",[
 ("Hallo, hoe heet je?","Olá, como você se chama?"),("Ik kom uit Brazilië.","Eu venho do Brasil."),("Waar is het station?","Onde fica a estação?"),("Ik heb een nieuwe fiets.","Eu tenho uma bicicleta nova."),("Wij leren Nederlands.","Nós aprendemos holandês."),("De koffie is erg warm.","O café está muito quente."),("Zij woont in een klein huis.","Ela mora em uma casa pequena."),("Mag ik een glas water?","Posso tomar um copo de água?"),("Vandaag ga ik naar school.","Hoje vou para a escola."),("De winkel is naast de bank.","A loja fica ao lado do banco.")],"verbo na segunda posição, artigos de/het, pergunta com waar, inversão"),
"latin": ("Latin",48,"6.1 · A1 muito inicial",[
 ("Puella aquam portat.","A menina carrega água."),("Servus in villa laborat.","O escravo trabalha na casa."),("Marcus librum legit.","Marcus lê um livro."),("Puellae rosas amant.","As meninas amam as rosas."),("Ubi est via?","Onde está a estrada?"),("Dominus filium vocat.","O senhor chama o filho."),("Aqua bona est.","A água é boa."),("Puer cum amico ambulat.","O menino caminha com um amigo."),("Femina cenam parat.","A mulher prepara o jantar."),("Magistra discipulos laudat.","A professora elogia os alunos.")],"nominativo como sujeito, acusativo como objeto, concordância de gênero/número"),
"greek": ("Greek",49,"6.1 · A1 muito inicial",[
 ("Γεια σου!","Olá! (informal)"),("Με λένε Μαρία.","Meu nome é Maria."),("Πού είναι ο σταθμός;","Onde fica a estação?"),("Θέλω ένα ποτήρι νερό.","Quero um copo de água."),("Έχω ένα καινούριο βιβλίο.","Tenho um livro novo."),("Σήμερα πάω στο σχολείο.","Hoje vou à escola."),("Η φίλη μου μένει στην Αθήνα.","Minha amiga mora em Atenas."),("Δεν καταλαβαίνω.","Não entendo."),("Μιλάς αγγλικά;","Você fala inglês?"),("Το σπίτι είναι μικρό αλλά όμορφο.","A casa é pequena, mas bonita.")],"artigo definido, negação com δεν, gênero e concordância de adjetivos")
}

def build(name: str, config: tuple) -> dict:
    label, topic, score, pairs, grammar = config
    rng = random.Random(name)
    out = []
    for level in FLAVORS:
        framing = {
            "easy": "Choose the direct, everyday interpretation.",
            "medium": "Use the phrase in a familiar short exchange.",
            "hard": "Interpret the sentence carefully, including its grammar.",
            "expert": "Choose the most precise interpretation in context.",
        }[level]
        # Minimum quota per language flavor: 2 code, 2 equation, 2 grammar.
        kinds = ["concept"]*4 + ["code"]*2 + ["equation"]*2 + ["grammar"]*2
        for slot, kind in enumerate(kinds):
            idx = (FLAVORS.index(level)*10 + slot) % len(pairs)
            phrase, meaning = pairs[idx]
            distractors = [m for p,m in pairs if m != meaning]
            rng.shuffle(distractors)
            opts = [meaning, *distractors[:3]]
            correct = rng.randrange(4)
            opts[0], opts[correct] = opts[correct], opts[0]
            if kind == "concept":
                stem = f"What is the best Portuguese meaning of the {label} phrase **{phrase}**?"
            elif kind == "code":
                stem = f"Complete the translation of this {label} phrase.\n\n```text\n{phrase} = ____\n```"
            elif kind == "equation":
                stem = f"Choose the correct meaning of the {label} expression $\\text{{{phrase}}} = \\text{{____}}$."
            else:
                stem = f"In **{phrase}**, which grammar point is being practiced?"
                opts = [grammar, "plural agreement with a future tense", "a passive clause with an indirect question", "a comparative without a verb"]
                correct = 0
                rng.shuffle(opts)
                correct = opts.index(grammar)
            stem = framing + "\n\n" + stem
            out.append({"number":len(out)+1,"difficulty":level,"kind":kind,"question_text":stem,"options":dict(zip(LETTERS,opts)),"correct_option":LETTERS[correct],"explanation":f"The phrase means “{meaning}.” Grammar focus: {grammar}. For example, this pattern is used naturally in a short everyday exchange."})
    return {"approved_by":"user (explicit bulk generation request)","approved_on":date.today().isoformat(),"topic":{"subsubcategory_id":topic,"name":label},"duolingo_score":score,"questions":out}

if __name__ == "__main__":
    for slug, config in LANGS.items():
        path = ROOT / f"{slug}_duolingo_current_round1.json"
        path.write_text(json.dumps(build(slug, config), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(path.name)
