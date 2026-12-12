"""Teste do robô de Stories SEM PUBLICAR: confere se o celular responde e se cada conta monta o story.

Só usa /health e /story com dry_run=True (o mesmo ensaio que o postar_robo.py faz antes de publicar).
Nunca chama /story sem dry_run. Confere na Meta, antes e depois, que nenhum story novo apareceu.
Não grava nada no repositório. Uso: python3 scripts/testar_robo.py
"""
import os, sys, time
sys.path.insert(0, os.path.dirname(__file__))
import postar_robo as pr

ARTE = "conteudo/artes/2026-12-14/autoescola-{c}-1-cnh-presente_ENQUETE.png"
PERFIS = {"autoescola-eldorado": "eldorado", "autoescola-caarapo": "caarapo", "autoescola-itaquirai": "itaquirai"}


def main():
    if not os.environ.get("STORY_API_URL"):
        print("FALHA: STORY_API_URL não está configurada neste ambiente.")
        return
    h = pr.chamar("/health", timeout=60)
    print("celular /health:", "NÃO responde (" + str(h.get("error")) + ")" if h.get("error") else "responde", "| ocupado" if h.get("busy") else "| livre")
    if h.get("error"):
        return
    for perfil, c in PERFIS.items():
        token = os.environ.get(pr.CFG[perfil]["token_env"])
        if not token:
            print(f"{perfil}: sem token neste ambiente"); continue
        arte = ARTE.format(c=c)
        st = pr.stickers_de(perfil, arte)
        st = pr.posicionar(arte, st)
        st = [{k: v for k, v in s.items() if not (s["type"] == "poll" and k == "question")} for s in st]
        try:
            antes = pr.no_ar(pr.CFG[perfil]["ig"])
        except Exception as e:
            antes = None; print(f"{perfil}: não consegui ler a Meta antes ({e})")
        pr.esperar_livre()
        r = pr.chamar("/story", {"image_url": pr.RAW + arte, "stickers": st, "dry_run": True}, token)
        ok = bool(r.get("ok"))
        print(f"{perfil}: ensaio {'OK' if ok else 'FALHOU'}" + ("" if ok else f" ({r.get('error')})")
              + (f" | caixas: {len(r.get('boxes') or [])}" if ok else ""))
        time.sleep(20)
        try:
            depois = pr.no_ar(pr.CFG[perfil]["ig"])
            if antes is not None:
                print(f"{perfil}: stories no ar antes {antes}, depois {depois}" + ("  <-- ATENÇÃO: apareceu story novo" if depois > antes else " (nada publicado)"))
        except Exception as e:
            print(f"{perfil}: não consegui ler a Meta depois ({e})")


if __name__ == "__main__":
    main()
