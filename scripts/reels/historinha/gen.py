#!/usr/bin/env python3
"""Historinha ilustrada "O dia da prova": personagens, cenários e prévias em vetor (SVG -> PNG).
Roda com: pip install cairosvg. Saída padrão: conteudo/autoescolas/reels/historinha-o-dia-da-prova/.
Personagens: Beto (instrutor, voz Brian) e Júlia (aluna, voz Matilda)."""
import base64, os, math, textwrap
import cairosvg

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.environ.get("HIST_RAIZ", os.path.join(AQUI, "..", "..", ".."))
OUT = os.environ.get("HIST_SAIDA", os.path.join(RAIZ, "conteudo", "autoescolas", "reels", "historinha-o-dia-da-prova"))
CIDADES = {"eldorado": "Eldorado", "itaquirai": "Itaquiraí", "caarapo": "Caarapó"}
CIDADE = "eldorado"  # unidade da logo nos cenários (quadro, vidro e porta do carro); video.py troca
RED = "#C00204"


def logo(cidade, x, y, w, variante="escuro"):
    """Logo oficial da unidade (assets/artes-base/na_<cidade>_<variante>.png), centralizado em x."""
    arq = os.path.join(RAIZ, "assets", "artes-base", f"na_{cidade}_{variante}.png")
    b64 = base64.b64encode(open(arq, "rb").read()).decode()
    h = w * 1360 / 2224
    return (f'<image x="{x - w / 2:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" '
            f'href="data:image/png;base64,{b64}"/>')

INK = "#2b2d42"
SW = 8  # espessura do contorno
FONT = "DejaVu Sans"

# ---------------------------------------------------------------- elenco
CAST = {
    "beto": dict(nome="Beto", papel="Instrutor", skin="#b9773f", hair="#2a1d17",
                 shirt="#118ab2", shirt_dark="#0b6a8a", pants="#4a4e69", shoes="#2b2d42",
                 torso_w=270, mustache=True, badge=True, ponytail=False),
    "julia": dict(nome="Júlia", papel="Aluna", skin="#f1c27d", hair="#5a3825",
                  shirt="#ef6461", shirt_dark="#c94744", pants="#3d5a80", shoes="#ffffff",
                  torso_w=230, mustache=False, badge=False, ponytail=True),
}

# Braços: (cotovelo, mão) relativos ao ombro, x positivo = para fora do corpo
POSES = {
    "parado":      dict(l=((8, 150), (14, 295)),  r=((8, 150), (14, 295))),
    "nervoso":     dict(l=((30, 140), (-75, 215)), r=((30, 140), (-75, 225))),
    "joinha":      dict(l=((8, 150), (14, 295)),  r=((95, 70), (110, -70)), thumb="r"),
    "explicando":  dict(l=((8, 150), (14, 295)),  r=((110, 95), (215, 35)), open_hand="r"),
    "comemorando": dict(l=((95, -110), (140, -260)), r=((95, -110), (140, -260)), open_hand="lr"),
    "segurando":   dict(l=((40, 130), (-20, 120)), r=((40, 130), (-20, 120)), paper=True),
    "dirigindo":   dict(l=((70, 130), (121, 242)), r=((70, 130), (121, 242))),
    "passageiro":  dict(l=((8, 150), (30, 250)),  r=((60, 120), (120, 30)), thumb="r"),
}


def limb(points, color, width):
    d = "M " + " L ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{width + 2 * SW}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')


def hand(x, y, c, kind=None, side=1):
    s = f'<circle cx="{x}" cy="{y}" r="30" fill="{c["skin"]}" stroke="{INK}" stroke-width="{SW}"/>'
    if kind == "thumb":
        s += (f'<rect x="{x - 11}" y="{y - 72}" width="22" height="48" rx="11" fill="{c["skin"]}" '
              f'stroke="{INK}" stroke-width="{SW}"/>'
              f'<circle cx="{x}" cy="{y}" r="27" fill="{c["skin"]}"/>')
    if kind == "open":
        for i, a in enumerate((-50, -20, 10, 40)):
            ang = math.radians(a - 90)
            fx, fy = x + 42 * math.cos(ang) * side, y + 42 * math.sin(ang)
            s += limb([(x, y), (fx, fy)], c["skin"], 14)
        s += f'<circle cx="{x}" cy="{y}" r="27" fill="{c["skin"]}"/>'
    return s


def face(c, expr):
    """Rosto relativo ao centro da cabeça (raio 110)."""
    s = ""
    skin = c["skin"]
    blush = '<ellipse cx="{x}" cy="28" rx="20" ry="11" fill="#ff8fa3" opacity="0.6"/>'
    if expr in ("neutro", "confiante"):
        s += f'<circle cx="-40" cy="-8" r="12" fill="{INK}"/><circle cx="40" cy="-8" r="12" fill="{INK}"/>'
        s += f'<path d="M -30,45 Q 0,70 30,45" fill="none" stroke="{INK}" stroke-width="{SW}" stroke-linecap="round"/>'
        if expr == "confiante":
            s += f'<path d="M -62,-45 L -20,-50" stroke="{INK}" stroke-width="{SW}" stroke-linecap="round"/>'
            s += f'<path d="M 20,-55 Q 42,-70 62,-55" fill="none" stroke="{INK}" stroke-width="{SW}" stroke-linecap="round"/>'
    elif expr == "nervoso":
        for x in (-40, 40):
            s += f'<circle cx="{x}" cy="-5" r="22" fill="#fff" stroke="{INK}" stroke-width="5"/>'
            s += f'<circle cx="{x + 3}" cy="-2" r="9" fill="{INK}"/>'
        s += f'<path d="M -62,-42 L -22,-58" stroke="{INK}" stroke-width="{SW}" stroke-linecap="round"/>'
        s += f'<path d="M 62,-42 L 22,-58" stroke="{INK}" stroke-width="{SW}" stroke-linecap="round"/>'
        s += (f'<path d="M -32,55 Q -21,42 -10,55 Q 1,68 12,55 Q 23,42 34,55" fill="none" '
              f'stroke="{INK}" stroke-width="6" stroke-linecap="round"/>')
        s += ('<path d="M 98,-55 Q 118,-20 108,-8 Q 92,4 86,-14 Q 84,-30 98,-55 Z" fill="#8ecae6" '
              f'stroke="{INK}" stroke-width="4"/>')
    elif expr in ("rindo", "feliz"):
        for x in (-40, 40):
            s += f'<path d="M {x - 18},-2 Q {x},-26 {x + 18},-2" fill="none" stroke="{INK}" stroke-width="{SW}" stroke-linecap="round"/>'
        s += (f'<path d="M -42,30 Q 0,30 42,30 Q 38,88 0,88 Q -38,88 -42,30 Z" fill="#7a1f2b" '
              f'stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>')
        s += '<path d="M -20,72 Q 0,60 20,72 Q 14,86 0,86 Q -14,86 -20,72 Z" fill="#ff6b81"/>'
        s += '<rect x="-30" y="31" width="60" height="12" rx="4" fill="#fff"/>'
        s += blush.format(x=-70) + blush.format(x=70)
    elif expr == "concentrado":
        s += f'<circle cx="-40" cy="-5" r="11" fill="{INK}"/><circle cx="40" cy="-5" r="11" fill="{INK}"/>'
        s += f'<path d="M -64,-38 L -20,-28" stroke="{INK}" stroke-width="{SW}" stroke-linecap="round"/>'
        s += f'<path d="M 64,-38 L 20,-28" stroke="{INK}" stroke-width="{SW}" stroke-linecap="round"/>'
        s += f'<path d="M -22,52 L 22,52" stroke="{INK}" stroke-width="{SW}" stroke-linecap="round"/>'
        s += ('<path d="M -98,-55 Q -118,-20 -108,-8 Q -92,4 -86,-14 Q -84,-30 -98,-55 Z" fill="#8ecae6" '
              f'stroke="{INK}" stroke-width="4"/>')
    # nariz
    s += f'<path d="M -6,18 Q 4,26 10,16" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    if c["mustache"]:
        s += (f'<path d="M -46,32 Q -24,14 0,26 Q 24,14 46,32 Q 24,34 0,30 Q -24,34 -46,32 Z" '
              f'fill="{c["hair"]}" stroke="{INK}" stroke-width="4"/>')
    return s


def head(c, expr, hx, hy, tilt=0):
    s = f'<g transform="translate({hx},{hy}) rotate({tilt})">'
    if c["ponytail"]:
        s += (f'<path d="M 70,-80 Q 190,-60 170,70 Q 150,30 120,40 Q 140,-20 70,-40 Z" fill="{c["hair"]}" '
              f'stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>')
        s += f'<circle cx="92" cy="-62" r="16" fill="#ffd166" stroke="{INK}" stroke-width="5"/>'
    # orelhas
    for x in (-108, 108):
        s += f'<circle cx="{x}" cy="5" r="22" fill="{c["skin"]}" stroke="{INK}" stroke-width="{SW}"/>'
    s += f'<circle cx="0" cy="0" r="110" fill="{c["skin"]}" stroke="{INK}" stroke-width="{SW}"/>'
    if c["ponytail"]:
        s += (f'<path d="M -114,0 C -126,-150 126,-150 114,0 C 100,-60 40,-80 -10,-62 '
              f'C -50,-50 -95,-35 -114,0 Z" fill="{c["hair"]}" stroke="{INK}" stroke-width="{SW}" '
              f'stroke-linejoin="round"/>')
    else:
        s += (f'<path d="M -112,-20 C -118,-140 118,-140 112,-20 C 95,-70 40,-62 0,-72 '
              f'C -40,-62 -95,-70 -112,-20 Z" fill="{c["hair"]}" stroke="{INK}" stroke-width="{SW}" '
              f'stroke-linejoin="round"/>')
    s += face(c, expr)
    s += "</g>"
    return s


def character(key, pose="parado", expr="neutro", x=0, y=0, scale=1.0, flip=False,
              shake=False, legs=True, tilt=0):
    """Desenha o personagem com os pés em (x, y). Altura ~1000 unidades na escala 1."""
    c = CAST[key]
    p = POSES[pose]
    tw = c["torso_w"]
    sx = -scale if flip else scale
    s = f'<g transform="translate({x},{y}) scale({sx},{scale})">'
    if shake:
        for side in (-1, 1):
            bx = side * (tw / 2 + 70)
            for dy in (-640, -560, -480):
                s += (f'<path d="M {bx},{dy} q {side * 18},12 0,24 q {side * -18},12 0,24" fill="none" '
                      f'stroke="{INK}" stroke-width="6" stroke-linecap="round" opacity="0.7"/>')
    if legs:
        for side in (-1, 1):
            lx = side * 55
            s += limb([(lx, -400), (lx + side * 6, -40)], c["pants"], 86)
            s += (f'<rect x="{lx - 55 + side * 22}" y="-62" width="110" height="62" rx="28" '
                  f'fill="{c["shoes"]}" stroke="{INK}" stroke-width="{SW}"/>')
    # pescoço + tronco
    s += f'<rect x="-30" y="-735" width="60" height="60" fill="{c["skin"]}" stroke="{INK}" stroke-width="{SW}"/>'
    s += (f'<path d="M {-tw / 2},-640 Q {-tw / 2},-700 {-tw / 2 + 50},-700 L {tw / 2 - 50},-700 '
          f'Q {tw / 2},-700 {tw / 2},-640 L {tw / 2 - 10},-370 L {-tw / 2 + 10},-370 Z" '
          f'fill="{c["shirt"]}" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>')
    if c["badge"]:  # gola polo + crachá
        s += (f'<path d="M -45,-700 L 0,-655 L 45,-700 L 30,-712 L 0,-690 L -30,-712 Z" '
              f'fill="{c["shirt_dark"]}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>')
        s += (f'<rect x="{tw / 2 - 115}" y="-610" width="80" height="54" rx="8" fill="#fff" '
              f'stroke="{INK}" stroke-width="5"/><rect x="{tw / 2 - 105}" y="-598" width="60" '
              f'height="10" rx="4" fill="{c["shirt"]}"/><rect x="{tw / 2 - 105}" y="-580" '
              f'width="40" height="8" rx="4" fill="#adb5bd"/>')
    else:
        s += (f'<path d="M -40,-700 Q 0,-650 40,-700" fill="{c["skin"]}" stroke="{INK}" '
              f'stroke-width="6"/>')
    # braços
    papers = ""
    for side_key, side in (("l", -1), ("r", 1)):
        (ex, ey), (hx, hy) = p[side_key]
        shx, shy = side * (tw / 2 - 25), -665
        e = (shx + side * ex, shy + ey)
        h = (shx + side * hx, shy + hy)
        mid = ((shx + e[0]) / 2, (shy + e[1]) / 2)
        s += limb([(shx, shy), e, h], c["skin"], 52)
        s += limb([(shx, shy), mid], c["shirt"], 66)
        kind = None
        if p.get("thumb") == side_key:
            kind = "thumb"
        if side_key in p.get("open_hand", ""):
            kind = "open"
        s += hand(h[0], h[1], c, kind, side)
    if p.get("paper"):
        s += (f'<g transform="rotate(-6 0 -560)"><rect x="-120" y="-690" width="240" height="170" rx="10" '
              f'fill="#fff" stroke="{INK}" stroke-width="{SW}"/>'
              f'<text x="0" y="-620" font-family="{FONT}" font-weight="bold" font-size="40" '
              f'fill="#2a9d8f" text-anchor="middle" transform="{"scale(-1,1)" if flip else ""}">APROVADA</text>'
              f'<rect x="-80" y="-590" width="160" height="10" rx="5" fill="#ced4da"/>'
              f'<rect x="-80" y="-565" width="110" height="10" rx="5" fill="#ced4da"/></g>')
        for side in (-1, 1):
            s += f'<circle cx="{side * 120}" cy="-560" r="30" fill="{c["skin"]}" stroke="{INK}" stroke-width="{SW}"/>'
    s += head(c, expr, 0, -840, tilt)
    s += "</g>"
    return s


# ---------------------------------------------------------------- cenários
W, H = 1080, 1920


def bg_sala():
    s = f'<rect width="{W}" height="{H}" fill="#f6e8d0"/>'
    s += f'<rect y="1380" width="{W}" height="{H - 1380}" fill="#c9a27e"/>'
    s += f'<rect y="1370" width="{W}" height="22" fill="#a47551"/>'
    # janela
    s += f'<rect x="70" y="260" width="330" height="380" rx="14" fill="#a8dadc" stroke="{INK}" stroke-width="{SW}"/>'
    s += '<circle cx="320" cy="350" r="45" fill="#ffd166"/>'
    s += f'<path d="M 235,260 V 640 M 70,450 H 400" stroke="{INK}" stroke-width="{SW}"/>'
    # quadro com placas
    s += f'<rect x="520" y="230" width="490" height="420" rx="16" fill="#fff" stroke="{INK}" stroke-width="{SW}"/>'
    s += logo(CIDADE, 765, 250, 360, "orig")  # logo da unidade no alto do quadro (a cabeça da Júlia não tampa)
    s += '<g transform="translate(0,215)">'
    s += (f'<polygon points="600,300 640,284 680,300 696,340 680,380 640,396 600,380 584,340" '
          f'fill="#e63946" stroke="{INK}" stroke-width="5"/><text x="640" y="352" font-family="{FONT}" '
          f'font-weight="bold" font-size="28" fill="#fff" text-anchor="middle">PARE</text>')
    s += (f'<circle cx="790" cy="340" r="56" fill="#fff" stroke="#e63946" stroke-width="16"/>'
          f'<text x="790" y="358" font-family="{FONT}" font-weight="bold" font-size="46" fill="{INK}" '
          f'text-anchor="middle">60</text>')
    s += (f'<polygon points="930,284 990,390 870,390" fill="#ffd166" stroke="{INK}" stroke-width="6" '
          f'stroke-linejoin="round"/><text x="930" y="378" font-family="{FONT}" font-weight="bold" '
          f'font-size="56" fill="{INK}" text-anchor="middle">!</text>')
    s += '</g>'
    # balcão e planta
    s += f'<rect x="760" y="1080" width="320" height="300" fill="#e9c46a" stroke="{INK}" stroke-width="{SW}"/>'
    s += f'<rect x="740" y="1050" width="360" height="40" rx="8" fill="#f4a261" stroke="{INK}" stroke-width="{SW}"/>'
    s += f'<rect x="60" y="1220" width="110" height="160" rx="10" fill="#bc6c25" stroke="{INK}" stroke-width="{SW}"/>'
    for dx, dy in ((-30, -50), (30, -60), (0, -100)):
        s += f'<ellipse cx="{115 + dx}" cy="{1220 + dy}" rx="40" ry="70" fill="#52b788" stroke="{INK}" stroke-width="6"/>'
    return s


def bg_carro():
    s = f'<rect width="{W}" height="{H}" fill="#3a3f58"/>'
    # janela traseira com a rua
    s += f'<path d="M 170,250 Q 540,190 910,250 L 960,700 Q 540,660 120,700 Z" fill="#a8dadc" stroke="{INK}" stroke-width="{SW}"/>'
    s += '<path d="M 150,560 Q 540,520 930,560 L 950,690 Q 540,650 130,690 Z" fill="#6c757d"/>'
    s += '<path d="M 540,540 L 520,680 L 560,680 Z" fill="#ffd166"/>'
    s += '<circle cx="300" cy="430" r="60" fill="#52b788"/><circle cx="800" cy="410" r="75" fill="#52b788"/>'
    # janelas laterais
    s += f'<path d="M 0,420 L 90,380 L 90,820 L 0,860 Z" fill="#8ecae6" stroke="{INK}" stroke-width="{SW}"/>'
    s += f'<path d="M {W},420 L {W - 90},380 L {W - 90},820 L {W},860 Z" fill="#8ecae6" stroke="{INK}" stroke-width="{SW}"/>'
    # bancos
    for cx in (290, 790):
        s += f'<rect x="{cx - 150}" y="760" width="300" height="700" rx="70" fill="#5c677d" stroke="{INK}" stroke-width="{SW}"/>'
        s += f'<rect x="{cx - 85}" y="610" width="170" height="130" rx="40" fill="#5c677d" stroke="{INK}" stroke-width="{SW}"/>'
        s += f'<rect x="{cx - 14}" y="730" width="28" height="40" fill="#adb5bd" stroke="{INK}" stroke-width="5"/>'
    # adesivo da autoescola no vidro
    s += f'<rect x="200" y="285" width="230" height="150" rx="18" fill="#fff" stroke="{INK}" stroke-width="5"/>'
    s += logo(CIDADE, 315, 290, 230, "orig")
    return s


def fg_carro():
    """Painel e volante na frente (volante do lado da Júlia, à direita da imagem)."""
    s = f'<path d="M -20,1460 Q 540,1380 1100,1460 L 1100,{H} L -20,{H} Z" fill="#2b2d42"/>'
    s += f'<path d="M -20,1460 Q 540,1380 1100,1460" fill="none" stroke="#495057" stroke-width="18"/>'
    s += f'<rect x="440" y="1500" width="200" height="120" rx="20" fill="#495057"/>'
    s += f'<circle cx="790" cy="1400" r="190" fill="none" stroke="{INK}" stroke-width="58"/>'
    s += f'<circle cx="790" cy="1400" r="190" fill="none" stroke="#212529" stroke-width="40"/>'
    s += f'<path d="M 600,1410 L 980,1410 M 790,1400 L 790,1590" stroke="#212529" stroke-width="34"/>'
    s += f'<circle cx="790" cy="1405" r="55" fill="#343a40" stroke="{INK}" stroke-width="6"/>'
    # retrovisor
    s += f'<rect x="440" y="120" width="200" height="70" rx="20" fill="#adb5bd" stroke="{INK}" stroke-width="{SW}"/>'
    s += f'<rect x="530" y="60" width="20" height="62" fill="{INK}"/>'
    return s


def hands_on_wheel():
    c = CAST["julia"]
    return hand(600, 1380, c) + hand(980, 1380, c)


def bg_prova():
    s = f'<rect width="{W}" height="{H}" fill="#bde0fe"/>'
    s += '<circle cx="880" cy="230" r="90" fill="#ffd166"/>'
    for cx, cy in ((200, 260), (290, 240), (380, 270)):
        s += f'<circle cx="{cx}" cy="{cy}" r="60" fill="#fff"/>'
    s += f'<rect x="80" y="520" width="420" height="700" fill="#e9ecef" stroke="{INK}" stroke-width="{SW}"/>'
    for r in range(3):
        for col in range(3):
            s += f'<rect x="{120 + col * 125}" y="{580 + r * 150}" width="90" height="100" rx="6" fill="#a8dadc" stroke="{INK}" stroke-width="5"/>'
    s += f'<rect x="230" y="1040" width="120" height="180" fill="#8d99ae" stroke="{INK}" stroke-width="6"/>'
    s += f'<rect y="1180" width="{W}" height="{H - 1180}" fill="#6c757d"/>'
    s += f'<rect y="1170" width="{W}" height="30" fill="#adb5bd"/>'
    for x in range(-40, W, 220):
        s += f'<rect x="{x}" y="1560" width="120" height="22" rx="6" fill="#fff"/>'
    # placa
    s += f'<rect x="745" y="560" width="22" height="640" fill="#adb5bd" stroke="{INK}" stroke-width="6"/>'
    s += f'<rect x="580" y="500" width="350" height="170" rx="14" fill="#2a9d8f" stroke="{INK}" stroke-width="{SW}"/>'
    s += (f'<text x="755" y="570" font-family="{FONT}" font-weight="bold" font-size="46" fill="#fff" '
          f'text-anchor="middle">EXAME</text><text x="755" y="630" font-family="{FONT}" font-weight="bold" '
          f'font-size="46" fill="#fff" text-anchor="middle">PRÁTICO</text>')
    # cones
    for cx in (110, 990):
        s += (f'<polygon points="{cx},1300 {cx - 50},1440 {cx + 50},1440" fill="#f77f00" stroke="{INK}" '
              f'stroke-width="6" stroke-linejoin="round"/><rect x="{cx - 62}" y="1430" width="124" '
              f'height="22" rx="6" fill="#f77f00" stroke="{INK}" stroke-width="6"/>'
              f'<rect x="{cx - 32}" y="1360" width="64" height="18" fill="#fff"/>')
    return s


def car_side(x, y, s_=1.0):
    """Carro da autoescola de lado, com a placa AUTO ESCOLA no teto."""
    s = f'<g transform="translate({x},{y}) scale({s_})">'
    s += f'<path d="M 0,0 L 0,-110 Q 10,-140 60,-150 L 130,-160 L 190,-240 Q 210,-260 250,-260 L 430,-260 Q 470,-260 490,-230 L 550,-160 L 620,-150 Q 660,-140 660,-100 L 660,0 Z" fill="#f8f9fa" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
    s += f'<path d="M 205,-165 L 245,-230 L 330,-230 L 330,-165 Z M 350,-165 L 350,-230 L 440,-230 L 500,-165 Z" fill="#a8dadc" stroke="{INK}" stroke-width="6"/>'
    s += f'<rect x="200" y="-320" width="260" height="60" rx="8" fill="#ffd166" stroke="{INK}" stroke-width="6"/>'
    s += (f'<text x="330" y="-279" font-family="{FONT}" font-weight="bold" font-size="30" fill="{INK}" '
          f'text-anchor="middle">AUTO ESCOLA</text>')
    s += logo(CIDADE, 330, -158, 250, "orig")  # logo na porta
    for wx in (140, 520):
        s += f'<circle cx="{wx}" cy="0" r="62" fill="#343a40" stroke="{INK}" stroke-width="{SW}"/>'
        s += f'<circle cx="{wx}" cy="0" r="26" fill="#adb5bd"/>'
    s += "</g>"
    return s


def sparkles(points):
    s = ""
    for x, y, r in points:
        s += (f'<path d="M {x},{y - r} Q {x + r * .2},{y - r * .2} {x + r},{y} Q {x + r * .2},{y + r * .2} '
              f'{x},{y + r} Q {x - r * .2},{y + r * .2} {x - r},{y} Q {x - r * .2},{y - r * .2} {x},{y - r} Z" '
              f'fill="#ffd166" stroke="{INK}" stroke-width="4"/>')
    return s


def confetti():
    import random
    random.seed(7)
    cols = ["#ef6461", "#ffd166", "#06d6a0", "#118ab2", "#9b5de5"]
    s = ""
    for _ in range(45):
        x, y = random.randint(20, W - 20), random.randint(80, 900)
        s += (f'<rect x="{x}" y="{y}" width="22" height="40" rx="4" fill="{random.choice(cols)}" '
              f'transform="rotate({random.randint(0, 180)} {x} {y})"/>')
    return s


# ---------------------------------------------------------------- legenda
def caption(speaker, text, y=1580):
    lines = textwrap.wrap(text, 26)
    lh = 64
    box_h = 70 + lh * len(lines)
    c = CAST.get(speaker)
    color = c["shirt"] if c else "#2b2d42"
    name = c["nome"] if c else ""
    s = (f'<rect x="60" y="{y}" width="{W - 120}" height="{box_h}" rx="28" fill="#fff" '
         f'stroke="{INK}" stroke-width="{SW}"/>')
    if name:
        s += (f'<rect x="90" y="{y - 38}" width="{30 + 26 * len(name)}" height="64" rx="18" fill="{color}" '
              f'stroke="{INK}" stroke-width="6"/><text x="{105}" y="{y + 6}" font-family="{FONT}" '
              f'font-weight="bold" font-size="40" fill="#fff">{name}</text>')
    for i, ln in enumerate(lines):
        s += (f'<text x="{W / 2}" y="{y + 90 + i * lh}" font-family="{FONT}" font-weight="bold" '
              f'font-size="50" fill="{INK}" text-anchor="middle">{ln}</text>')
    return s


def tag(text):
    return (f'<rect x="40" y="40" width="{36 + 21 * len(text)}" height="62" rx="31" fill="#000" opacity="0.55"/>'
            f'<text x="58" y="82" font-family="{FONT}" font-size="34" fill="#fff">{text}</text>')


def svg(body, w=W, h=H):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'


def save(name, content, folder=""):
    base = os.path.join(OUT, folder) if folder else OUT
    path_svg = os.path.join(OUT, "svg", name + ".svg")
    with open(path_svg, "w") as f:
        f.write(content)
    png = os.path.join(base, name + ".png")
    cairosvg.svg2png(bytestring=content.encode(), write_to=png)
    return png


# ---------------------------------------------------------------- cenas
CENAS = [
    dict(n=1, t="0–5s", bg=bg_sala(), body=lambda: character("julia", "nervoso", "nervoso", 540, 1480, 1.0, shake=True),
         fala=("julia", "Hoje é a prova... e se eu esquecer a seta numa conversão?")),
    dict(n=2, t="5–11s", bg=bg_sala(),
         body=lambda: character("julia", "nervoso", "nervoso", 760, 1480, 0.86)
         + character("beto", "explicando", "rindo", 330, 1500, 0.95),
         fala=("beto", "Calma, Júlia! A prova é dirigir na rua, e isso você faz comigo toda semana.")),
    dict(n=3, t="11–18s", bg=bg_carro(),
         body=lambda: character("beto", "passageiro", "confiante", 290, 1760, 0.9, legs=False)
         + character("julia", "dirigindo", "concentrado", 790, 1760, 0.9, legs=False)
         + fg_carro() + hands_on_wheel(),
         fala=("julia", "Retrovisor, seta, conversão à direita... devagar...")),
    dict(n=4, t="18–23s", bg=bg_carro(),
         body=lambda: character("beto", "passageiro", "rindo", 290, 1760, 0.9, legs=False)
         + character("julia", "dirigindo", "confiante", 790, 1760, 0.9, legs=False)
         + fg_carro() + hands_on_wheel(),
         fala=("beto", "Isso! Viu a faixa de pedestre e parou certinho. Você manda nesse carro.")),
    dict(n=5, t="23–29s", bg=bg_prova(),
         body=lambda: car_side(380, 1480, 0.95) + character("julia", "parado", "nervoso", 260, 1720, 0.82),
         fala=("julia", "Respira, Júlia... é só dirigir como no treino.")),
    dict(n=6, t="29–36s", bg=bg_prova(),
         body=lambda: confetti() + character("julia", "segurando", "feliz", 700, 1720, 0.85)
         + character("beto", "comemorando", "rindo", 300, 1730, 0.86)
         + sparkles([(880, 760, 40), (560, 640, 30), (150, 640, 34)]),
         fala=("julia", "PASSEI!!! Eu passei, Beto!")),
]


def cena_final(cidade="eldorado", k_logo=1.0, k_txt=1.0, k_btn=1.0, pulse=1.0, bob=(0, 0)):
    s = f'<rect width="{W}" height="{H}" fill="#121212"/>'
    s += (f'<g opacity="{k_logo:.2f}" transform="translate(540,640) scale({0.8 + 0.2 * k_logo:.3f}) translate(-540,-640)">'
          + logo(cidade, 540, 400, 820) + '</g>')
    s += (f'<g opacity="{k_txt:.2f}"><text x="540" y="1040" font-family="{FONT}" font-weight="bold" font-size="76" '
          f'fill="#fff" text-anchor="middle">Quer ser o próximo?</text></g>')
    s += (f'<g opacity="{k_btn:.2f}" transform="translate(540,1165) scale({pulse * (0.8 + 0.2 * k_btn):.3f}) translate(-540,-1165)">'
          f'<rect x="230" y="1105" width="620" height="120" rx="60" fill="{RED}"/>'
          f'<text x="540" y="1186" font-family="{FONT}" font-weight="bold" font-size="58" fill="#fff" '
          f'text-anchor="middle">Chama no direct</text></g>')
    s += character("beto", "joinha", "rindo", 300, 1860 + bob[0], 0.5)
    s += character("julia", "comemorando", "feliz", 790, 1860 + bob[1], 0.5)
    return s


def main():
    os.makedirs(OUT + "/svg", exist_ok=True)
    os.makedirs(OUT + "/cenas", exist_ok=True)
    pngs = []
    for c in CENAS:
        body = c["bg"] + c["body"]() + caption(*c["fala"]) + tag(f'Cena {c["n"]} · {c["t"]}')
        pngs.append(save(f'cena-{c["n"]}', svg(body), "cenas"))
    pngs.append(save("cena-7", svg(cena_final(os.environ.get("HIST_CIDADE", "eldorado")) + tag("Cena 7 · 36–42s")), "cenas"))

    # folha de personagens
    sheet_w, sheet_h = 2400, 2500
    b = f'<rect width="{sheet_w}" height="{sheet_h}" fill="#fdfcf8"/>'
    b += (f'<text x="60" y="110" font-family="{FONT}" font-weight="bold" font-size="72" fill="{INK}">'
          f'Elenco da historinha</text>')
    rows = [
        ("beto", "Beto · instrutor · voz Brian",
         [("parado", "neutro", "normal"), ("explicando", "rindo", "rindo"), ("joinha", "confiante", "confiante"),
          ("comemorando", "rindo", "comemorando"), ("parado", "concentrado", "sério")]),
        ("julia", "Júlia · aluna · voz Matilda",
         [("nervoso", "nervoso", "nervosa"), ("parado", "neutro", "normal"), ("dirigindo", "concentrado", "dirigindo"),
          ("segurando", "feliz", "aprovada"), ("comemorando", "feliz", "comemorando")]),
    ]
    for ri, (key, title, poses) in enumerate(rows):
        y0 = 200 + ri * 1150
        b += f'<text x="60" y="{y0 + 40}" font-family="{FONT}" font-weight="bold" font-size="52" fill="{CAST[key]["shirt"]}">{title}</text>'
        for i, (pose, expr, lab) in enumerate(poses):
            cx = 260 + i * 470
            b += f'<rect x="{cx - 215}" y="{y0 + 80}" width="430" height="1000" rx="30" fill="#f1f3f5"/>'
            b += character(key, pose, expr, cx, y0 + 960, 0.78, shake=(expr == "nervoso" and pose == "nervoso"))
            b += f'<text x="{cx}" y="{y0 + 1040}" font-family="{FONT}" font-size="40" fill="{INK}" text-anchor="middle">{lab}</text>'
    pngs.append(save("personagens", svg(b, sheet_w, sheet_h)))

    # folha de cenários
    cw, chh = 3 * 540 + 4 * 40, 960 + 200
    b = f'<rect width="{cw}" height="{chh}" fill="#fdfcf8"/>'
    b += f'<text x="40" y="90" font-family="{FONT}" font-weight="bold" font-size="60" fill="{INK}">Cenários</text>'
    for i, (fn, lab) in enumerate(((bg_sala, "Sala da autoescola"),
                                   (lambda: bg_carro() + fg_carro(), "Carro por dentro"),
                                   (lambda: bg_prova() + car_side(380, 1480, 0.95), "Local da prova"))):
        x = 40 + i * 580
        b += f'<g transform="translate({x},130) scale(0.5)"><svg width="{W}" height="{H}">{fn()}</svg></g>'
        b += f'<rect x="{x}" y="130" width="540" height="960" fill="none" stroke="{INK}" stroke-width="4"/>'
        b += f'<text x="{x + 270}" y="1140" font-family="{FONT}" font-size="40" fill="{INK}" text-anchor="middle">{lab}</text>'
    pngs.append(save("cenarios", svg(b, cw, chh)))
    return pngs


if __name__ == "__main__":
    for p in main():
        print(p)
