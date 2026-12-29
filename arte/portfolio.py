"""Gera as artes do portfólio (thiago-code-lab.github.io), em português e inglês.

    python arte/portfolio.py ../thiago-code-lab.github.io
"""

import json
import sys
from pathlib import Path

import numpy as np
import gerar
import projetos
from gerar import AMARELO, ARTE, CLARO, PRETO, pontilhar
from projetos import MOSTARDA, recortar

NEVOA, CINZA = "#F0F0F4", "#77747F"
INGLES = {
    "domínio": "domain", "entrada única": "single entry point", "aplicação em contêineres": "containerized app", "dados": "data",
    "Código": "Code", "Teste": "Test", "rede": "network", "acessos": "access", "arquivos": "files", "servidores": "servers",
    "banco de dados": "database", "monitoramento": "monitoring",
    "223 suspeitas": "223 suspicious", "35 pontos ou mais": "35 points or more",
    "6.131 filmes": "6,131 movies", "2.676 séries": "2,676 series",
    "Concluídas": "Completed", "Canceladas": "Cancelled", "Reagendadas": "Rescheduled",
}


def fluxo(largura, altura, fundo, trilhas, por_trilha, segundos, nos, descricao):
    """Pontos que seguem as trilhas e passam por caixas com nome. nos: x, y, nome, papel."""
    estilo = [f".d{{animation:f {segundos}s linear infinite}}"
              "@keyframes f{0%{offset-distance:0%;opacity:0}5%{opacity:1}94%{opacity:1}100%{offset-distance:100%;opacity:0}}"]
    estilo += [f'.t{i}{{offset-path:path("{d}")}}' for i, d in enumerate(trilhas)]
    corpo = f'<g fill="none" stroke="{PRETO}" stroke-opacity=".22" stroke-width="2">{"".join(f"<path d=\"{d}\"/>" for d in trilhas)}</g>'
    corpo += f'<g fill="{PRETO}">' + "".join(
        f'<circle class="d t{t}" r="4.4" style="offset-distance:{(i + t * 0.37) / por_trilha * 100 % 100:.0f}%;'
        f'animation-delay:-{(i + t * 0.37) / por_trilha * segundos % segundos:.2f}s"/>'
        for t in range(len(trilhas)) for i in range(por_trilha)) + "</g>"
    for x, y, nome, papel in nos:
        if papel is None:  # origem: o nome vai dentro da caixa
            corpo += f'<rect x="{x - 105}" y="{y - 28}" width="210" height="56" rx="8" fill="{PRETO}"/>'
            corpo += gerar.TITULO.escrever(nome, x, y + 9, 25, fundo, "meio")
            continue
        corpo += f'<rect x="{x - 44}" y="{y - 32}" width="88" height="64" rx="8" fill="{fundo}" stroke="{PRETO}" stroke-width="4"/>'
        corpo += gerar.TITULO.escrever(nome, x, y + 64, 25, PRETO, "meio")
        if papel:
            corpo += gerar.TEXTO.escrever(papel, x, y + 92, 23, PRETO, "meio")
    return gerar.svg(largura, altura, fundo, descricao, corpo, "".join(estilo))


def compass():
    xs = (84, 246, 408, 556)
    trilhas = [f"M0 {120 + d}L640 {120 + d}" for d in (-16, 0, 16)]
    return fluxo(640, 230, AMARELO, trilhas, 14, 9, [(x, 120, n, "") for x, n in zip(xs, ("Código", "Build", "Teste", "Deploy"))],
                 "Código passa por build, teste e deploy.")


def pixxel():
    servicos = [("VPC", "rede"), ("IAM", "acessos"), ("S3", "arquivos"), ("EC2", "servidores"), ("RDS", "banco de dados"), ("CloudWatch", "monitoramento")]
    nos = [(110 + 210 * (i % 3), 210 + 170 * (i // 3), *s) for i, s in enumerate(servicos)]
    trilhas = []
    for x, y, *_ in nos:
        lado = x - 105 if y > 300 else x
        trilhas.append(f"M320 60C320 130 {lado} 90 {lado} 170" + (f"L{lado} {y - 60}C{lado} {y} {x - 80} {y} {x} {y}" if y > 300 else f"L{x} {y}"))
    return fluxo(640, 490, NEVOA, trilhas, 9, 7, [(320, 30, "Terraform", None)] + nos, "Terraform cria VPC, IAM, S3, EC2, RDS e CloudWatch.")


# nome: função, cortes do título (tela grande, celular), fundo, cor do texto, trocas de cor nos pontos
ARTES = {
    "cloudstudy": (gerar.cloudstudy, 180, 236, PRETO, None, {}),
    "fraudes": (projetos.fraudes_abertura, 212, 262, PRETO, CLARO, {PRETO: AMARELO, MOSTARDA: CINZA}),
    "netflix": (projetos.netflix_abertura, 222, 268, NEVOA, None, {}),
    "t4f": (projetos.t4f_abertura, 186, 312, AMARELO, None, {}),
    "datalake": (projetos.datalake_abertura, 188, 288, NEVOA, None, {CLARO: AMARELO}),
    "phoenix": (projetos.phoenix_abertura, 214, 312, AMARELO, None, {}),
}
SO_NOMES = {"t4f", "phoenix"}  # não têm texto a traduzir
DIAS = 2068  # pontos do retrato: dias de estudo e trabalho somados até 29/12/2026
idioma, cor_texto = "pt", None


def adaptar(fonte):
    original = fonte.escrever

    def escrever(texto, x, y, tam, cor, *resto, **extra):
        if idioma == "en":
            texto = INGLES.get(texto, texto)
        # a cor do texto vai marcada para não ser trocada junto com a dos pontos
        return original(texto, x, y, tam, "@" + (cor_texto or cor)[1:], *resto, **extra)

    fonte.escrever = escrever


if __name__ == "__main__":
    site = Path(sys.argv[1]) / "assets"
    (site / "artes").mkdir(exist_ok=True)
    pontos, raios = pontilhar(DIAS)
    # x, y e raio em 1/64 de pixel da foto reduzida à metade (627 x 453)
    np.round(np.c_[pontos, raios] * 64).astype("<u2").tofile(site / "retrato.bin")
    adaptar(gerar.TITULO), adaptar(gerar.TEXTO)
    for nome, (desenhar, topo, topo_celular, fundo, texto, trocas) in ARTES.items():
        for idioma in ("pt", "en") if nome not in SO_NOMES else ("pt",):
            for sufixo, pequeno, corte in (("", False, topo), ("-celular", True, topo_celular)):
                cor_texto = texto
                topo_svg, clip, corpo = recortar(desenhar(pequeno), corte).partition("/></clipPath>")
                velho = PRETO if nome == "cloudstudy" else AMARELO
                corpo = corpo.replace(f'fill="{velho}"', 'fill="$fundo"', 1)
                # marca antes de trocar, para uma cor nova não ser trocada de novo
                for i, antiga in enumerate(trocas):
                    corpo = corpo.replace(antiga, f"$cor{i}")
                for i, nova in enumerate(trocas.values()):
                    corpo = corpo.replace(f"$cor{i}", nova)
                corpo = corpo.replace("$fundo", fundo).replace('fill="@', 'fill="#')
                lingua = "-en" if idioma == "en" else ""
                (site / "artes" / f"{nome}{lingua}{sufixo}.svg").write_text(topo_svg + clip + corpo, encoding="utf-8")
    cor_texto = None
    for nome, desenhar in (("compass", compass), ("pixxel", pixxel)):
        for idioma in ("pt", "en"):
            desenho = desenhar().replace('fill="@', 'fill="#')
            for sufixo in ("", "-celular"):
                (site / "artes" / f"{nome}{'-en' if idioma == 'en' else ''}{sufixo}.svg").write_text(desenho, encoding="utf-8")
    print("artes prontas em", site)
