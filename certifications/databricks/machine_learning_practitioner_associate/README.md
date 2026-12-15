# Databricks Certified Machine Learning Practitioner Associate

38 notas sobre preparação de dados, feature engineering, seleção de modelos, treinamento, avaliação, deployment, monitoramento e operacionalização de modelos de machine learning na plataforma Databricks.

## Tópicos cobertos

- Preparação de dados (data cleaning, formatação, handling de valores faltantes, imputation)
- Feature Engineering (transformações, agregações, codificação, redução de dimensionalidade, embeddings)
- Seleção de features (dropping columns/rows, tratamento de valores faltantes, eficiência computacional)
- Data splitting e sampling methods (random sampling, stratified sampling, cross-validation)
- Data encoding (one-hot encoding, label encoding, target encoding, embeddings, categorical encoding)
- Data standardization (scaling, normalization, regularization)
- Spark ML Pipelines (transformers, estimators, reproducible workflows, data leakage prevention)
- Feature Store (Unity Catalog integration, feature management, lineage, discovery, consistency)
- MLflow and ModelServing integration for model training and deployment
- Machine Learning Model Development (supervised/unsupervised/hybrid/reinforcement learning, classification/regression/forecasting)
- ML Lifecycle (business problem, data collection, preprocessing, feature engineering, model training, evaluation, deployment, monitoring)
- MLflow Components (tracking, evaluation, models, registry & deployments, autologging, experiment-run hierarchy)
- Model Evaluation Metrics (regression: R², MAE, MSE, RMSE, MAPE; classification: accuracy, precision, recall, F₁, log loss, ROC AUC; clustering: silhouette score, elbow method)
- Hyperparameter Tuning (fundamentals of controlling training process to maximize model performance; grid/random/Bayesian optimization with Optuna)
- Validation and Cross-Validation (3-way split, k-fold cross-validation for reliable generalization estimates)
- Optuna for Hyperparameter Tuning (framework-agnostic, trial/study/parameter terminology, objective function, dynamic search space, MLflow integration, pruning strategy)
- Genie Code for AI-Assisted ML Development (autonomous AI partner for data teams, data discovery/EDA/training/deployment/monitoring, MCP connections, instructions/skills, end-to-end model development phases)
- Model Deployment (batch inference with SparkUDF/ai_query, streaming/pipeline deployment, real-time Model Serving, MLflow Model Registry, Unity Catalog governance, model aliases, edge deployment with ONNX/TensorFlow Lite)
- Streaming Inference and Lakeflow SDP (pipeline/streaming deployment advantages/limitations, Lakeflow declarative pipelines, streaming tables & materialized views, data quality validation, pipeline observability, AutoLoader continuous ingestion)
- Real-Time Model Serving (deployment fundamentals, challenges of ML infrastructure/tool fragmentation/expert resources, Databricks Model Serving features, serverless compute with autoscaling/GPU support/scale-to-zero, MLflow integration, feature store integration, unified governance)
- Endpoint Management and Serving (endpoint-centric workflow, A/B testing with traffic splitting, custom models/libraries/artifacts, monitoring & observability, CI/CD via Endpoint API)
- Online Feature Store and Automated Lookups (offline vs online feature tables, Lakebase-backed serverless PostgreSQL, point-in-time retrieval for timeseries, scheduled updates, Feature Functions for on-demand computation)
- Machine Learning Operations (MLOps) (defining MLOps lifecycle, comprehensive approach across DataOps/DevOps/ModelOps, managing data/code/models, performance stability/long-term efficiency/scalability, responsibilities & integration)
- MLOps on Databricks Unified Platform (DataOps tasks/tools: Spark, UC, Delta, SDP, SQL, Feature Store, Data Profiling; Databricks SQL features, Lakeflow Jobs orchestration with DAGs/tasks/triggers; ModelOps: Model Registry, MLflow tracking, Git Folders)
- Developer Tools and Declarative Automation (Git Folders operations with PAT, DevOps tools: UC, Model Serving, Lakeflow Jobs, CI/CD, Developer tools overview: Declarative Automation Bundles/CLI/SDKs/REST API, Terraform provider, DAB concepts & benefits)
- Architecting MLOps Solutions (importance of MLOps architecture: simplicity/efficiency/scalability/collaboration, infrastructure vs workflow, recommended architecture with best practices, four phases: Infra Setup/Development/Staging/Production, manual setup vs Terraform/MLOps Stacks)
- MLOps Environment Setup and Development (create Databricks environment: UC metastore, workspaces, catalogs, service principal; optimize for efficiency: DABs, git, CLI, monitoring, security; development workflow: EDA/ML/validation, MLflows tracking, git versioning, UC governance, lakehouse integration)
- Introdução ao SparkML para Desenvolvimento de Modelos (Delta Lake, Spark DataFrame com Catalyst e Tungsten, Unity Catalog e lineage automatizado, Feature Store, módulos MLlib/SparkML: Pipeline, feature transformers, classification, regression e clustering)
- Algoritmos e tuning no SparkML (KMeans e Bisecting KMeans, recomendação com ALS, FP-growth e PrefixSpan, Evaluator com AUC/AUPRC, CrossValidator vs TrainValidationSplit, paralelismo data/model/hyperparameter, Pipelines salvos como PipelineModel)
- Avaliação e metadados no SparkML (BinaryClassificationEvaluator com areaUnderROC/areaUnderPR, colunas prediction e probability, metadados do modelo para reprodutibilidade, MLflow Models com flavors pyfunc e Spark, MLflow Model Registry com Unity Catalog)

- Tuning distribuído: configuração de jobs, grid/random/Bayesian search, Optuna multiobjetivo e multimodelo, Ray Tune e paralelismo

- Ray ecosystem e conceitos do Ray Tune: trainables, search spaces, search algorithms, schedulers, trials e ResultGrid
- Deployment com Spark: overhead de planejamento e coordenação, throughput versus latência, modelos single-node em DataFrames e inferência nativa com SparkML
- Inferência com Spark: padrões de batch, streaming e tempo real, `mlflow.pyfunc.spark_udf` para modelos single-node, pipelines SparkML e endpoints de serving
- Padrões de deployment (deploy models, deploy code e híbrido: vantagens, desvantagens, controle de acesso a dados, reprodutibilidade e CI/CD) e princípios de operacionalização de ML (CI/CD orquestrado, testes unitários/integração/end-to-end, canary e blue/green, monitoramento e alertas, ML assets as code)
- Streamlining MLOps (práticas CI, CT, CD e CM com seus pipelines; Lakeflow Jobs: Jobs e Tasks, gatilhos, controle de fluxo e dependências, parametrização com task values, webhooks, observabilidade com timeline view; Managed MLflow e Databricks Git Folders)
- Testes automatizados em MLOps (pirâmide de testes: unitários, integração e end-to-end; execução em CI e ambientes separados)
- Monitoramento clássico versus moderno (data profiling em tabelas Delta: snapshot, timeseries e inference tables; métricas de perfil, drift e qualidade de modelo; métricas customizadas em SQL; alertas e dashboards automáticos no Unity Catalog)
- Operações avançadas de MLOps (Databricks SQL Alerts com agendamento e notificações; orquestração de queries, dashboards e alertas com Lakeflow Jobs; ML assets as code com Infrastructure as Code, Databricks Asset Bundles, Terraform e MLOps Stacks)

## Notas

Notas com a seção **Databricks notebook examples** trazem trechos de código pensados para rodar em notebooks Databricks, com `spark`, `display()` e `dbutils` disponíveis no runtime.

- [00_dtb_mlpa_12082026.md](00_dtb_mlpa_12082026.md)
- [01_dtb_mlpa_14082026.md](01_dtb_mlpa_14082026.md)
- [02_dtb_mlpa_17082026.md](02_dtb_mlpa_17082026.md)
- [03_dtb_mlpa_18082026.md](03_dtb_mlpa_18082026.md)
- [04_dtb_mlpa_19082026.md](04_dtb_mlpa_19082026.md)
- [05_dtb_mlpa_20082026.md](05_dtb_mlpa_20082026.md)
- [06_dtb_mlpa_21082026.md](06_dtb_mlpa_21082026.md)
- [07_dtb_mlpa_24082026.md](07_dtb_mlpa_24082026.md)
- [08_dtb_mlpa_28082026.md](08_dtb_mlpa_28082026.md)
- [09_dtb_mlpa_01092026.md](09_dtb_mlpa_01092026.md)
- [10_dtb_mlpa_03092026.md](10_dtb_mlpa_03092026.md)
- [11_dtb_mlpa_09092026.md](11_dtb_mlpa_09092026.md)
- [12_dtb_mlpa_14092026.md](12_dtb_mlpa_14092026.md)
- [13_dtb_mlpa_15092026.md](13_dtb_mlpa_15092026.md)
- [14_dtb_mlpa_16092026.md](14_dtb_mlpa_16092026.md)
- [15_dtb_mlpa_21092026.md](15_dtb_mlpa_21092026.md)
- [16_dtb_mlpa_22092026.md](16_dtb_mlpa_22092026.md)
- [17_dtb_mlpa_23092026.md](17_dtb_mlpa_23092026.md)
- [18_dtb_mlpa_24092026.md](18_dtb_mlpa_24092026.md)
- [19_dtb_mlpa_25092026.md](19_dtb_mlpa_25092026.md)
- [20_dtb_mlpa_28092026.md](20_dtb_mlpa_28092026.md)
- [21_dtb_mlpa_29092026.md](21_dtb_mlpa_29092026.md)
- [22_dtb_mlpa_30092026.md](22_dtb_mlpa_30092026.md)
- [23_dtb_mlpa_01102026.md](23_dtb_mlpa_01102026.md)
- [24_dtb_mlpa_07102026.md](24_dtb_mlpa_07102026.md)
- [25_dtb_mlpa_29102026.md](25_dtb_mlpa_29102026.md)
- [26_dtb_mlpa_04112026.md](26_dtb_mlpa_04112026.md)
- [27_dtb_mlpa_05112026.md](27_dtb_mlpa_05112026.md)
- [28_dtb_mlpa_09112026.md](28_dtb_mlpa_09112026.md)
- [29_dtb_mlpa_11112026.md](29_dtb_mlpa_11112026.md)
- [30_dtb_mlpa_13112026.md](30_dtb_mlpa_13112026.md)
- [31_dtb_mlpa_17112026.md](31_dtb_mlpa_17112026.md)
- [32_dtb_mlpa_18112026.md](32_dtb_mlpa_18112026.md)
- [33_dtb_mlpa_19112026.md](33_dtb_mlpa_19112026.md)
- [34_dtb_mlpa_23112026.md](34_dtb_mlpa_23112026.md)
- [35_dtb_mlpa_24112026.md](35_dtb_mlpa_24112026.md)
- [36_dtb_mlpa_25112026.md](36_dtb_mlpa_25112026.md)
- [37_dtb_mlpa_26112026.md](37_dtb_mlpa_26112026.md)

## Questões de revisão

80 perguntas (20 por nível: `easy`, `medium`, `hard`, `expert`) em [`questions/databricks_mlpa_round1.json`](../../../questions/databricks_mlpa_round1.json), registradas no banco de questões do timesheet.

Rodada 2: mais 80 perguntas (20 por nível) em [`questions/databricks_mlpa_round2.json`](../../../questions/databricks_mlpa_round2.json), registradas no mesmo tópico do timesheet. Total: 160 perguntas.

Rodada 3: mais 120 perguntas aprovadas (30 por nível) em [`questions/databricks_mlpa_round3.json`](../../../questions/databricks_mlpa_round3.json), registradas no tópico 50 do timesheet (IDs 2501–2620). Cada nível inclui 18 perguntas conceituais, 6 de código e 6 de equações. Total: 280 perguntas, 70 por nível.

Rodada 4: mais 40 perguntas aprovadas (10 por nível) em [`questions/databricks_mlpa_round4.json`](../../../questions/databricks_mlpa_round4.json), registradas no tópico 50 do timesheet (IDs 2721–2760). Cada nível inclui 6 perguntas conceituais, 2 de código e 2 de equações. Total: 320 perguntas, 80 por nível.

Navegação: [Personal Knowledge Wiki](../../../README.md) → [Certificações Profissionais](../../README.md) → [Databricks Certifications](../README.md).
