"""Gera as imagens do README e atualiza os números das estrelas.

Cada ponto do retrato vale uma estrela dos guias. O GitHub Actions roda
este arquivo todo dia; se o total mudou, o retrato é redesenhado.

    python arte/gerar.py            busca as estrelas na API do GitHub
    python arte/gerar.py --local    usa os números já gravados em estrelas.json
"""

import json
import os
import re
import sys
import urllib.request
from pathlib import Path

import numpy as np
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from PIL import Image
from scipy.spatial import cKDTree

ARTE = Path(__file__).parent
RAIZ = ARTE.parent
DONO = "Thiago-code-lab"
GUIAS = {
    "saa": "aws-certified-solutions-architect-associate-brasil",
    "clf": "aws-certified-cloud-practitioner-brasil",
    "aif": "aws-certified-ai-practitioner-brasil",
    "sap": "aws-certified-solutions-architect-professional-brasil",
}
AMARELO, PRETO, CLARO, APAGADO = "#FFC61A", "#15141A", "#FFFFFF", "#4A4853"
EIXO = 294  # centro do rosto em retrato.png
SEM_MOVIMENTO = "@media(prefers-reduced-motion:reduce){*{animation:none!important}}"


# ---------- dados ----------


def buscar_estrelas():
    cabecalho = {"Accept": "application/vnd.github+json", "User-Agent": "perfil-readme"}
    if token := os.getenv("GITHUB_TOKEN"):
        cabecalho["Authorization"] = f"Bearer {token}"
    estrelas = {}
    for sigla, repo in GUIAS.items():
        pedido = urllib.request.Request(
            f"https://api.github.com/repos/{DONO}/{repo}", headers=cabecalho
        )
        with urllib.request.urlopen(pedido, timeout=30) as resposta:
            estrelas[sigla] = int(json.load(resposta)["stargazers_count"])
    return estrelas


def milhar(numero):
    return f"{numero:,}".replace(",", ".")


# ---------- texto como desenho (o GitHub não carrega fontes externas) ----------


class Fonte:
    def __init__(self, arquivo, espaco=0.0):
        self.fonte = TTFont(ARTE / "fontes" / arquivo)
        self.glifos = self.fonte.getGlyphSet()
        self.mapa = self.fonte.getBestCmap()
        self.em = self.fonte["head"].unitsPerEm
        self.espaco = espaco

    def largura(self, texto, tamanho):
        soma = sum(self.glifos[self.mapa[ord(c)]].width for c in texto)
        return (soma / self.em + self.espaco * len(texto)) * tamanho

    def escrever(self, texto, x, y, tamanho, cor, ancora="inicio"):
        if ancora == "meio":
            x -= self.largura(texto, tamanho) / 2
        escala, partes = tamanho / self.em, []
        for c in texto:
            glifo = self.glifos[self.mapa[ord(c)]]
            pena = SVGPathPen(self.glifos, ntos=lambda n: f"{n:.1f}".rstrip("0").rstrip("."))
            glifo.draw(TransformPen(pena, (escala, 0, 0, -escala, x, y)))
            partes.append(pena.getCommands())
            x += glifo.width * escala + self.espaco * tamanho
        return f'<path fill="{cor}" d="{"".join(partes)}"/>'


TITULO = Fonte("archivo-titulo.ttf", -0.02)
TEXTO = Fonte("archivo-texto.ttf")


def linhas(fonte, textos, x, y, tamanho, cor, entrelinha=1.32, ancora="inicio"):
    return "".join(
        fonte.escrever(t, x, y + i * tamanho * entrelinha, tamanho, cor, ancora) for i, t in enumerate(textos)
    )


def svg(largura, altura, fundo, descricao, corpo, estilo=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {largura} {altura}" '
        f'width="{largura}" height="{altura}" role="img" aria-label="{descricao}">'
        f"<style>{estilo}{SEM_MOVIMENTO}</style>"
        f'<clipPath id="q"><rect width="{largura}" height="{altura}" rx="14"/></clipPath>'
        f'<g clip-path="url(#q)"><rect width="{largura}" height="{altura}" fill="{fundo}"/>'
        f"{corpo}</g></svg>\n"
    )


# ---------- retrato: um ponto por estrela ----------


def pontilhar(total, passos=30):
    """Pontilhismo por diagramas de Voronoi ponderados (Secord, 2002)."""
    imagem = np.asarray(Image.open(ARTE / "retrato.png")).astype(float) / 255
    tinta, peso = imagem[..., 0].ravel(), imagem[..., 1].ravel()
    ys, xs = np.mgrid[0 : imagem.shape[0], 0 : imagem.shape[1]]
    pixels = np.c_[xs.ravel() + 0.5, ys.ravel() + 0.5]
    dentro = peso > 0
    pixels, tinta, peso = pixels[dentro], tinta[dentro], peso[dentro]
    sorteio = np.random.default_rng(42)
    pontos = pixels[sorteio.choice(len(pixels), total, replace=False, p=peso / peso.sum())]
    for _ in range(passos):
        dono = cKDTree(pontos).query(pixels)[1]
        massa = np.bincount(dono, peso, total)
        centro = np.c_[
            np.bincount(dono, peso * pixels[:, 0], total),
            np.bincount(dono, peso * pixels[:, 1], total),
        ]
        pontos = np.where(massa[:, None] > 0, centro / np.maximum(massa, 1e-9)[:, None], pontos)
    dono = cKDTree(pontos).query(pixels)[1]
    raios = np.sqrt(np.bincount(dono, tinta, total) / np.pi)
    return pontos, np.maximum(raios, 0.8)


def retrato(pontos, raios, x, y, escala, grupos=36):
    """Cada grupo entra de um lado; juntos, formam o rosto."""
    sorteio = np.random.default_rng(7)
    grupo = sorteio.integers(0, grupos, len(pontos))
    partes = []
    for g in range(grupos):
        angulo, distancia = sorteio.uniform(0, 2 * np.pi), sorteio.uniform(160, 620)
        dx, dy = np.cos(angulo) * distancia, np.sin(angulo) * distancia * 0.7
        circulos = "".join(
            f'<circle cx="{x + p[0] * escala:.1f}" cy="{y + p[1] * escala:.1f}" r="{r * escala:.1f}"/>'
            for p, r in zip(pontos[grupo == g], raios[grupo == g])
        )
        partes.append(
            f'<g class="p" style="--x:{dx:.0f}px;--y:{dy:.0f}px;'
            f'animation-delay:{sorteio.uniform(0, 0.5):.2f}s">{circulos}</g>'
        )
    return f'<g fill="{PRETO}">{"".join(partes)}</g>'


def abertura(total, pontos, raios, pequeno):
    estilo = (
        ".p{animation:v 2.4s cubic-bezier(.16,.9,.25,1) backwards}"
        "@keyframes v{from{transform:translate(var(--x),var(--y));opacity:0}}"
    )
    numero = f"{milhar(total)} pontos"
    if pequeno:
        corpo = (
            retrato(pontos, raios, 320 - EIXO * 1.17, 452, 1.17)
            + linhas(TITULO, ["Thiago", "Cardoso"], 320, 118, 104, PRETO, 0.98, "meio")
            + TEXTO.escrever("Cloud & Data Engineer, São Paulo", 320, 290, 34, PRETO, "meio")
            + TITULO.escrever(numero, 320, 378, 42, PRETO, "meio")
            + linhas(TEXTO, ["um para cada estrela dos meus", "guias gratuitos de AWS"], 320, 420, 30, PRETO, 1.32, "meio")
        )
        largura, altura = 640, 980
    else:
        corpo = (
            retrato(pontos, raios, 600 - EIXO * 1.316, 286, 1.316)
            + TITULO.escrever("Thiago Cardoso", 600, 134, 108, PRETO, "meio")
            + TEXTO.escrever("Cloud & Data Engineer, São Paulo", 600, 190, 34, PRETO, "meio")
            + TEXTO.escrever(f"{numero}, um para cada estrela dos meus guias gratuitos de AWS", 600, 240, 27, PRETO, "meio")
        )
        largura, altura = 1200, 882
    descricao = (
        f"Thiago Cardoso, Cloud &amp; Data Engineer em São Paulo. Retrato feito com {milhar(total)} "
        "pontos, um para cada estrela dos guias gratuitos de AWS."
    )
    return svg(largura, altura, AMARELO, descricao, corpo, estilo)


# ---------- CloudStudy: 300 usuários atravessando a arquitetura ----------


def cloudstudy(pequeno):
    # u anda no sentido do fluxo, v na transversal
    if pequeno:
        largura, altura = 640, 1030
        ponto = lambda u, v: (150 + v * 0.62, 306 + u * 0.66)
        nos = [(120, 0, "Route 53", "domínio"), (360, 0, "Load Balancer", "entrada única"),
               (640, 0, "ECS / Fargate", "aplicação em contêineres"), (940, 0, "RDS PostgreSQL", "dados")]
    else:
        largura, altura = 1200, 620
        ponto = lambda u, v: (u + 100, 370 + v)
        nos = [(120, 0, "Route 53", "domínio"), (360, 0, "Load Balancer", "entrada única"),
               (640, 130, "ECS / Fargate", "aplicação em contêineres"), (940, 0, "RDS PostgreSQL", "dados")]
    f = lambda u, v: "{:.0f} {:.0f}".format(*ponto(u, v))
    sorteio = np.random.default_rng(48)
    estilo = [
        ".d{animation:f 11s linear infinite}"
        "@keyframes f{0%{offset-distance:0%;opacity:0}4%{opacity:1}94%{opacity:1}100%{offset-distance:100%;opacity:0}}"
    ]
    trilhas = []
    for i in range(15):
        entrada, tarefa = -160 + i * 320 / 14, (-130, 0, 130)[i % 3]
        desvio = (i // 3 - 2) * 8
        d = (
            f"M{f(-120, entrada)}C{f(20, entrada)} {f(20, desvio)} {f(120, desvio)}L{f(360, desvio)}"
            f"C{f(500, desvio)} {f(500, tarefa + desvio)} {f(640, tarefa + desvio)}"
            f"C{f(790, tarefa + desvio)} {f(790, desvio)} {f(940, desvio)}"
        )
        trilhas.append(d)
        estilo.append(f'.t{i}{{offset-path:path("{d}")}}')
    corpo = f'<g fill="none" stroke="#33313B" stroke-width="2">{"".join(f"<path d=\"{d}\"/>" for d in trilhas)}</g>'
    pontos = "".join(
        f'<circle class="d t{i % 15}" r="{4.2 if not pequeno else 4.6}" '
        f'style="offset-distance:{(i * 61.8) % 100:.0f}%;animation-delay:-{(i * 11 * 0.618) % 11 + sorteio.uniform(0, 0.05):.2f}s"/>'
        for i in range(300)
    )
    corpo += f'<g fill="{AMARELO}">{pontos}</g>'
    # estações
    caixas = [(120, 0), (360, 0), (640, -130), (640, 0), (640, 130), (940, 0)]
    for u, v in caixas:
        x, y = ponto(u, v)
        w, h = (56, 44) if pequeno else (92, 72)
        if (u, v) == (940, 0):
            w, h = (120, 60) if pequeno else (96, 128)
        corpo += (
            f'<rect x="{x - w / 2:.0f}" y="{y - h / 2:.0f}" width="{w}" height="{h}" rx="8" '
            f'fill="{PRETO}" stroke="{AMARELO}" stroke-width="4"/>'
        )
    for u, v, nome, papel in nos:
        x, y = ponto(u, v)
        if pequeno:
            corpo += TITULO.escrever(nome, 292, y + 2, 29, CLARO) + TEXTO.escrever(papel, 292, y + 34, 25, "#C9C7D1")
        else:
            base = y + (98 if u == 940 else 70)
            corpo += TITULO.escrever(nome, x, base, 24, CLARO, "meio") + TEXTO.escrever(papel, x, base + 29, 22, "#C9C7D1", "meio")
    if pequeno:
        corpo += TITULO.escrever("CloudStudy", 320, 92, 72, CLARO, "meio") + linhas(
            TEXTO, ["Cada ponto é um dos 300 usuários", "das primeiras 48 horas"], 320, 140, 31, CLARO, 1.32, "meio")
    else:
        corpo += TITULO.escrever("CloudStudy", 600, 102, 72, CLARO, "meio") + TEXTO.escrever(
            "Cada ponto é um dos 300 usuários das primeiras 48 horas", 600, 150, 28, CLARO, "meio")
    return svg(largura, altura, PRETO,
               "CloudStudy na AWS: 300 pontos, os usuários das primeiras 48 horas, passam por Route 53, "
               "Load Balancer, ECS/Fargate e RDS PostgreSQL.", corpo, "".join(estilo))


# ---------- fraudes: 1.000 transações, 223 suspeitas ----------


def fraudes(pequeno):
    suspeitas = json.loads((ARTE / "suspeitas.json").read_text())
    colunas = 25 if pequeno else 50
    passo = 23.2 if pequeno else 22.2
    x0, y0 = (42, 240) if pequeno else (56, 206)
    fileiras = 1000 // colunas
    largura = 640 if pequeno else 1200
    altura = int(y0 + (fileiras - 1) * passo + 46)
    fim = x0 + (colunas - 1) * passo
    base = "".join(f"M{x0} {y0 + f * passo:.1f}H{fim + 1:.1f}" for f in range(fileiras))
    corpo = f'<path d="{base}" fill="none" stroke="{APAGADO}" stroke-width="9" stroke-linecap="round" stroke-dasharray="0 {passo}"/>'
    for c in range(colunas):
        d = "".join(
            f"M{x0 + c * passo:.1f} {y0 + (i // colunas) * passo:.1f}h0" for i in suspeitas if i % colunas == c
        )
        corpo += f'<path class="s" style="animation-delay:{c * 3.2 / colunas:.2f}s" d="{d}"/>'
    corpo += f'<rect class="b" x="{x0 - 14}" y="{y0 - 18}" width="3" height="{(fileiras - 1) * passo + 36:.0f}" fill="{AMARELO}"/>'
    estilo = (
        f".s{{fill:none;stroke:{AMARELO};stroke-width:16;stroke-linecap:round;animation:s 14s infinite backwards}}"
        f"@keyframes s{{0%{{stroke:{APAGADO};stroke-width:9}}2%{{stroke:{CLARO};stroke-width:24}}5%,94%{{stroke:{AMARELO};stroke-width:16}}100%{{stroke:{APAGADO};stroke-width:9}}}}"
        ".b{opacity:0;animation:b 14s linear infinite}"
        f"@keyframes b{{0%{{opacity:1;transform:translateX(0)}}23%{{opacity:1;transform:translateX({fim - x0 + 24:.0f}px)}}23.5%,100%{{opacity:0;transform:translateX({fim - x0 + 24:.0f}px)}}}}"
    )
    if pequeno:
        corpo += linhas(TITULO, ["1.000 transações,", "223 suspeitas"], 320, 76, 49, CLARO, 1.08, "meio") + TEXTO.escrever(
            "Demonstração com dados sintéticos", 320, 188, 31, CLARO, "meio")
    else:
        corpo += TITULO.escrever("1.000 transações, 223 suspeitas", 600, 92, 54, CLARO, "meio") + TEXTO.escrever(
            "Resultado da demonstração do pipeline, com dados sintéticos", 600, 140, 28, CLARO, "meio")
    return svg(largura, altura, PRETO,
               "Mil pontos, um por transação sintética. O pipeline destaca 223 como suspeitas.", corpo, estilo)


# ---------- Netflix: 8.807 títulos ----------


def netflix(pequeno):
    filmes, total = 6131, 8807
    largura = 640 if pequeno else 1200
    fileiras = 68 if pequeno else 44
    util = largura - (76 if pequeno else 110)
    passo = util / (total / fileiras)
    x0, y0 = (38, 270) if pequeno else (56, 236)
    altura = int(y0 + fileiras * passo + 42)

    def bloco(inicio, fim, cor):
        # preenche coluna a coluna, de cima para baixo
        d, c0, c1 = "", inicio // fileiras, (fim - 1) // fileiras
        for f in range(fileiras):
            a = c0 + (1 if c0 * fileiras + f < inicio else 0)
            b = c1 - (1 if c1 * fileiras + f >= fim else 0)
            d += f"M{x0 + a * passo:.2f} {y0 + f * passo:.2f}H{x0 + b * passo + 0.5:.2f}"
        return (
            f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="{passo * 0.66:.2f}" '
            f'stroke-linecap="round" stroke-dasharray="0 {passo:.4f}"/>'
        )

    corte = x0 + filmes / fileiras * passo
    corpo = (
        f'<clipPath id="c"><rect class="c" x="{x0 - 8}" y="{y0 - 10}" width="{util + 24:.0f}" height="{fileiras * passo + 20:.0f}"/></clipPath>'
        f'<g clip-path="url(#c)">{bloco(0, filmes, "#A9A7B3")}{bloco(filmes, total, AMARELO)}</g>'
    )
    tam = 28 if pequeno else 26
    corpo += TITULO.escrever("6.131 filmes", x0 - 4, y0 - 26, tam, "#C9C7D1")
    corpo += TITULO.escrever("2.676 séries", corte - (54 if pequeno else 0), y0 - 26, tam, AMARELO)
    if pequeno:
        corpo += linhas(TITULO, ["8.807 títulos,", "um banco"], 320, 76, 49, CLARO, 1.08, "meio") + TEXTO.escrever(
            "Do CSV da Netflix ao PostgreSQL", 320, 188, 31, CLARO, "meio")
    else:
        corpo += TITULO.escrever("8.807 títulos, um banco", 600, 92, 56, CLARO, "meio") + TEXTO.escrever(
            "Catálogo da Netflix, do CSV ao PostgreSQL", 600, 140, 28, CLARO, "meio")
    estilo = (
        ".c{transform-box:fill-box;transform-origin:0 0;animation:c 14s cubic-bezier(.3,0,.2,1) infinite}"
        "@keyframes c{0%{transform:scaleX(0)}24%,96%{transform:scaleX(1)}100%{transform:scaleX(0)}}"
    )
    return svg(largura, altura, PRETO,
               "8.807 pontos, um por título do catálogo: 6.131 filmes e 2.676 séries.", corpo, estilo)


# ---------- README ----------


def atualizar_readme(estrelas):
    arquivo = RAIZ / "README.md"
    texto = arquivo.read_text(encoding="utf-8")
    valores = {**estrelas, "total": sum(estrelas.values())}
    for sigla, valor in valores.items():
        texto, vezes = re.subn(
            rf"(<!--{sigla}-->)[\d.]*(<!--/-->)", rf"\g<1>{milhar(valor)}\g<2>", texto
        )
        if not vezes:
            raise SystemExit(f"README sem o marcador {sigla}")
    arquivo.write_text(texto, encoding="utf-8")


def main():
    registro = ARTE / "estrelas.json"
    estrelas = json.loads(registro.read_text()) if "--local" in sys.argv else buscar_estrelas()
    total = sum(estrelas.values())
    if total < 1000:
        raise SystemExit(f"Total de estrelas inesperado: {total}. Nada foi alterado.")
    pontos, raios = pontilhar(total)
    for sufixo, pequeno in (("", False), ("-celular", True)):
        (ARTE / f"abertura{sufixo}.svg").write_text(abertura(total, pontos, raios, pequeno), encoding="utf-8")
        (ARTE / f"cloudstudy{sufixo}.svg").write_text(cloudstudy(pequeno), encoding="utf-8")
        (ARTE / f"fraudes{sufixo}.svg").write_text(fraudes(pequeno), encoding="utf-8")
        (ARTE / f"netflix{sufixo}.svg").write_text(netflix(pequeno), encoding="utf-8")
    registro.write_text(json.dumps(estrelas) + "\n")
    atualizar_readme(estrelas)
    print(f"{milhar(total)} estrelas, {milhar(len(pontos))} pontos")


if __name__ == "__main__":
    main()
