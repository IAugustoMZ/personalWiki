# Microsoft Certified: Machine Learning Operations Engineer Associate (AI-300)

3 notas sobre operacionalização de modelos de machine learning no Azure: ciclo de vida de ML, ingestão de dados, opções de treinamento, endpoints, experimentos AutoML e tracking com MLflow. O título das notas acompanha o domínio de ML e IA generativa; a cobertura atual se concentra em MLOps.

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

## Notas

| Data | Nota | Foco |
|---|---|---|
| 30/11/2026 | [00 — Ciclo de vida e serviços Azure](00_ai300_mlops_30112026.md) | problema, ingestão, treinamento e compute |
| 01/12/2026 | [01 — Deployment e experimentação](01_ai300_mlops_01122026.md) | endpoints, MLTable e featurização no AutoML |
| 02/12/2026 | [02 — AutoML e MLflow em notebooks](02_ai300_mlops_02122026.md) | jobs com Python SDK, métricas, limites, guardrails e tracking |

## Relacionado

Para a preparação em Databricks, veja [Databricks Machine Learning Practitioner Associate](../../databricks/machine_learning_practitioner_associate/README.md).

Navegação: [Personal Knowledge Wiki](../../../README.md) → [Certificações Profissionais](../../README.md) → [Microsoft Azure Certifications](../README.md).
