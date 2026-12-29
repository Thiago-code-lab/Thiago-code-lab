<a href="https://thiago-code-lab.github.io/">
<picture>
<source media="(max-width: 600px)" srcset="arte/abertura-celular.svg">
<img src="arte/abertura.svg" width="100%" alt="Thiago Cardoso, Cloud &amp; Data Engineer em São Paulo. Retrato feito de pontos, um para cada estrela dos guias gratuitos de AWS.">
</picture>
</a>

<h3 align="center"><a href="https://thiago-code-lab.github.io/">Portfólio</a> &nbsp;&nbsp; <a href="https://www.linkedin.com/in/analyticsthiagocardoso/">LinkedIn</a> &nbsp;&nbsp; <a href="mailto:analyticsdev.thiago@gmail.com">E-mail</a></h3>

Construo pipelines de dados e a infraestrutura que os mantém no ar. **Aberto a vagas de Cloud, DevOps e Engenharia de Dados**, em São Paulo ou remoto.

O retrato acima é um pipeline: todo dia ele conta as estrelas dos meus quatro guias, hoje <!--total-->2.707<!--/-->, e redesenha meu rosto com esse número de pontos. Se você der uma estrela, vira um deles. [Ver o código](arte/gerar.py)

<br>

<a href="https://www.cloudstudy.com.br/">
<picture>
<source media="(max-width: 600px)" srcset="arte/cloudstudy-celular.svg">
<img src="arte/cloudstudy.svg" width="100%" alt="CloudStudy: 300 pontos passam por Route 53, Load Balancer, ECS/Fargate e RDS PostgreSQL.">
</picture>
</a>

### [CloudStudy](https://www.cloudstudy.com.br/), meu produto em produção na AWS

Trilhas, simulados e flashcards para certificações AWS, na web e no [iPhone](https://apps.apple.com/br/app/cloudstudy/id6833570271). Fundei, desenvolvi e opero: infraestrutura em Terraform e deploy por GitHub Actions com OIDC, sem chaves AWS de longa duração.

<br>

<a href="https://github.com/Thiago-code-lab/aws-streaming-fraud-detection">
<picture>
<source media="(max-width: 600px)" srcset="arte/fraudes-celular.svg">
<img src="arte/fraudes.svg" width="100%" alt="Mil pontos, um por transação sintética, com 223 destacados como suspeitos.">
</picture>
</a>

### [Detecção de fraudes na AWS](https://github.com/Thiago-code-lab/aws-streaming-fraud-detection)

Avalia transações com regras explicáveis e grava Parquet particionado para consulta no Athena. Python, S3, Glue Data Catalog, Terraform e Kinesis opcional. O mesmo resultado sai no seu computador, sem conta AWS:

```bash
python -m fraud_detection demo --transactions 1000 --seed 42
```

<br>

<a href="https://github.com/Thiago-code-lab/data-engineering-netflix">
<picture>
<source media="(max-width: 600px)" srcset="arte/netflix-celular.svg">
<img src="arte/netflix.svg" width="100%" alt="8.807 pontos, um por título da Netflix: 6.131 filmes e 2.676 séries.">
</picture>
</a>

### [Pipeline ETL Netflix](https://github.com/Thiago-code-lab/data-engineering-netflix)

Valida, transforma e carrega o catálogo no PostgreSQL, com análises e gráficos no final. Python, Pandas, SQLAlchemy e Docker.

<br>

<a href="https://thiago-code-lab.github.io/Dashboards-Tour4Friends/"><img src="arte/t4f-performance.webp" width="100%" alt="Painel T4F Performance com reservas, demanda e insights automáticos."></a>

### [T4F Performance](https://github.com/Thiago-code-lab/Dashboards-Tour4Friends)

BI de demanda, reservas e hospedagem para uma agência de turismo, com dados simulados. Projeto em equipe na Fatec Ipiranga, em React, TypeScript, FastAPI e PostgreSQL. [Abrir o painel](https://thiago-code-lab.github.io/Dashboards-Tour4Friends/)

<br>

## Guias gratuitos de AWS em português

| Guia | Prova | Estrelas |
|:--|:--|--:|
| [Solutions Architect Associate](https://github.com/Thiago-code-lab/aws-certified-solutions-architect-associate-brasil) | SAA-C03 | <!--saa-->1.299<!--/--> |
| [Cloud Practitioner](https://github.com/Thiago-code-lab/aws-certified-cloud-practitioner-brasil) | CLF-C02 | <!--clf-->785<!--/--> |
| [AI Practitioner](https://github.com/Thiago-code-lab/aws-certified-ai-practitioner-brasil) | AIF-C01 | <!--aif-->467<!--/--> |
| [Solutions Architect Professional](https://github.com/Thiago-code-lab/aws-certified-solutions-architect-professional-brasil) | SAP-C02 | <!--sap-->156<!--/--> |

Também dou o curso [Engenharia de Dados na AWS](https://www.udemy.com/course/engenharia-de-dados-na-aws-do-zero-aos-projetos-reais/?referralCode=E28670B9116BA68E08A9) na Udemy, com [materiais e projetos abertos](https://github.com/Thiago-code-lab/aws-data-engineering-course).

## Experiência e certificações

| Período | Onde | Papel |
|:--|:--|:--|
| Desde jun/2026 | CloudStudy | Fundador e engenheiro |
| Fev a jun/2026 | Pixxel | Analista de Cloud Jr |
| Jul a dez/2025 | Compass UOL | Estágio em DevSecOps |
| 2024 a 2027 | Fatec Ipiranga | Big Data para Negócios |

<a href="https://www.credly.com/users/thiago-cardoso-davi"><img src="./Solution%20Architect%20(1).png" height="105" alt="AWS Certified Solutions Architect Associate"></a>
<a href="https://www.credly.com/users/thiago-cardoso-davi"><img src="./CloudPractitioner%20(1).png" height="105" alt="AWS Certified Cloud Practitioner"></a>
<a href="https://www.credly.com/users/thiago-cardoso-davi"><img src="./IaPractitioner%20(1).png" height="105" alt="AWS Certified AI Practitioner"></a>

<details>
<summary><b>Read in English</b></summary>
<br>

Cloud & Data Engineer based in São Paulo, 3x AWS Certified. I build data pipelines and the infrastructure that keeps them running. Open to Cloud, DevOps and Data Engineering roles, in São Paulo or remote.

- **The portrait** is a pipeline: every day it counts the stars on my four AWS guides and redraws my face with that many dots.
- **CloudStudy** is my AWS exam prep platform, running in production on ECS/Fargate and RDS PostgreSQL. It reached 300 users in its first 48 hours.
- **Fraud detection** scores synthetic transactions with explainable rules. Its demo flags 223 of 1,000, and you can reproduce it locally without an AWS account.
- **Netflix ETL** validates, transforms and loads 8,807 titles into PostgreSQL.
- **T4F Performance** is a team BI project for a travel agency, using simulated data.

The [portfolio](https://thiago-code-lab.github.io/) is available in English.

</details>
