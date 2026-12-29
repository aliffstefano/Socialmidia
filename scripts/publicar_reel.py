"""Publica um Reel (vídeo MP4 já commitado e enviado) pela API oficial do Instagram, com legenda e capa.

Uso: python3 scripts/publicar_reel.py <conta> <video.mp4> <legenda.txt> [--capa capa.jpg] [--testar]
Contas: eldorado, caarapo, itaquirai, cfcinteligente, eng.aliff
Nunca reenvia o media_publish depois de erro de conexão: confere na conta se o Reel já entrou.
"""
import json, os, sys, time, urllib.error, urllib.parse, urllib.request

sys.path.insert(0, os.path.dirname(__file__))
from coletar_insights import CONTAS
from publicar_story import RAW, chamar


def ultimos(ig):
    return [m["id"] for m in chamar("GET", f"{ig}/media", fields="id", limit=5).get("data", [])]


def publicar(conta, video, legenda, capa=None, testar=False):
    ig = CONTAS[conta]
    q = dict(media_type="REELS", video_url=RAW + video, caption=legenda, share_to_feed="true")
    if capa:
        q["cover_url"] = RAW + capa
    c = chamar("POST", f"{ig}/media", **q)
    if "id" not in c:
        return {"ok": False, "etapa": "container", "erro": c.get("error")}
    for _ in range(60):  # até 10 min de processamento
        st = chamar("GET", c["id"], fields="status_code,status")
        if st.get("status_code") == "FINISHED":
            break
        if st.get("status_code") == "ERROR":
            return {"ok": False, "etapa": "processamento", "erro": st.get("status")}
        time.sleep(10)
    else:
        return {"ok": False, "etapa": "processamento", "erro": "demorou demais"}
    if testar:
        return {"ok": True, "testado": True, "container": c["id"]}
    antes = ultimos(ig)
    try:
        p = chamar("POST", f"{ig}/media_publish", creation_id=c["id"])
    except Exception as e:  # conexão caiu: não reenvia, confere na conta
        time.sleep(30)
        novos = [m for m in ultimos(ig) if m not in antes]
        return {"ok": bool(novos), "media_id": novos[0] if novos else None, "aviso": f"conexão: {e}"}
    if "id" not in p:
        return {"ok": False, "etapa": "publicar", "erro": p.get("error")}
    link = chamar("GET", p["id"], fields="permalink").get("permalink")
    return {"ok": True, "media_id": p["id"], "link": link}


if __name__ == "__main__":
    a = sys.argv[1:]
    capa = a[a.index("--capa") + 1] if "--capa" in a else None
    r = publicar(a[0], a[1], open(a[2], encoding="utf-8").read().strip(), capa, "--testar" in a)
    print(json.dumps(r, ensure_ascii=False))
    sys.exit(0 if r["ok"] else 1)
