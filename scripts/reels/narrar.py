"""Narração dos Reels pela ElevenLabs (ELEVENLABS_API_KEY no ambiente). Vozes aprovadas, alternando homem/mulher:
Brian (masculina) e Matilda (feminina), modelo eleven_v4, idioma pt.
Uso: python3 scripts/reels/narrar.py <roteiro.json> <pasta_saida>
roteiro.json: {"voz": "brian"|"matilda", "falas": ["texto cena 1", ...]}  → cena-00.mp3 ... + duracoes.json
"""
import json, os, subprocess, sys, urllib.request

VOZES = {"brian": "nPczCjzI2devNBz1zQrb", "matilda": "XrExE9yKIg1WjnnlVkGX"}


def tts(texto, voz, destino):
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{VOZES[voz]}?output_format=mp3_44100_128", method="POST",
        data=json.dumps({"text": texto, "model_id": "eleven_v4", "language_code": "pt"}).encode(),
        headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r, open(destino, "wb") as f:
        f.write(r.read())


def duracao(arq):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", arq]))


if __name__ == "__main__":
    rot, saida = json.load(open(sys.argv[1], encoding="utf-8")), sys.argv[2]
    os.makedirs(saida, exist_ok=True)
    durs = []
    for i, fala in enumerate(rot["falas"]):
        arq = os.path.join(saida, f"cena-{i:02d}.mp3")
        if not os.path.exists(arq):
            tts(fala, rot["voz"], arq)
        durs.append(round(duracao(arq), 3))
        print(i, durs[-1], fala[:50])
    json.dump(durs, open(os.path.join(saida, "duracoes.json"), "w"))
