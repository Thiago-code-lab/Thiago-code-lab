"""Desenha as imagens dos READMEs dos projetos, no mesmo visual do perfil.

    python arte/projetos.py fraudes ../aws-streaming-fraud-detection/docs/images
    python arte/projetos.py netflix ../data-engineering-netflix/docs/images
    python arte/projetos.py t4f ../Dashboards-Tour4Friends/docs/images

Todo ponto representa um dado do projeto. As contagens estão em projetos.json.
"""

import json
import sys
from pathlib import Path

import numpy as np
from gerar import AMARELO, APAGADO, ARTE, CLARO, PRETO, TEXTO, TITULO, linhas, svg

DADOS = json.loads((ARTE / "projetos.json").read_text(encoding="utf-8"))
MOSTARDA, CINZA = "#946200", "#C9C7D1"


def carreiras(x, base, total, por_linha, passo, inicio=0):
    """Traços pontilhados que empilham pontos de baixo para cima."""
    d, i = "", inicio
    while i < inicio + total:
        linha, coluna = divmod(i, por_linha)
        quantos = min(por_linha - coluna, inicio + total - i)
        y = base - linha * passo
        d += f"M{x + coluna * passo:.1f} {y:.1f}h{(quantos - 1) * passo + 0.1:.1f}"
        i += quantos
    return d


def pontilhado(d, passo, cor, extra=""):
    return (
        f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="{passo * 0.74:.2f}" '
        f'stroke-linecap="round" stroke-dasharray="0 {passo}"{extra}/>'
    )


# ---------- fraudes ----------


def fraudes_abertura(pequeno):
    pontuacoes = {int(k): v for k, v in DADOS["fraudes"]["pontuacoes"].items()}
    if pequeno:
        largura, altura, x0, vao, por_linha, passo, base = 640, 860, 36, 27.4, 5, 5.0, 776
    else:
        largura, altura, x0, vao, por_linha, passo, base = 1200, 780, 56, 52.4, 6, 8.0, 706
    corpo = ""
    for pontos, quantidade in pontuacoes.items():
        x = x0 + pontos / 5 * vao
        corpo += pontilhado(
            carreiras(x, base, quantidade, por_linha, passo), passo,
            PRETO if pontos >= 35 else MOSTARDA,
            f' class="q" style="animation-delay:{pontos * 0.012:.2f}s"',
        )
    corte = x0 + 7 * vao - vao * 0.2
    topo = base - (262 if pequeno else 330)
    corpo += f'<path d="M{corte:.0f} {topo}V{base + 12}" stroke="{PRETO}" stroke-width="3"/>'
    tam = 25 if pequeno else 24
    corpo += TITULO.escrever("223 suspeitas", corte + 14, topo + 20, 34 if pequeno else 40, PRETO)
    corpo += TEXTO.escrever("35 pontos ou mais", corte + 15, topo + 54, 28 if pequeno else 26, PRETO)
    for marca in (0, 35, 70, 100):
        corpo += TEXTO.escrever(str(marca), x0 + marca / 5 * vao + por_linha * passo / 2, base + 42, tam, PRETO, "meio")
    if pequeno:
        corpo += linhas(TITULO, ["Detecção de", "fraudes na AWS"], 34, 84, 55, PRETO, 1.1)
        corpo += linhas(TEXTO, ["1.000 transações sintéticas,", "cada uma na sua pontuação de risco"], 37, 206, 30, PRETO)
    else:
        corpo += TITULO.escrever("Detecção de fraudes na AWS", 52, 100, 59, PRETO)
        corpo += linhas(TEXTO, ["1.000 transações sintéticas,", "cada uma na sua pontuação de risco"], 56, 158, 29, PRETO)
    estilo = (
        ".q{animation:q 1.5s cubic-bezier(.3,0,.25,1) backwards}"
        f"@keyframes q{{from{{transform:translateY(-{altura}px)}}}}"
    )
    return svg(largura, altura, AMARELO,
               "Mil transações sintéticas empilhadas pela pontuação de risco. 223 têm 35 pontos ou mais e são suspeitas.",
               corpo, estilo)


def fraudes_decisao(pequeno):
    regras = DADOS["fraudes"]["exemplo"]
    largura = 640 if pequeno else 1200
    passo = 16.4 if pequeno else 17.6
    x0, y0, vao = (38, 238, 86) if pequeno else (478, 214, 54)
    corpo, contador = "", 0
    for i, (nome, peso) in enumerate(regras):
        y = y0 + i * vao
        if pequeno:
            corpo += TEXTO.escrever(nome, x0 - 6, y, 28, CLARO)
            y += 28
            corpo += TITULO.escrever(f"+{peso}", 600 - TITULO.largura(f"+{peso}", 28), y - 28, 28, AMARELO)
        else:
            corpo += TEXTO.escrever(nome, 54, y + 9, 27, CLARO)
            corpo += TITULO.escrever(f"+{peso}", x0 + 35 * passo + 6, y + 9, 26, AMARELO)
        corpo += "".join(
            f'<circle class="r" cx="{x0 + k * passo:.1f}" cy="{y}" r="6" style="animation-delay:{(contador + k) * 0.045:.2f}s"/>'
            for k in range(peso)
        )
        contador += peso
    y = y0 + len(regras) * vao + (24 if pequeno else 34)
    corpo = f'<g fill="{AMARELO}">{corpo}</g><path d="M{x0 - 8 if pequeno else 54} {y - 30}H{600 if pequeno else 1148}" stroke="{APAGADO}" stroke-width="2"/>'
    if pequeno:
        corpo += TITULO.escrever("100 pontos", 32, y + 34, 50, AMARELO) + linhas(
            TEXTO, ["A soma dá 125 e o limite é 100.", "Resultado: risco alto"], 36, y + 78, 29, CLARO)
        altura = y + 156
        corpo += linhas(TITULO, ["Por que ela", "é suspeita"], 34, 78, 52, CLARO, 1.08) + TEXTO.escrever(
            "Um ponto para cada ponto de risco", 37, 186, 30, CLARO)
    else:
        corpo += TITULO.escrever("100 pontos", x0 - 8, y + 34, 50, AMARELO) + linhas(
            TEXTO, ["A soma dá 125 e o limite é 100.", "Resultado: risco alto"], 54, y + 12, 27, CLARO)
        altura = y + 84
        corpo += TITULO.escrever("Por que ela é suspeita", 50, 92, 56, CLARO) + TEXTO.escrever(
            "A transação de exemplo, um ponto para cada ponto de risco", 54, 140, 28, CLARO)
    estilo = (
        ".r{animation:r 14s infinite backwards}"
        "@keyframes r{0%{opacity:0}1%{opacity:1}96%{opacity:1}100%{opacity:0}}"
    )
    return svg(largura, altura, PRETO,
               "Seis regras acionadas somam 125 pontos. O limite é 100, e a transação é classificada como risco alto.",
               corpo, estilo)


def fraudes_arquitetura(pequeno):
    nos = [("Gerador", "Python"), ("S3 Raw", "JSON"), ("Regras", "pontuação"), ("S3 Processed", "Parquet"), ("Glue + Athena", "consultas SQL")]
    if pequeno:
        largura, altura = 640, 1010
        ponto = lambda i, v: (150 + v * 0.8, 290 + i * 150)
    else:
        largura, altura = 1200, 530
        ponto = lambda i, v: (122 + i * 232, 370 - v)
    f = lambda i, v: "{:.0f} {:.0f}".format(*ponto(i, v))
    estilo, trilhas, bolas = [
        ".d{animation:f 10s linear infinite}@keyframes f{0%{offset-distance:0%}100%{offset-distance:100%}}"
    ], "", ""
    for t in range(5):
        desvio = (t - 2) * 9
        d = f"M{f(0, desvio)}L{f(4, desvio)}"
        trilhas += f'<path d="{d}"/>'
        estilo.append(f'.t{t}{{offset-path:path("{d}")}}')
    lado = -1 if pequeno else 1
    curva = f"M{f(0, 0)}C{f(0.1, 150 * lado)} {f(0.9, 150 * lado)} {f(1, 0)}"
    trilhas += f'<path d="{curva}" stroke-dasharray="6 8"/>'
    estilo.append(f'.t9{{offset-path:path("{curva}");animation-duration:4s}}')
    bolas = "".join(
        f'<circle class="d t{i % 5}" r="4.6" style="offset-distance:{a * 100:.0f}%;animation-delay:-{a * 10:.2f}s"/>'
        for i, a in enumerate(np.random.default_rng(5).random(120))
    ) + "".join(
        f'<circle class="d t9" r="3.4" fill="{CINZA}" style="offset-distance:{i * 100 / 9:.0f}%;animation-delay:-{i * 4 / 9:.2f}s"/>'
        for i in range(9)
    )
    corpo = f'<g fill="none" stroke="#33313B" stroke-width="2">{trilhas}</g><g fill="{AMARELO}">{bolas}</g>'
    for i, (nome, papel) in enumerate(nos):
        x, y = ponto(i, 0)
        w, h = (92, 60) if pequeno else (104, 78)
        corpo += f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="8" fill="{PRETO}" stroke="{AMARELO}" stroke-width="4"/>'
        if pequeno:
            corpo += TITULO.escrever(nome, 292, y + 2, 29, CLARO) + TEXTO.escrever(papel, 292, y + 36, 26, CINZA)
        else:
            corpo += TITULO.escrever(nome, x, y + 74, 24, CLARO, "meio") + TEXTO.escrever(papel, x, y + 104, 23, CINZA, "meio")
    if pequeno:
        corpo += TEXTO.escrever("Kinesis + Lambda, opcional", 292, 372, 25, CINZA)
        corpo += linhas(TITULO, ["Do evento", "à consulta"], 34, 78, 52, CLARO, 1.08) + TEXTO.escrever(
            "O caminho em lote na AWS", 37, 186, 30, CLARO)
    else:
        corpo += TEXTO.escrever("Kinesis + Lambda, opcional", 238, 238, 23, CINZA, "meio")
        corpo += TITULO.escrever("Do evento à consulta", 50, 92, 56, CLARO) + TEXTO.escrever(
            "O caminho em lote na AWS, com streaming opcional", 54, 140, 28, CLARO)
    return svg(largura, altura, PRETO,
               "Gerador, S3 Raw, motor de regras, S3 Processed em Parquet, Glue e Athena. Kinesis e Lambda são um caminho opcional.",
               corpo, "".join(estilo))


# ---------- Netflix ----------


def netflix_abertura(pequeno):
    anos = DADOS["netflix"]["anos"]
    if pequeno:
        anos = [a for a in anos if a[0] >= 2014]
        largura, altura, x0, vao, por_linha, passo, base = 640, 880, 38, 71, 15, 3.9, 800
    else:
        largura, altura, x0, vao, por_linha, passo, base = 1200, 800, 56, 78.6, 17, 3.9, 726
    corpo = ""
    for i, (ano, filmes, series) in enumerate(anos):
        x = x0 + i * vao
        corpo += (
            f'<g class="c" style="transform-origin:0 {base + 2}px;animation-delay:{i * 0.09:.2f}s">'
            + pontilhado(carreiras(x, base, filmes, por_linha, passo), passo, PRETO)
            + (pontilhado(carreiras(x, base, series, por_linha, passo, filmes), passo, MOSTARDA) if series else "")
            + "</g>"
        )
        if pequeno and i % 2 == 1 or not pequeno and ano % 2:
            corpo += TEXTO.escrever(str(ano), x + por_linha * passo / 2, base + 42, 26 if pequeno else 24, PRETO, "meio")
    if pequeno:
        corpo += linhas(TITULO, ["Pipeline ETL", "Netflix"], 34, 88, 66, PRETO, 1.02)
        corpo += linhas(TEXTO, ["Um ponto por título, no ano em que", "entrou no catálogo"], 37, 212, 30, PRETO)
        lx, ly, tam = 38, 318, 29
    else:
        corpo += TITULO.escrever("Pipeline ETL Netflix", 52, 112, 76, PRETO)
        corpo += linhas(TEXTO, ["Um ponto por título, no ano", "em que entrou no catálogo"], 56, 168, 30, PRETO)
        lx, ly, tam = 56, 292, 28
    corpo += TITULO.escrever("6.131 filmes", lx - 1, ly, tam, PRETO) + TITULO.escrever("2.676 séries", lx - 1, ly + tam * 1.35, tam, MOSTARDA)
    estilo = ".c{animation:c 1.6s cubic-bezier(.2,.8,.2,1) backwards}@keyframes c{from{transform:scaleY(0)}}"
    return svg(largura, altura, AMARELO,
               "Títulos da Netflix por ano de entrada no catálogo, de 2008 a 2021. O pico é 2019, com 2.016 títulos.",
               corpo, estilo)


def leque(esquerda, direita, novas, titulo, subtitulo, centro, descricao, pequeno):
    """Tabelas ou colunas entram à esquerda, passam por uma etapa e saem à direita."""
    largura = 640 if pequeno else 1200
    topo = 250 if pequeno else 206
    maior = max(len(esquerda), len(direita))
    linha = max(19.5 if maior > 20 else 27, (430 if maior > 20 else 380) / maior) if not pequeno else (24 if maior > 20 else 34)
    alto = linha * (maior - 1)
    tam = 17.5 if maior > 20 and not pequeno else (20 if pequeno else 21)
    tam_dir = tam if len(direita) > 8 else tam * (1.05 if pequeno else 1.25)
    margem = 22 if pequeno else 54
    xa = margem + 14 + max(TEXTO.largura(n, tam) for n in esquerda)
    xb = largura - margem - 14 - max(TEXTO.largura(n, tam_dir) for n in direita)
    xm, ym = (xa + xb) / 2, topo + alto / 2
    pos = lambda n, i: topo + alto / 2 + (i - (n - 1) / 2) * min(alto / max(n - 1, 1), linha * (1.6 if n > 8 else 2.3))
    estilo = [".d{animation:f 7s linear infinite}@keyframes f{0%{offset-distance:0%;opacity:0}8%,92%{opacity:1}100%{offset-distance:100%;opacity:0}}"]
    corpo, bolas, trilhas = "", "", ""
    meio = 26 if pequeno else 60
    for i in range(maior):
        a = i % len(esquerda)
        ya, yb = pos(len(esquerda), a), pos(len(direita), i % len(direita))
        d = f"M{xa:.0f} {ya:.0f}C{xa + (xm - xa) * .6:.0f} {ya:.0f} {xm - meio * 1.6:.0f} {ym:.0f} {xm:.0f} {ym:.0f}S{xb - (xb - xm) * .6:.0f} {yb:.0f} {xb:.0f} {yb:.0f}"
        trilhas += f'<path d="{d}"/>'
        estilo.append(f'.t{i}{{offset-path:path("{d}")}}')
        for k in range(4):
            fase = (i * 0.618 + k / 4) % 1
            bolas += f'<circle class="d t{i}" r="4" style="offset-distance:{fase * 100:.0f}%;animation-delay:-{fase * 7:.2f}s"/>'
    corpo += f'<g fill="none" stroke="#33313B" stroke-width="2">{trilhas}</g><g fill="{AMARELO}">{bolas}</g>'
    if pequeno:
        corpo += f'<rect x="{xm - meio}" y="{ym - 44}" width="{meio * 2}" height="88" rx="8" fill="{PRETO}" stroke="{AMARELO}" stroke-width="4"/>'
    else:
        corpo += f'<rect x="{xm - 100}" y="{ym - 38}" width="200" height="76" rx="8" fill="{PRETO}" stroke="{AMARELO}" stroke-width="4"/>'
        corpo += TITULO.escrever(centro, xm, ym + 8, 24, CLARO, "meio")
    for i, nome in enumerate(esquerda):
        corpo += TEXTO.escrever(nome, xa - 14 - TEXTO.largura(nome, tam), pos(len(esquerda), i) + tam * 0.33, tam, CLARO)
    for i, nome in enumerate(direita):
        corpo += TEXTO.escrever(nome, xb + 14, pos(len(direita), i) + tam * 0.33, tam_dir, AMARELO if nome in novas else CLARO)
    if pequeno:
        corpo += linhas(TITULO, titulo[1], 34, 76, 48, CLARO, 1.08) + TEXTO.escrever(subtitulo[1], 37, 178, 29, CLARO)
    else:
        corpo += TITULO.escrever(titulo[0], 50, 92, 56, CLARO) + TEXTO.escrever(subtitulo[0], 54, 140, 28, CLARO)
    return svg(largura, int(topo + alto + 50), PRETO, descricao, corpo, "".join(estilo))


def netflix_colunas(pequeno):
    d = DADOS["netflix"]
    return leque(d["colunas"], d["colunas"] + d["novas"], set(d["novas"]),
                 ("12 colunas entram, 32 saem", ["12 colunas entram,", "32 saem"]),
                 ("Em amarelo, as 20 criadas na transformação", "Em amarelo, as 20 novas"), "transform.py",
                 "As 12 colunas do CSV passam pela transformação e chegam ao banco com mais 20 colunas criadas.", pequeno)


# ---------- T4F ----------


def t4f_abertura(pequeno):
    d = DADOS["t4f"]
    coord = d["cidades"]
    if pequeno:
        largura, altura, k, x0, y0 = 640, 650, 92, 42, 362
    else:
        largura, altura, k, x0, y0 = 1200, 700, 174, 66, 262
    def xy(c):
        lat, lon = coord[c]
        return x0 + (lon + 8.95) * 0.743 * k, y0 + (43.3 - lat) * k
    fmt = lambda c: "{:.1f} {:.1f}".format(*xy(c))
    estilo, corpo = ["@keyframes f{0%{offset-distance:0%;opacity:0}3%,96%{opacity:1}100%{offset-distance:100%;opacity:0}}"], ""
    usadas, bolas = {}, ""
    for i, r in enumerate(d["roteiros"]):
        trilha = "M" + "L".join(fmt(c) for c in r["cidades"])
        corpo += f'<path d="{trilha}" fill="none" stroke="{PRETO}" stroke-width="{3 if not pequeno else 2.4}" stroke-linejoin="round"/>'
        duracao = 8 + r["km"] / 45
        estilo.append(f'.r{i}{{offset-path:path("{trilha}");offset-rotate:0deg;animation:f {duracao:.1f}s linear infinite}}')
        for v in range(r["viajantes"]):
            fase = (v + 0.5) / r["viajantes"]
            bolas += (f'<circle class="r{i}" r="{8.5 if not pequeno else 7}" stroke="{PRETO}" stroke-width="3" fill="{CLARO}" '
                      f'style="offset-distance:{fase * 100:.0f}%;animation-delay:-{(fase + i * 0.13) % 1 * duracao:.2f}s"/>')
        usadas.update(dict.fromkeys(r["cidades"]))
    corpo += f'<g fill="{PRETO}">' + "".join(
        '<circle cx="{:.1f}" cy="{:.1f}" r="{}"/>'.format(*xy(c), 6 if not pequeno else 4.2) for c in usadas) + "</g>" + bolas
    rotulos = [("036", "Santiago", 0, -26, "meio"), ("042", "Porto", 22, 9, "inicio"), ("022", "León", 0, 48, "meio"),
               ("014", "Burgos", 0, 48, "meio"), ("002", "Saint-Jean", 0, -24, "meio")]
    if not pequeno:
        rotulos += [("005", "Pamplona", 0, 48, "meio"), ("031", "Sarria", 0, -24, "meio")]
    for c, nome, dx, dy, ancora in rotulos:
        x, y = xy(c)
        if pequeno and c == "002": x -= 18
        if pequeno and c == "036": x += 22
        fonte = TITULO if c == "036" else TEXTO
        corpo += fonte.escrever(nome, x + dx, y + dy * (0.8 if pequeno else 1), 26 if pequeno else 24, PRETO, ancora)
    resumo = ["35 viajantes nos Caminhos", "de Santiago"]
    if pequeno:
        corpo += linhas(TITULO, ["T4F", "Performance"], 34, 92, 70, PRETO, 1.04) + linhas(
            TEXTO, ["BI para uma agência de turismo:", *resumo], 37, 224, 30, PRETO)
    else:
        corpo += TITULO.escrever("T4F Performance", 52, 112, 82, PRETO) + TEXTO.escrever(
            "BI para uma agência de turismo: " + " ".join(resumo), 57, 166, 29, PRETO)
    return svg(largura, altura, AMARELO,
               "Mapa dos Caminhos Francês e Português até Santiago de Compostela, com 35 pontos, um por viajante da base simulada.",
               corpo, "".join(estilo) )


def t4f_dados(pequeno):
    d = DADOS["t4f"]
    return leque(d["tabelas"], d["telas"], set(d["telas"]),
                 ("17 tabelas, 6 telas", ["17 tabelas,", "6 telas"]),
                 ("As chaves são conferidas antes de os dados chegarem aos painéis", "Chaves conferidas no caminho"), "PK e FK",
                 "17 tabelas passam pela conferência de chaves e alimentam as 6 telas do painel.", pequeno)


PROJETOS = {
    "fraudes": {"abertura": fraudes_abertura, "decisao": fraudes_decisao, "arquitetura": fraudes_arquitetura},
    "netflix": {"abertura": netflix_abertura, "colunas": netflix_colunas},
    "t4f": {"abertura": t4f_abertura, "dados": t4f_dados},
}

if __name__ == "__main__":
    projeto, destino = sys.argv[1], Path(sys.argv[2])
    destino.mkdir(parents=True, exist_ok=True)
    for nome, desenhar in PROJETOS[projeto].items():
        for sufixo, pequeno in (("", False), ("-celular", True)):
            (destino / f"{nome}{sufixo}.svg").write_text(desenhar(pequeno), encoding="utf-8")
    print(projeto, "pronto em", destino)
