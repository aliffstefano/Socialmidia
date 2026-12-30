"""Publica uma foto no FEED pela API oficial do Instagram (estilo do publicar_story.py).

A imagem precisa estar commitada e enviada (a Meta baixa pelo link raw do GitHub) e ser JPEG.
Uso:
  python3 scripts/publicar_post.py <conta> <arte.jpg> <legenda.txt>            # publica
  python3 scripts/publicar_post.py <conta> <arte.jpg> <legenda.txt> --testar   # só cria o container, não publica
Contas: eldorado, caarapo, itaquirai, cfcinteligente, eng.aliff
Nunca reenvia o media_publish depois de erro de conexão: confere na conta se o post já entrou.
"""
import json, os, sys, time

sys.path.insert(0, os.path.dirname(__file__))
from coletar_insights import CONTAS
from publicar_story import RAW, chamar


def ultimos(ig):
    return [m["id"] for m in chamar("GET", f"{ig}/media", fields="id", limit=5).get("data", [])]


def publicar(conta, arte, legenda, testar=False):
    ig = CONTAS[conta]
    c = chamar("POST", f"{ig}/media", image_url=RAW + arte.replace(os.sep, "/"), caption=legenda)
    if "id" not in c:
        return {"ok": False, "etapa": "container", "erro": c.get("error")}
    for _ in range(20):
        st = chamar("GET", c["id"], fields="status_code,status")
        if st.get("status_code") == "FINISHED":
            break
        if st.get("status_code") == "ERROR":
            return {"ok": False, "etapa": "processamento", "erro": st.get("status")}
        time.sleep(5)
    else:
        return {"ok": False, "etapa": "processamento", "erro": "demorou demais"}
    if testar:
        return {"ok": True, "testado": True, "container": c["id"]}
    antes = ultimos(ig)
    try:
        p = chamar("POST", f"{ig}/media_publish", creation_id=c["id"])
    except Exception as e:
        time.sleep(30)
        novos = [m for m in ultimos(ig) if m not in antes]
        return {"ok": bool(novos), "media_id": novos[0] if novos else None, "aviso": f"conexão: {e}"}
    if "id" not in p:
        return {"ok": False, "etapa": "publicar", "erro": p.get("error")}
    return {"ok": True, "media_id": p["id"], "link": chamar("GET", p["id"], fields="permalink").get("permalink")}


if __name__ == "__main__":
    a = sys.argv[1:]
    r = publicar(a[0], a[1], open(a[2], encoding="utf-8").read().strip(), "--testar" in a)
    print(json.dumps(r, ensure_ascii=False))
    sys.exit(0 if r["ok"] else 1)
