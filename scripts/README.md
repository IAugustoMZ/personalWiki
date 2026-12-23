# Scripts

Utilidades para gerenciar o repositório da wiki pessoal.

## new_entry.sh

Script interativo para criar novas entradas de notas Markdown.

### Uso

```bash
./scripts/new_entry.sh
```

Execute os comandos a partir da raiz do repositório, com Bash instalado (por exemplo, Git
Bash ou WSL no Windows). O script usa `mapfile`, disponível no Bash 4 ou superior.

Ou via Makefile:

```bash
make new-entry
```

### Funcionalidade

- Navega interativamente pela estrutura de pastas, ignorando `artifacts/` e `questions/` na raiz,
  que não contêm trilhas de notas
- Identifica a última entrada numerada na pasta selecionada
- Valida o padrão de nomenclatura: `NN_<sigla>_DDMMYYYY.md`
- Clona o template anterior para a nova nota
- Incrementa o número da sequência automaticamente
- Solicita a data da nova entrada no formato `DDMMYYYY`

### Exemplo de Uso

```
== Select folder inside: (root) ==
  1) books
  2) certifications
  3) courses
  4) javascripts
  5) languages
  6) scripts
  7) stylesheets
Select an option: 3

== Select folder inside: courses ==
  0) .. (go up)
  1) data_engineer_formation
  2) data_engineering_fundamentals
  3) microsoft_power_bi_for_business_intelligence_and_data_science
Select an option: 1

== Select folder inside: courses/data_engineer_formation ==
  0) .. (go up)
  1) armazenamento_gestao_dados_datalake_datalakehouse
  2) data_engineering_airbyte_dbt_sql
  3) iac_terraform_aws_azure_databricks
  4) modeling_implementation_governance_data_warehouses
  5) personal_improvement_bonus
  6) pyspark_kafka_processamento_batch_streaming
  7) sql_analise_dados
Select an option: 6

Target folder: courses/data_engineer_formation/pyspark_kafka_processamento_batch_streaming
Last entry: 32_def_spkbst_02042026.md
Next number: 33
Enter the entry date (DDMMYYYY): 10042026
Created: courses/data_engineer_formation/pyspark_kafka_processamento_batch_streaming/33_def_spkbst_10042026.md
```

Navegação: [Personal Knowledge Wiki](../README.md).
