# Historinha ilustrada: "O dia da prova"

Reel em formato de historinha, com personagens desenhados em vetor que não mudam entre cenas.

- **Beto**, instrutor: voz **Brian**.
- **Júlia**, aluna: voz **Matilda**.
- Roteiro, falas e legenda do post: `roteiro.json` (sem baliza; a prova prática é o percurso na rua).
- Aprovado pelo Aliff em 28/12/2026: personagens, roteiro sem baliza e o vídeo sem voz. Ele pediu a logo e a narração. **Não publicar sem o ok dele.**

## Como gerar (ambiente com ELEVENLABS_API_KEY)

```
pip install cairosvg
python3 scripts/reels/historinha/narrar_historinha.py eldorado     # 7 falas, ~400 caracteres
python3 scripts/reels/historinha/video.py eldorado --voz
```

Saída: `conteudo/autoescolas/reels/historinha-o-dia-da-prova/historinha-o-dia-da-prova-eldorado-com-voz.mp4`.
Cada cena estica pra caber a fala. Para Itaquiraí e Caarapó, troque a cidade: só a última fala é narrada de novo.
`--sem-legenda` tira as falas escritas na tela. `python3 scripts/reels/historinha/gen.py` refaz as prévias (personagens, cenários, cenas).

As duas vozes aparecem no mesmo Reel, então ele não entra no rodízio homem/mulher do `_vozes.json`.
