"""Narra a historinha com duas vozes (Beto = Brian, Júlia = Matilda) pela ElevenLabs.
Precisa de ELEVENLABS_API_KEY no ambiente (ambiente Default da sessão Social Midia).
Uso: python3 scripts/reels/historinha/narrar_historinha.py <cidade>   (eldorado | itaquirai | caarapo)
Saída: conteudo/autoescolas/reels/historinha-o-dia-da-prova/audio-<cidade>/cena-XX.mp3 + duracoes.json
Só a última fala muda de cidade; as outras são reaproveitadas se já existirem em outra pasta de cidade.
"""
import json, os, shutil, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, ".."))
from narrar import tts, duracao  # noqa: E402
import gen  # noqa: E402

cidade = sys.argv[1] if len(sys.argv) > 1 else "eldorado"
rot = json.load(open(os.path.join(AQUI, "roteiro.json"), encoding="utf-8"))
base = os.path.join(gen.OUT)
saida = os.path.join(base, f"audio-{cidade}")
os.makedirs(saida, exist_ok=True)
durs = []
for i, c in enumerate(rot["cenas"]):
    arq = os.path.join(saida, f"cena-{i:02d}.mp3")
    fala = c["fala"].replace("{cidade}", gen.CIDADES[cidade])
    if not os.path.exists(arq) and "{cidade}" not in c["fala"]:
        for outra in gen.CIDADES:  # reaproveita fala igual já narrada
            cand = os.path.join(base, f"audio-{outra}", f"cena-{i:02d}.mp3")
            if os.path.exists(cand):
                shutil.copy(cand, arq)
                break
    if not os.path.exists(arq):
        tts(fala, c["voz"], arq)
    durs.append(round(duracao(arq), 3))
    print(i, c["voz"], durs[-1], fala[:60])
json.dump(durs, open(os.path.join(saida, "duracoes.json"), "w"))
