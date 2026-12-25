// Story de Natal do perfil pessoal (@aliffstefano), para postar à mão. Fora da agenda do robô.
const { chromium } = require('playwright'); const fs=require('fs'), path=require('path');
const out=path.join(__dirname,'..','..','conteudo','artes','2026-12-25','pessoal-natal_CAIXINHA.png');
const RED='#C00204';
const html=`<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@700;900&display=block" rel="stylesheet"><style>
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden}
body{font-family:Montserrat,sans-serif;background:#121212;color:#fff;position:relative}
.w{position:absolute;left:96px;right:96px;top:280px}.k{font-weight:700;font-size:34px;opacity:.8}
h1{font-weight:900;font-size:112px;line-height:1.15;margin-top:28px;letter-spacing:-2px}
em{font-style:normal;text-decoration:underline;text-decoration-color:${RED};text-decoration-thickness:14px;text-underline-offset:14px;text-decoration-skip-ink:none}
.sub{font-weight:700;font-size:50px;line-height:1.45;margin-top:50px}.sub b{color:#fff;font-weight:900}.sub span{opacity:.85}
.ass{position:absolute;left:96px;bottom:150px;font-weight:700;font-size:40px;opacity:.75}
</style></head><body>
<svg style="position:absolute;right:-60px;bottom:300px;opacity:.18" width="420" height="520" viewBox="0 0 100 124"><path d="M50 8 L80 48 H64 L88 80 H68 L94 110 H6 L32 80 H12 L36 48 H20 Z" fill="${RED}"/><rect x="43" y="110" width="14" height="14" fill="${RED}"/></svg>
<div class="w"><div class="k">25 de dezembro</div><h1>Feliz <em>Natal</em>! 🎄</h1>
<div class="sub"><b>Hoje celebramos o nascimento de Jesus, o verdadeiro motivo do Natal. 🙏</b><br><br><span><b>Sou grato a Deus por 2026:</b> as três unidades da autoescola, os projetos da engenharia e o CFC Inteligente nascendo.</span><br><br><b>Obrigado a quem caminhou comigo.</b></div></div>
<div class="ass">Aliff Stéfano</div></body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 await p.setContent(html,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:out});await b.close();console.log(out);})();
