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
    "223 suspeitas": "223 suspicious", "35 pontos ou mais": "35 points or more",
    "6.131 filmes": "6,131 movies", "2.676 séries": "2,676 series",
    "Concluídas": "Completed", "Canceladas": "Cancelled", "Reagendadas": "Rescheduled",
}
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
    pontos, raios = pontilhar(sum(json.loads((ARTE / "estrelas.json").read_text()).values()))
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
    print("artes prontas em", site)
