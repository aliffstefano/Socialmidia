// Reels das autoescolas Nova Alvorada: texto animado + narração ElevenLabs (scripts/reels/narrar.py).
// Uso: node scripts/reels/autoescola_reel.js <id> <cidade> <voz>   ex.: 2027-seu-ano eldorado brian
// Roteiros em REELS abaixo: cada cena = [narração, html da tela]. {c}/{C} = cidade. A cena dura a fala + respiro.
// Saída: conteudo/autoescolas/reels/<id>-<cidade>-<voz>.mp4 (+ -capa.jpg). Visual: preto/branco, sublinhado vermelho,
// Montserrat, área segura (nada nos 380px de baixo nem nos 120px da direita).
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'), os = require('os');
const { execFileSync } = require('child_process');
const RAIZ = path.join(__dirname, '..', '..'), RED = '#C00204', FPS = 30;
const CID = { eldorado: { n: 'Eldorado', zap: '(67) 99613-2269' }, caarapo: { n: 'Caarapó', zap: '(67) 99301-0402' },
  itaquirai: { n: 'Itaquiraí', zap: '(67) 99618-1286' } };
const PARE = `<svg width="380" height="380" viewBox="0 0 100 100"><polygon points="30,2 70,2 98,30 98,70 70,98 30,98 2,70 2,30" fill="#fff"/><polygon points="31,6 69,6 94,31 94,69 69,94 31,94 6,69 6,31" fill="#d0161c"/><text x="50" y="60" text-anchor="middle" font-family="Arial Black,Arial" font-weight="900" font-size="27" fill="#fff">PARE</text></svg>`;
const LOMBADA = `<svg width="380" height="380" viewBox="0 0 100 100"><rect x="15" y="15" width="70" height="70" rx="6" transform="rotate(45 50 50)" fill="#f7c600" stroke="#111" stroke-width="3"/><path d="M24 62 H36 Q50 38 64 62 H76" fill="none" stroke="#111" stroke-width="6" stroke-linejoin="round"/></svg>`;
const PROIBIDO = `<svg width="380" height="380" viewBox="0 0 100 100"><circle cx="50" cy="50" r="47" fill="#d0161c" stroke="#fff" stroke-width="3"/><rect x="18" y="41" width="64" height="18" fill="#fff"/></svg>`;
const placa = (svg, cls = '') => `<div class="placa ${cls}" data-in=".1">${svg}</div>`;
const CD = '<div class="cd"></div>';
const n = (num) => `<div class="n" data-in="0">${num}</div>`;
const REELS = {
  '2027-seu-ano': [
    ['Sinais de que dois mil e vinte e sete é o ano de você realizar o sonho da sua habilitação.',
      `<div class="k" data-in="0">Autoescola Nova Alvorada · {C}</div><h1 class="m" data-in=".15">Sinais de que <em>2027</em> é o ano de você realizar o sonho da sua <em>habilitação</em></h1>`],
    ['Sinal número um: você ainda pede carona pra ir no mercado.',
      `${n(1)}<div class="k" data-in=".05">Sinal 1</div><h1 data-in=".15">Você ainda pede <em>carona</em> pra ir no mercado.</h1>`],
    ['Sinal dois: você já sabe de cor o horário do ônibus.',
      `${n(2)}<div class="k" data-in=".05">Sinal 2</div><h1 data-in=".15">Você já sabe de cor o horário do <em>ônibus</em>.</h1>`],
    ['Sinal três: toda festa é a mesma luta pra voltar pra casa.',
      `${n(3)}<div class="k" data-in=".05">Sinal 3</div><h1 data-in=".15">Toda festa é a mesma luta pra <em>voltar pra casa</em>.</h1>`],
    ['Sinal quatro: dá medo, mas a vontade é maior ainda.',
      `${n(4)}<div class="k" data-in=".05">Sinal 4</div><h1 data-in=".15">Dá medo, mas a <em>vontade</em> é maior ainda.</h1>`],
    ['Se identificou? Então começa em janeiro com a gente. Chama no direct ou no WhatsApp! Autoescola Nova Alvorada, {c}.',
      `<div class="k" data-in="0">Se identificou?</div><h1 data-in=".15">Começa em <em>janeiro</em> com a gente.</h1>
       <div class="sub c" data-in=".8">Chama no direct ou no WhatsApp<br><b>{Z}</b></div><img class="logo c" data-in="1.2" src="{LOGO}">`]],
  'checklist-estrada': [
    ['Vai pegar estrada no fim de ano? Antes de viajar, confere essas cinco coisas.',
      `<div class="k" data-in="0">Autoescola Nova Alvorada · {C}</div><h1 class="g" data-in=".15">Vai pegar <em>estrada</em> no fim de ano?</h1><div class="sub" data-in=".8">Confere essas 5 coisas antes. 🚗</div>`],
    ['Número um: pi-néus e estepe. Calibra com o pi-néu frio, na pressão do manual.',
      `${n(1)}<div class="k" data-in=".05">1 de 5</div><h1 data-in=".15">Pneus e <em>estepe</em></h1><div class="sub" data-in=".8">Calibra com o pneu frio, na pressão do manual.</div>`],
    ['Dois: freio. Pedal mole ou barulho estranho? Revisa antes de sair.',
      `${n(2)}<div class="k" data-in=".05">2 de 5</div><h1 data-in=".15"><em>Freio</em></h1><div class="sub" data-in=".8">Pedal mole ou barulho estranho? Revisa antes de sair.</div>`],
    ['Três: luzes e palhetas. Farol, seta, luz de freio e limpador funcionando.',
      `${n(3)}<div class="k" data-in=".05">3 de 5</div><h1 data-in=".15">Luzes e <em>palhetas</em></h1><div class="sub" data-in=".8">Farol, seta, luz de freio e limpador funcionando.</div>`],
    ['Quatro: óleo e água. Confere o nível com o motor frio.',
      `${n(4)}<div class="k" data-in=".05">4 de 5</div><h1 data-in=".15">Óleo e <em>água</em></h1><div class="sub" data-in=".8">Confere o nível com o motor frio.</div>`],
    ['Cinco: documentos. Cê ene agá e documento do carro, físicos ou digitais.',
      `${n(5)}<div class="k" data-in=".05">5 de 5</div><h1 data-in=".15"><em>Documentos</em></h1><div class="sub" data-in=".8">CNH e documento do carro, físicos ou digitais.</div>`],
    ['Boa viagem, e cinto pra todo mundo! Salva esse vídeo e manda pra quem vai pegar estrada. Autoescola Nova Alvorada, {c}.',
      `<div class="k" data-in="0">Boa viagem!</div><h1 data-in=".15"><em>Cinto</em> pra todo mundo.</h1>
       <div class="sub c" data-in=".8">Salva e manda pra quem vai pegar estrada.</div><img class="logo c" data-in="1.2" src="{LOGO}">`]],
  'quiz-placas': [
    ['Quiz de placas! Será que você acerta as três? Valendo!',
      `<div class="k" data-in="0">Autoescola Nova Alvorada · {C}</div><h1 class="g" data-in=".15">Quiz de <em>placas</em> 🚦</h1><div class="sub" data-in=".8">Será que você acerta as 3?</div>`],
    ['Placa número um. O que essa placa manda fazer? Pensa aí!',
      `<div class="k" data-in="0">Placa 1</div><h1 class="m" data-in=".1">O que essa placa manda fazer?</h1>${placa(PARE)}${CD}`, 5],
    ['Parada obrigatória! Para o carro totalmente, olha, e só segue com a via livre.',
      `<div class="k" data-in="0">Resposta 1</div><h1 data-in=".1"><em>Parada obrigatória</em></h1><div class="sub" data-in=".7">Para totalmente, olha e só segue com a via livre.</div>${placa(PARE, 'p')}`],
    ['Placa dois. E essa amarela, o que ela avisa?',
      `<div class="k" data-in="0">Placa 2</div><h1 class="m" data-in=".1">E essa amarela, o que ela avisa?</h1>${placa(LOMBADA)}${CD}`, 5],
    ['Lombada à frente! Placa amarela avisa um perigo: reduz antes de chegar.',
      `<div class="k" data-in="0">Resposta 2</div><h1 data-in=".1"><em>Lombada</em> à frente</h1><div class="sub" data-in=".7">Placa amarela avisa um perigo: reduz antes de chegar.</div>${placa(LOMBADA, 'p')}`],
    ['Placa três. E essa vermelha, o que quer dizer?',
      `<div class="k" data-in="0">Placa 3</div><h1 class="m" data-in=".1">E essa vermelha, o que quer dizer?</h1>${placa(PROIBIDO)}${CD}`, 5],
    ['Sentido proibido! Não entra: pra você, aquela rua é contramão.',
      `<div class="k" data-in="0">Resposta 3</div><h1 data-in=".1"><em>Sentido proibido</em></h1><div class="sub" data-in=".7">Não entra: pra você, aquela rua é contramão.</div>${placa(PROIBIDO, 'p')}`],
    ['E aí, quantas você acertou? Conta aqui nos comentários! Autoescola Nova Alvorada, {c}.',
      `<div class="k" data-in="0">E aí?</div><h1 data-in=".15">Quantas você <em>acertou</em>?</h1>
       <div class="sub c" data-in=".8">Conta aqui nos comentários! 👇</div><img class="logo c" data-in="1.2" src="{LOGO}">`]],
};
const [id, cid, voz] = process.argv.slice(2);
if (!REELS[id] || !CID[cid] || !['brian', 'matilda'].includes(voz)) { console.log('uso: <id> <cidade> <brian|matilda>', Object.keys(REELS)); process.exit(1); }
// cenas alternam preto (par) e branco (ímpar); o logo segue o fundo
const logo = (v) => 'data:image/png;base64,' + fs.readFileSync(path.join(RAIZ, 'assets', 'artes-base', `na_${cid}_${v}.png`)).toString('base64');
const sub = (s, i) => s.replaceAll('{c}', CID[cid].n).replaceAll('{C}', CID[cid].n).replaceAll('{Z}', CID[cid].zap)
  .replaceAll('{LOGO}', logo(i % 2 ? 'orig' : 'escuro'));
const cenas = REELS[id].map(([f, h, x], i) => [sub(f, i), sub(h, i), x || 0]);  // x = segundos de contagem após a fala
const SAIDA = path.join(RAIZ, 'conteudo', 'autoescolas', 'reels', `${id}-${cid}-${voz}`);
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'reel-'));
const AUD = path.join(os.tmpdir(), `reel-audio-${id}-${cid}-${voz}`);  // cache: não paga a narração de novo ao refazer o vídeo
// 1) narração
fs.writeFileSync(path.join(tmp, 'roteiro.json'), JSON.stringify({ voz, falas: cenas.map((c) => c[0]) }));
execFileSync('python3', [path.join(__dirname, 'narrar.py'), path.join(tmp, 'roteiro.json'), AUD], { stdio: 'inherit' });
const durs = JSON.parse(fs.readFileSync(path.join(AUD, 'duracoes.json')));
const PRE = 0.15, POS = 0.55; let t = 0; const tempos = durs.map((d, i) => { const a = t; t += PRE + d + cenas[i][2] + (i === durs.length - 1 ? 1.4 : POS); return [a, t]; });
const DUR = t;
const html = `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700;900&display=block" rel="stylesheet"><style>
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#121212;color:#fff;font-family:Montserrat,sans-serif}
.cena{position:absolute;inset:0;padding:360px 120px 0 100px;display:none}.cena.b{background:#fff;color:#111}
.k{font-weight:700;font-size:46px;opacity:.85}
h1{font-weight:900;font-size:120px;line-height:1.14;letter-spacing:-2px;margin-top:30px}h1.g{font-size:128px}h1.m{font-size:104px}.sub.c{text-align:center}.logo.c{margin-left:auto;margin-right:auto}
em{font-style:normal;text-decoration:underline;text-decoration-color:${RED};text-decoration-thickness:16px;text-underline-offset:16px;text-decoration-skip-ink:none}
.sub{font-weight:600;font-size:54px;line-height:1.4;margin-top:70px}.sub b{font-weight:900}
.n{position:absolute;right:60px;top:900px;font-weight:900;font-size:680px;line-height:1;color:${RED};opacity:.12}
.logo{display:block;margin-top:90px;max-height:200px;max-width:440px}
.placa{margin-top:90px;display:flex;justify-content:center}.placa.p{margin-top:70px}.placa.p svg{width:260px;height:260px}
.cd{position:absolute;left:0;right:0;top:1330px;text-align:center;font-weight:900;font-size:150px;color:${RED};opacity:0}
.barra{position:absolute;left:100px;right:120px;top:250px;height:10px;border-radius:5px;background:rgba(127,127,127,.3);z-index:5}
.barra i{display:block;height:100%;border-radius:5px;background:${RED};width:0}
</style></head><body><div class="barra"><i id="p"></i></div>
${cenas.map(([, h], i) => `<div class="cena${i % 2 ? ' b' : ''}" data-a="${tempos[i][0]}" data-b="${tempos[i][1]}" data-x="${cenas[i][2]}">${h}</div>`).join('')}
<script>const ease=x=>1-Math.pow(1-Math.min(Math.max(x,0),1),3);
window.setT=t=>{document.getElementById('p').style.width=(100*t/${DUR})+'%';
 document.querySelectorAll('.cena').forEach(c=>{const a=+c.dataset.a,b=+c.dataset.b,on=t>=a&&t<b;c.style.display=on?'block':'none';if(!on)return;
  const x=+c.dataset.x;c.querySelectorAll('.cd').forEach(e=>{const r=${POS}+0;const fim=b-${POS};const ini=fim-x;e.style.opacity=t>=ini&&t<fim?1:0;e.textContent=Math.max(1,Math.ceil(fim-t));});
  c.querySelectorAll('[data-in]').forEach(e=>{const p=ease((t-a-(+e.dataset.in))/.4);e.style.opacity=e.classList.contains('n')?.14*p:p;
   e.style.transform=e.classList.contains('n')?'scale('+(1.15-.15*p)+')':'translateY('+(50*(1-p))+'px)';});});};</script></body></html>`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.setContent(html, { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready);
  const total = Math.round(DUR * FPS);
  for (let f = 0; f < total; f++) { await p.evaluate((x) => window.setT(x), f / FPS);
    await p.screenshot({ path: path.join(tmp, String(f).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 90 }); }
  fs.mkdirSync(path.dirname(SAIDA), { recursive: true });
  await p.evaluate((x) => window.setT(x), tempos[0][1] - 0.3); await p.screenshot({ path: SAIDA + '-capa.jpg', type: 'jpeg', quality: 92 });
  await b.close();
  // 2) áudio: cada fala no início da sua cena (+PRE)
  const ins = durs.map((_, i) => ['-i', path.join(AUD, `cena-${String(i).padStart(2, '0')}.mp3`)]).flat();
  const filt = durs.map((_, i) => `[${i + 1}:a]adelay=${Math.round((tempos[i][0] + PRE) * 1000)}:all=1[a${i}]`).join(';')
    + ';' + durs.map((_, i) => `[a${i}]`).join('') + `amix=inputs=${durs.length}:normalize=0,apad[aud]`;
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(tmp, '%05d.jpg'), ...ins,
    '-filter_complex', filt, '-map', '0:v', '-map', '[aud]', '-t', String(DUR), '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20',
    '-preset', 'medium', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', SAIDA + '.mp4']);
  fs.rmSync(tmp, { recursive: true });
  console.log(SAIDA + '.mp4', DUR.toFixed(1) + 's');
})();
