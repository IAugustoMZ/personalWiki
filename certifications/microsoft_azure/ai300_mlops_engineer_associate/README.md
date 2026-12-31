# Microsoft Certified: Machine Learning Operations Engineer Associate (AI-300)

14 notas sobre operacionalização de modelos de machine learning e de agentes de IA generativa no Azure: ciclo de vida de ML, versionamento de código com Git, trunk-based development e validações em pull requests com GitHub Actions, ingestão de dados, opções de treinamento, endpoints, experimentos AutoML, avaliação responsável, execução de scripts como command jobs, tracking com MLflow, ajuste de hiperparâmetros com early termination, pipelines de componentes e deployment, promoção e rollback de modelos em endpoints online, e GenAIOps: ciclo de vida, especificação, avaliação e otimização de agentes com modelos de linguagem, RAG, fine-tuning e ferramentas do Azure.

## Tópicos cobertos

- Ciclo de vida de ML: definir o problema, obter os dados, preparar os dados, treinar, integrar (deploy) e monitorar o modelo
- Tipos de tarefa: classificação, regressão, forecasting de séries temporais, visão computacional e processamento de linguagem natural
- Ingestão de dados com pipelines: extrair, transformar e carregar com Azure Synapse Analytics, Azure Databricks ou Azure Machine Learning, armazenando em Azure Blob Storage
- Serviços para treinamento: Azure Machine Learning, Azure Databricks, Microsoft Fabric e Foundry Tools
- Recursos do Azure Machine Learning: workspace, datasets centralizados, compute sob demanda, AutoML, pipelines visuais, integração com MLflow, notebooks e catálogo de modelos
- Escolha de compute: CPU ou GPU, uso geral ou otimizado para memória, e distribuição com Spark
- Deployment em endpoints batch e tempo real: frequência, latência, volume de previsões e custo de compute
- Preparação de dados com MLTable, scaling, normalização e featurização opcional no AutoML
- Experimentos AutoML com Python SDK: seleção de algoritmos, métrica primária, validação cruzada, limites de tempo, trials e paralelismo
- Avaliação e comparação de modelos: guardrails, transformações de dados e explicabilidade
- MLflow em notebooks locais e no Azure: tracking URI, experimentos, runs, autologging e logging personalizado de parâmetros, métricas e artefatos
- Avaliação responsável com o Responsible AI dashboard: explicações, análise de erros, contrafactuais e análise causal
- Scripts de treinamento: conversão de notebook em script, refatoração em funções, command jobs com `command()` do Python SDK e parâmetros lidos com `argparse`
- Busca e comparação de experimentos e runs com MLflow, incluindo filtros, ordenação e resultados de experimentos arquivados
- Ajuste de hiperparâmetros com sweep jobs: espaços discretos e contínuos, amostragem grid, random, Sobol e Bayesian
- Early termination em sweep jobs: políticas bandit, median stopping e truncation selection para encerrar trials com baixo desempenho
- Pipelines de machine learning: componentes em sequência ou em paralelo, pipeline jobs, definição em YAML ou com o decorator `@pipeline` do Python SDK, e compute e datastore no nível do pipeline
- Versionamento de ativos de ML: código de treinamento, definições de jobs e componentes e arquivos de ambiente no Git; dados, modelos registrados, logs e segredos fora do repositório, em AML, Azure Data Lake Storage, GitHub Secrets ou Azure Key Vault
- Automação de treinamento com GitHub Actions: rastreabilidade entre cada versão do modelo e a alteração revisada e aprovada que a produziu
- Trunk-based development: branches curtas, pull requests como ponto de validação e branch protection com status checks obrigatórios como quality gate
- Workflows do GitHub Actions: triggers (`push`, `pull-request`, `workflow-dispatch`, `schedule` e `repository-dispatch`), jobs, runners e steps
- Conexão segura do GitHub Actions ao Azure Machine Learning: secrets e variables, service principals com privilégio mínimo e workload identity federation com OpenID Connect
- Disparo de command jobs e pipeline jobs a partir de workflows, incluindo eventos originados no Azure, como Event Grid, com intermediários como Logic Apps ou Azure Functions
- Deployment em endpoints online: registro de versões no MLflow, managed online endpoints com deployments que dividem o tráfego (blue-green), GitHub environments com regras de proteção para promoção em produção, rollback por alteração de tráfego e monitoramento com Azure Monitor e model monitoring (data drift, prediction drift, qualidade dos dados e feature attribution drift)
- GenAIOps: especificação de agentes (propósito, prompt sugerido, capacidades, avaliação e dados de teste), escolha de modelo, grounding com RAG ou fine-tuning e otimização iterativa contra uma rubrica de avaliação
- Ciclo de vida do GenAIOps (loops de exploração, construção, operacionalização e gestão) e ferramentas do Azure: Azure Developer CLI, Foundry, Foundry IQ, Fabric Eventhouse, Azure AI Evaluation SDK, Microsoft Foundry Content Safety, Microsoft Agent Framework, tracing e monitoramento com Azure Monitor e Application Insights
- Gestão de prompts de agentes no Microsoft Foundry com GitHub: versionamento, revisão de mudanças, separação de ambientes e rollback de prompts

## Notas

| Data | Nota | Foco |
|---|---|---|
| 30/11/2026 | [00 — Ciclo de vida e serviços Azure](00_ai300_mlops_30112026.md) | problema, ingestão, treinamento e compute |
| 01/12/2026 | [01 — Deployment e experimentação](01_ai300_mlops_01122026.md) | endpoints, MLTable e featurização no AutoML |
| 02/12/2026 | [02 — AutoML e MLflow em notebooks](02_ai300_mlops_02122026.md) | jobs com Python SDK, métricas, limites, guardrails e tracking |
| 03/12/2026 | [03 — Responsible AI dashboard](03_ai300_mlops_03122026.md) | motivação da IA responsável e componentes do dashboard: explicações, erros, contrafactuais e causalidade |
| 04/12/2026 | [04 — Scripts e command jobs com MLflow](04_ai300_mlops_04122026.md) | converter notebook em script, parâmetros com `argparse` e tracking de jobs |
| 07/12/2026 | [05 — MLflow e ajuste de hiperparâmetros](05_ai300_mlops_07122026.md) | pesquisar experimentos e runs, definir espaços de busca e configurar sweep jobs |
| 08/12/2026 | [06 — Early termination em sweep jobs](06_ai300_mlops_08122026.md) | encerrar trials com baixo desempenho usando políticas bandit, median stopping e truncation selection |
| 09/12/2026 | [07 — Pipelines de machine learning](07_ai300_mlops_09122026.md) | componentes, pipeline jobs, definição com `@pipeline` e YAML, compute e datastore no pipeline |
| 10/12/2026 | [08 — Versionamento e automação com GitHub Actions](08_ai300_mlops_10122026.md) | o que versionar no Git, o que fica em serviços dedicados e automação de treinamento |
| 11/12/2026 | [09 — Validações em pull requests e triggers do GitHub Actions](09_ai300_mlops_11122026.md) | trunk-based development, required status checks, workflows e jobs, autenticação com OIDC e disparo de jobs e pipelines no AML |
| 14/12/2026 | [10 — Deployment, promoção e rollback com GitHub Actions](10_ai300_mlops_14122026.md) | registro de modelos MLflow, managed online endpoints, GitHub environments, blue-green deployment, rollback e monitoramento de predições |
| 15/12/2026 | [11 — GenAIOps: especificação, avaliação e otimização de agentes](11_ai300_mlops_15122026.md) | definição de agentes, escolha de modelo, RAG, fine-tuning e otimização contra uma rubrica de avaliação |
| 16/12/2026 | [12 — GenAIOps: ciclo de vida e ferramentas do Azure](12_ai300_mlops_16122026.md) | loops de exploração, construção, operacionalização e gestão, ferramentas do Azure para RAG, fine-tuning, avaliação, segurança e monitoramento |
| 17/12/2026 | [13 — Gestão de prompts com GitHub no Microsoft Foundry](13_ai300_mlops_17122026.md) | versionamento de prompts, revisão de mudanças, ambientes separados e rollback de prompts de agentes |

## Relacionado

Para a preparação em Databricks, veja [Databricks Machine Learning Practitioner Associate](../../databricks/machine_learning_practitioner_associate/README.md).

Navegação: [Personal Knowledge Wiki](../../../README.md) → [Certificações Profissionais](../../README.md) → [Microsoft Azure Certifications](../README.md).
