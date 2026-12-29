#!/usr/bin/env python3
"""Monta o Reel da historinha "O dia da prova" (1080x1920, 24 fps) a partir das cenas em vetor.

Uso:
  python3 scripts/reels/historinha/video.py eldorado            # sem voz (áudio mudo)
  python3 scripts/reels/historinha/video.py eldorado --voz      # com a narração de narrar_historinha.py
  --sem-legenda                                                   # tira as falas escritas na tela
Precisa de: pip install cairosvg, e ffmpeg.
"""
import argparse, json, math, os, random, shutil, subprocess
from concurrent.futures import ProcessPoolExecutor
import cairosvg
import gen
from gen import character as ch, W, H

AQUI = os.path.dirname(os.path.abspath(__file__))
ROT = json.load(open(os.path.join(AQUI, "roteiro.json"), encoding="utf-8"))
FPS, XF, PRE = 24, 0.4, 0.35  # fps, transição, respiro antes da fala
TMP = "/tmp/historinha_frames"
CFG = {"legenda": True, "cidade": "eldorado"}


def confetti_t(t):
    random.seed(7)
    cols = ["#ef6461", "#ffd166", "#06d6a0", "#118ab2", "#9b5de5"]
    s = ""
    for _ in range(60):
        x0, y0 = random.randint(20, W - 20), random.randint(-1900, 0)
        sp, rot0 = random.randint(250, 450), random.randint(0, 180)
        y = (y0 + t * sp) % 1500 - 100
        x = x0 + 25 * math.sin(t * 3 + x0)
        s += (f'<rect x="{x:.0f}" y="{y:.0f}" width="22" height="40" rx="4" fill="{random.choice(cols)}" '
              f'transform="rotate({rot0 + t * 200:.0f} {x:.0f} {y:.0f})"/>')
    return s


def pop(t, start=0.0, dur=0.35):
    k = min(max((t - start) / dur, 0), 1)
    return 1 - (1 - k) ** 3


def cap(i, t, y=1580):
    c = ROT["cenas"][i]
    if not CFG["legenda"] or not c["tela"]:
        return ""
    k = pop(t, 0.15)
    s = 0.85 + 0.15 * k
    return (f'<g opacity="{k:.2f}" transform="translate({W / 2},{y + 100}) scale({s:.3f}) '
            f'translate({-W / 2},{-(y + 100)})">{gen.caption(c["falante"], c["tela"], y)}</g>')


def zoom(body, t, d, z0=1.0, z1=1.06):
    z = z0 + (z1 - z0) * (t / d)
    return f'<g transform="translate({W / 2},{H * 0.45}) scale({z:.4f}) translate({-W / 2},{-H * 0.45})">{body}</g>'


def s1(t, d):
    jx = 5 * math.sin(t * 45)
    b = gen.bg_sala() + ch("julia", "nervoso", "nervoso", 540 + jx, 1480, 1.0, shake=True)
    return zoom(b, t, d) + cap(0, t)


def s2(t, d):
    bob = -abs(math.sin(t * 5)) * 14
    jx = 3 * math.sin(t * 40) * max(0, 1 - t / 4)
    expr = "nervoso" if t < d * 0.55 else "neutro"
    b = (gen.bg_sala() + ch("julia", "nervoso", expr, 760 + jx, 1480, 0.86)
         + ch("beto", "explicando", "rindo", 330, 1500 + bob, 0.95))
    return zoom(b, t, d, 1.06, 1.0) + cap(1, t)


def car(t, beto_expr, julia_expr):
    vib = 3 * math.sin(t * 28)
    people = (ch("beto", "passageiro", beto_expr, 290, 1760 + vib, 0.9, legs=False)
              + ch("julia", "dirigindo", julia_expr, 790, 1760 + vib, 0.9, legs=False))
    return f'<g transform="translate(0,{vib:.1f})">{gen.bg_carro()}</g>' + people + gen.fg_carro() + gen.hands_on_wheel()


def s3(t, d):
    return zoom(car(t, "confiante", "concentrado"), t, d) + cap(2, t)


def s4(t, d):
    return zoom(car(t, "rindo", "confiante"), t, d, 1.06, 1.0) + cap(3, t)


def s5(t, d):
    breath = 1 + 0.012 * math.sin(t * 2.5)
    expr = "nervoso" if t < d * 0.55 else "confiante"
    b = (gen.bg_prova() + gen.car_side(380, 1480, 0.95)
         + f'<g transform="translate(260,1720) scale(1,{breath:.4f}) translate(-260,-1720)">'
         + ch("julia", "parado", expr, 260, 1720, 0.82) + "</g>")
    return zoom(b, t, d) + cap(4, t)


def s6(t, d):
    jb = -abs(math.sin(t * 6)) * 45
    jj = -abs(math.sin(t * 6 + 1.2)) * 45
    sp = 1 + 0.25 * math.sin(t * 8)
    b = (gen.bg_prova() + confetti_t(t) + ch("julia", "segurando", "feliz", 700, 1720 + jj, 0.85)
         + ch("beto", "comemorando", "rindo", 300, 1730 + jb, 0.86)
         + gen.sparkles([(880, 760, 40 * sp), (560, 640, 30 * sp), (150, 640, 34 * sp)]))
    return zoom(b, t, d) + cap(5, t)


def s7(t, d):
    pulse = 1 + 0.04 * math.sin(t * 5) * (t > 1.2)
    return gen.cena_final(CFG["cidade"], pop(t, 0.0, 0.5), pop(t, 0.5), pop(t, 0.9), pulse,
                          (-abs(math.sin(t * 4)) * 20, -abs(math.sin(t * 4 + 1)) * 30))


FUNCS = [s1, s2, s3, s4, s5, s6, s7]


def render(args):
    i, f, d, cfg = args
    CFG.update(cfg)
    t = f / FPS
    path = f"{TMP}/s{i}/{f:05d}.png"
    cairosvg.svg2png(bytestring=gen.svg(FUNCS[i](t, d)).encode(), write_to=path)
    return path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cidade", nargs="?", default="eldorado", choices=list(gen.CIDADES))
    ap.add_argument("--voz", action="store_true", help="usa audio-<cidade>/ gerado por narrar_historinha.py")
    ap.add_argument("--sem-legenda", action="store_true")
    ap.add_argument("--saida", default=None)
    a = ap.parse_args()
    CFG.update(cidade=a.cidade, legenda=not a.sem_legenda)
    gen.CIDADE = a.cidade

    audio_dir = os.path.join(gen.OUT, f"audio-{a.cidade}")
    falas = json.load(open(os.path.join(audio_dir, "duracoes.json"))) if a.voz else None
    durs = []
    for i, c in enumerate(ROT["cenas"]):
        d = c["base"]
        if falas:
            d = max(d, PRE + falas[i] + 0.9)
        durs.append(round(d * FPS) / FPS)

    shutil.rmtree(TMP, ignore_errors=True)
    jobs = []
    for i, d in enumerate(durs):
        os.makedirs(f"{TMP}/s{i}", exist_ok=True)
        jobs += [(i, f, d, dict(CFG)) for f in range(int(round(d * FPS)))]
    with ProcessPoolExecutor(os.cpu_count() or 2) as ex:
        for n, _ in enumerate(ex.map(render, jobs, chunksize=8)):
            if n % 200 == 0:
                print(n, "/", len(jobs), flush=True)

    clips = []
    for i, _ in enumerate(durs):
        clip = f"{TMP}/s{i}.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{TMP}/s{i}/%05d.png",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", clip], check=True)
        clips.append(clip)

    inputs, filt, last, starts, off = [], [], "0:v", [0.0], 0.0
    for c in clips:
        inputs += ["-i", c]
    for i in range(1, len(clips)):
        off += durs[i - 1] - XF
        starts.append(off)
        filt.append(f"[{last}][{i}:v]xfade=transition=fade:duration={XF}:offset={off:.3f}[v{i}]")
        last = f"v{i}"
    total = sum(durs) - XF * (len(durs) - 1)
    n = len(clips)
    if falas:
        for i in range(n):
            inputs += ["-i", os.path.join(audio_dir, f"cena-{i:02d}.mp3")]
        mix = []
        for i in range(n):
            ms = int((starts[i] + PRE) * 1000)
            filt.append(f"[{n + i}:a]aresample=44100,adelay={ms}|{ms}[a{i}]")
            mix.append(f"[a{i}]")
        filt.append("".join(mix) + f"amix=inputs={n}:normalize=0,apad,atrim=0:{total:.3f}[aout]")
        amap = "[aout]"
    else:
        inputs += ["-f", "lavfi", "-t", f"{total:.3f}", "-i", "anullsrc=r=44100:cl=stereo"]
        amap = f"{n}:a"
    nome = f"historinha-o-dia-da-prova-{a.cidade}-{'com-voz' if falas else 'sem-voz'}"
    if a.sem_legenda:
        nome += "-sem-legenda"
    saida = a.saida or os.path.join(gen.OUT, nome + ".mp4")
    os.makedirs(os.path.dirname(saida), exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(filt),
                    "-map", f"[{last}]", "-map", amap, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
                    "-r", str(FPS), "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", saida],
                   check=True)
    print(saida, round(total, 2))


if __name__ == "__main__":
    main()
