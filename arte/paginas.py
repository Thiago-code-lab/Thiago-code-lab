"""Gera as páginas dos projetos, todas com o mesmo modelo.

    python arte/paginas.py <pasta onde estão os repositórios>

O visual fica em projeto.css, no repositório thiago-code-lab.github.io.
As imagens vêm de arte/projetos.py. Para mudar um texto, edite PAGINAS e rode de novo.
"""

import re
import sys
from html import escape
from pathlib import Path

SITE = "https://thiago-code-lab.github.io/"
GITHUB = "https://github.com/Thiago-code-lab/"

PAGINAS = {
    "aws-streaming-fraud-detection": dict(
        arquivo="index.html", imagens="docs/images/", titulo="Detecção de fraudes na AWS",
        resumo="Pipeline que dá uma pontuação de risco a cada transação, com regras explicáveis",
        lead="Um pipeline que soma pontos de risco com regras explicáveis e deixa tudo pronto para consulta com SQL no Athena.",
        legenda="1.000 transações sintéticas, um ponto para cada. As 223 em preto têm 35 pontos ou mais e são suspeitas.",
        abertura="Mil transações empilhadas pela pontuação de risco. 223 têm 35 pontos ou mais.",
        paineis=[
            ("decisao", "Por que uma transação é suspeita",
             "Cada regra olha um sinal e soma pontos. Neste exemplo a soma dá 125, o limite é 100 e o risco é alto.",
             "Seis regras acionadas somam 125 pontos, com limite de 100."),
            ("arquitetura", "Do evento à consulta",
             "O caminho em lote usa S3, Parquet, Glue Data Catalog e Athena. Kinesis e Lambda são opcionais.",
             "Gerador, S3 Raw, regras, S3 Processed, Glue e Athena, com Kinesis e Lambda opcionais."),
        ],
        rodar="Roda inteiro no seu computador, sem conta na AWS. Você precisa do Python 3.11 ou superior.",
        passos=[
            ("Baixe e instale", "", "git clone {repo}.git\ncd aws-streaming-fraud-detection\npython -m pip install -r requirements.txt"),
            ("Rode a demonstração", "Gera as mesmas 1.000 transações da imagem.", "python -m fraud_detection demo --transactions 1000 --seed 42"),
        ],
        fatos=("As sete regras", "De 0 a 34 pontos o risco é baixo, de 35 a 69 é médio e a partir de 70 é alto.", [
            ("Valor acima de 4.500", "35 pontos"),
            ("3 ou mais transações em 120 segundos", "30 pontos"),
            ("Valor acima de 4 vezes o perfil do cliente", "25 pontos"),
            ("UF na lista de risco", "20 pontos"),
            ("Valor alto, UF de risco e fora da usual", "20 pontos"),
            ("Aparelho diferente do usual", "15 pontos"),
            ("Entre 0h e 5h59", "10 pontos"),
        ]),
        stack=["Python", "S3", "Parquet", "Glue Data Catalog", "Athena", "Kinesis", "Lambda", "Terraform"],
        nota="Projeto educacional, com dados sintéticos. Não usa Machine Learning e não é um sistema antifraude de produção.",
    ),
    "data-engineering-netflix": dict(
        arquivo="index.html", imagens="docs/images/", titulo="Pipeline ETL Netflix",
        resumo="Lê, limpa e grava 8.807 títulos no PostgreSQL",
        lead="Lê o catálogo público da Netflix, limpa e enriquece os dados, grava no PostgreSQL e gera gráficos e relatórios.",
        legenda="Um ponto por título, no ano em que entrou no catálogo. Dez títulos não têm essa data.",
        abertura="Títulos da Netflix por ano de entrada no catálogo. O pico é 2019, com 2.016 títulos.",
        paineis=[
            ("colunas", "12 colunas entram, 32 saem",
             "A transformação trata valores vazios, converte datas e durações e cria as 20 colunas em amarelo.",
             "As 12 colunas do CSV passam pela transformação e chegam ao banco com mais 20."),
        ],
        rodar="Você precisa do Python 3.8 a 3.11. O CSV vem do Kaggle e fica uma pasta acima do projeto.",
        passos=[
            ("Baixe e instale", "", "git clone {repo}.git\ncd data-engineering-netflix\npip install -r requirements.txt"),
            ("Teste sem banco de dados", "Extrai, transforma e gera os gráficos em output/.", "python demo_pipeline.py"),
            ("Rode completo, com PostgreSQL", "Troque a senha no .env antes de subir o banco.", "cp .env.example .env\ndocker compose up -d\npython src/pipeline.py"),
        ],
        fatos=("O que os dados mostram", "Os dados vão até setembro de 2021, então aquele ano está incompleto.", [
            ("Títulos", "8.807, sendo 6.131 filmes e 2.676 séries"),
            ("Ano com mais entradas", "2019, com 2.016 títulos"),
            ("Duração média dos filmes", "99,6 minutos"),
            ("Produções de mais de um país", "15% dos títulos"),
            ("Variedade", "86 países e 36 gêneros principais"),
        ]),
        stack=["Python", "Pandas", "SQLAlchemy", "PostgreSQL", "Docker", "Matplotlib", "Seaborn"],
        nota="Projeto de estudo, sem ligação com a Netflix.",
    ),
    "Dashboards-Tour4Friends": dict(
        arquivo="public/projeto/index.html", caminho="projeto/", imagens="", origem="public/projeto",
        titulo="T4F Performance",
        resumo="Painel de BI para uma agência que leva viajantes a Santiago de Compostela",
        lead="Painel de BI para uma agência que leva viajantes aos Caminhos de Santiago. Reúne reservas, demanda, roteiros e hospedagem, e monta orçamentos.",
        botao=("Abrir o painel", "../"),
        legenda="Os 35 viajantes da base simulada, um ponto para cada, nos Caminhos Francês e Português.",
        abertura="Mapa dos Caminhos Francês e Português até Santiago de Compostela, com 35 pontos.",
        paineis=[
            ("dados", "17 tabelas, 6 telas",
             "As chaves são conferidas antes de os dados chegarem aos painéis.",
             "17 tabelas passam pela conferência de chaves e alimentam as 6 telas do painel."),
        ],
        rodar="Você precisa do Node.js 22.12 ou superior. Não há banco nem credencial para configurar.",
        passos=[("Baixe e rode", "", "git clone {repo}.git\ncd Dashboards-Tour4Friends\nnpm ci\nnpm run dev")],
        fatos=("O que cada tela responde", "O painel abre no navegador, sem login.", [
            ("Visão geral", "Quantas reservas, viajantes e saídas existem"),
            ("Demanda e previsões", "Como a procura varia no ano"),
            ("Reservas e comercial", "Onde os interessados param antes de reservar"),
            ("Roteiros", "Quanto cada percurso vende e custa"),
            ("Hospedagem", "Que hotéis contatar em cada noite"),
            ("Gerador de orçamento", "Quanto custa a viagem de um cliente"),
        ]),
        stack=["React", "TypeScript", "Vite", "Tailwind", "Leaflet", "Recharts", "FastAPI", "PostgreSQL"],
        nota="Projeto Integrador V da Fatec Ipiranga, com dados simulados. FastAPI e PostgreSQL são um laboratório opcional.",
    ),
    "tour4friends-datalake": dict(
        arquivo="index.html", imagens="docs/images/", titulo="Tour4Friends Data Lake",
        resumo="Reservas de turismo em camadas Bronze, Silver e Gold",
        lead="Leva os dados de uma agência de turismo do CSV ao MongoDB e depois às camadas Bronze, Silver e Gold.",
        legenda="100 mil reservas simuladas em cinco roteiros. Cada ponto são 100 reservas.",
        abertura="Cinco trilhas de pontos, uma por roteiro. Cerca de 88% das reservas foram concluídas, 7% canceladas e 5% reagendadas.",
        paineis=[
            ("camadas", "Do CSV à resposta",
             "Seis fontes viram JSON Lines na Bronze, Parquet na Silver e cinco tabelas prontas para análise na Gold.",
             "Seis arquivos passam pelo data lake e viram cinco tabelas Gold."),
        ],
        rodar="Você precisa do Python 3.10 ou superior e do Docker. O envio da Bronze para o S3 é opcional.",
        passos=[
            ("Baixe e instale", "", "git clone {repo}.git\ncd tour4friends-datalake\npip install -r requirements.txt\ncp .env.example .env"),
            ("Suba o MongoDB e carregue os dados", "", "docker run -d --name tour4friends-mongo -p 27017:27017 mongo:7\npython scripts/load_csv_to_mongodb.py"),
            ("Gere as três camadas", "Os arquivos ficam em tmp/bronze, tmp/silver e tmp/gold.", "python scripts/export_mongodb_to_s3_bronze.py\npython scripts/bronze_to_silver_local.py\npython scripts/silver_to_gold_local.py"),
        ],
        fatos=("O tamanho da base", "Tudo foi gerado por código, com clientes fictícios.", [
            ("Reservas", "100.000, de 2020 a 2026"),
            ("Clientes", "30.000"),
            ("Leads no funil de vendas", "180.000"),
            ("Avaliações", "72.000"),
            ("Marketing", "84 meses de investimento"),
            ("Recomendação de roteiros", "KNN, com aplicativo em Streamlit"),
        ]),
        stack=["Python", "Pandas", "MongoDB", "Docker", "Parquet", "S3", "scikit-learn", "Streamlit"],
        nota="Projeto Integrador IV da Fatec Ipiranga, feito por Pablo Roberto, Lucas Antonio, Thiago Cardoso, William Nunes e Daniel Fernando.",
    ),
    "projeto-phoenix": dict(
        arquivo="index.html", imagens="docs/images/", titulo="Projeto Phoenix",
        resumo="Metas, hábitos, finanças e estudos em um aplicativo de desktop",
        lead="Um aplicativo de desktop que junta metas, hábitos, finanças, leitura, saúde e projetos. Os dados ficam só no seu computador.",
        legenda="Cada pena é uma das 21 tabelas do banco, e cada ponto é uma coluna.",
        abertura="Uma fênix de asas abertas formada por 21 penas, uma por tabela do banco, com 173 pontos, um por coluna.",
        paineis=[
            ("telas", "14 telas, um banco só",
             "Todas as telas usam o mesmo arquivo SQLite, guardado no seu computador.",
             "As 14 telas do aplicativo usam o mesmo banco SQLite, que tem 21 tabelas."),
        ],
        rodar="Os comandos são para o PowerShell, no Windows.",
        passos=[
            ("Baixe e instale", "", "git clone {repo}.git\ncd projeto-phoenix\npython -m venv .venv\n.\\.venv\\Scripts\\Activate.ps1\npip install -r requirements.txt"),
            ("Abra o aplicativo", "", "python main.py"),
        ],
        fatos=("O que dá para fazer", "Use Ctrl+1 a Ctrl+9 para trocar de tela.", [
            ("Metas", "Dividir em etapas e ver o progresso"),
            ("Hábitos", "Marcar o dia e acompanhar a sequência"),
            ("Finanças", "Registrar transações e exportar"),
            ("Projetos", "Organizar tarefas em Kanban ou lista"),
            ("Foco", "Usar o Pomodoro com histórico"),
            ("Diário", "Escrever com tags e salvamento automático"),
        ]),
        stack=["Python", "PyQt6", "SQLAlchemy", "SQLite", "PyQtGraph", "Matplotlib", "ReportLab", "pytest"],
        nota="",
    ),
}


def dimensoes(pasta, nome):
    svg = (pasta / f"{nome}.svg").read_text(encoding="utf-8")
    return re.search(r'width="(\d+)" height="(\d+)"', svg).groups()


def imagem(p, origem, nome, alt, preguica=True):
    l, a = dimensoes(origem, f"{nome}-pagina")
    lc, ac = dimensoes(origem, f"{nome}-pagina-celular")
    base = p["imagens"] + nome + "-pagina"
    return (f'<picture><source media="(max-width: 640px)" srcset="{base}-celular.svg" width="{lc}" height="{ac}">'
            f'<img src="{base}.svg" width="{l}" height="{a}" alt="{escape(alt)}"{" loading=lazy" if preguica else ""}></picture>')


def pagina(repo, p, origem):
    url, codigo = f"{SITE}{repo}/{p.get('caminho', '')}", GITHUB + repo
    e = escape
    botao = p.get("botao")
    acoes = (f'<a class="btn" href="{botao[1]}">{botao[0]}</a><a class="btn btn-line" href="{codigo}">Ver o código</a>' if botao
             else f'<a class="btn" href="{codigo}">Ver o código</a><a class="btn btn-line" href="#rodar">Rodar o projeto</a>')
    paineis = "\n".join(
        f'<section class="how"><div class="wrap">\n<h2>{e(t)}</h2>\n<p>{e(d)}</p>\n{imagem(p, origem, n, alt)}\n</div></section>'
        for n, t, d, alt in p["paineis"])
    passos = "\n".join(
        f'<li>\n<h3>{e(t)}</h3>{f"<p>{e(d)}</p>" if d else ""}\n<pre tabindex="0"><code>{e(c.format(repo=codigo))}</code></pre>\n</li>'
        for t, d, c in p["passos"])
    ft, fd, fatos = p["fatos"]
    linhas = "\n".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td></tr>' for a, b in fatos)
    outros = "\n".join(
        f'<li><h3><a href="{SITE}{r}/{o.get("caminho", "")}">{e(o["titulo"])}</a></h3><p>{e(o["resumo"])}</p></li>'
        for r, o in PAGINAS.items() if r != repo)
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#ffc61a">
<title>{e(p["titulo"])}, por Thiago Cardoso</title>
<meta name="description" content="{e(p["lead"])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{e(p["titulo"])}">
<meta property="og:description" content="{e(p["lead"])}">
<meta property="og:image" content="{SITE}thiago-720.jpg">
<meta property="og:locale" content="pt_BR">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/projeto.css">
</head>
<body>
<a class="skip" href="#conteudo">Pular para o conteúdo</a>
<main id="conteudo">
<div class="hero"><div class="wrap">
<nav aria-label="Navegação principal"><a href="/">Thiago Cardoso</a><a href="#rodar">Rodar</a><a href="#projetos">Outros projetos</a><a href="{codigo}">GitHub</a></nav>
<h1>{e(p["titulo"])}</h1>
<p class="lead">{e(p["lead"])}</p>
<div class="actions">{acoes}</div>
{imagem(p, origem, "abertura", p["abertura"], False)}
<p class="caption">{e(p["legenda"])}</p>
</div></div>
{paineis}
<section id="rodar"><div class="wrap">
<h2>Rodar no seu computador</h2>
<p>{e(p["rodar"])}</p>
<ol class="steps">
{passos}
</ol>
</div></section>
<section class="facts"><div class="wrap">
<h2>{e(ft)}</h2>
<p>{e(fd)}</p>
<table><tbody>
{linhas}
</tbody></table>
<ul class="stack" aria-label="Tecnologias">{"".join(f"<li>{e(s)}</li>" for s in p["stack"])}</ul>
{f'<p class="note">{e(p["nota"])}</p>' if p["nota"] else ""}
</div></section>
<section class="others" id="projetos"><div class="wrap">
<h2>Outros projetos</h2>
<ul>
{outros}
</ul>
</div></section>
</main>
<footer><div class="wrap">
<strong>Thiago Cardoso</strong>
<div class="actions"><a class="btn" href="/">Ver o portfólio</a><a class="btn btn-line" href="https://www.linkedin.com/in/analyticsthiagocardoso/">LinkedIn</a></div>
</div></footer>
</body>
</html>
"""


if __name__ == "__main__":
    raiz = Path(sys.argv[1])
    for repo, p in PAGINAS.items():
        destino = raiz / repo / p["arquivo"]
        origem = raiz / repo / p.get("origem", "docs/images")
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(pagina(repo, p, origem), encoding="utf-8")
        print(destino)
