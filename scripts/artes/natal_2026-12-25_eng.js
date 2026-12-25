// Natal 25/12 do @eng.aliff no estilo do card do marketing (creme, enfeites, "Feliz Natal" grande com assinatura dourada).
// Gera: story 1080x1920 e card 1080x1350 para mandar no particular (WhatsApp). Postagem manual.
const { chromium } = require('playwright'); const fs=require('fs'), path=require('path');
const B=path.join(__dirname,'..','..'), OUT=path.join(B,'conteudo','artes','2026-12-25');
const foto='data:image/jpeg;base64,'+fs.readFileSync(path.join(B,'assets/artes-base/eng.jpg')).toString('base64');
const VERDE='#1f4d3a', AZUL='#1d3a4f', OURO='#c9962b', VERM='#b3121b';
// guirlanda: ramos de pinheiro + bolas + estrelas (SVG puro, sem foto de banco)
function guirlanda(w,flip){let s='',r=(a)=>{let x=Math.sin(a*99.7)*43758.5453;return x-Math.floor(x)};
 for(let i=0;i<34;i++){const x=r(i+1)*w,y=10+r(i+7)*120,a=r(i+3)*360,l=110+r(i+5)*90;
  s+=`<g transform="translate(${x} ${y}) rotate(${a})"><path d="M0 0 L${l} 0" stroke="#24563a" stroke-width="6"/>${Array.from({length:12},(_,k)=>`<path d="M${k*l/12} 0 l14 -16 M${k*l/12} 0 l14 16" stroke="${k%2?'#2f6b45':'#1d4a31'}" stroke-width="5" stroke-linecap="round"/>`).join('')}</g>`;}
 const bolas=[[.12,95,46,VERM],[.27,140,34,OURO],[.45,90,52,VERM],[.62,150,30,OURO],[.78,100,44,VERM],[.92,135,36,OURO],[.36,40,24,OURO],[.70,45,26,VERM]];
 for(const [fx,y,rr,c] of bolas) s+=`<circle cx="${fx*w}" cy="${y}" r="${rr}" fill="${c}"/><circle cx="${fx*w-rr*.35}" cy="${y-rr*.35}" r="${rr*.28}" fill="#fff" opacity=".35"/>`;
 for(const [fx,y] of [[.05,150],[.53,170],[.86,40],[.2,30]]) s+=`<path transform="translate(${fx*w} ${y}) scale(1.6)" d="M0 -20 L5 -6 L20 -6 L8 3 L12 18 L0 9 L-12 18 L-8 3 L-20 -6 L-5 -6 Z" fill="${OURO}"/>`;
 return `<svg width="${w}" height="230" viewBox="0 0 ${w} 230" style="position:absolute;left:0;${flip?'bottom:0;transform:scaleY(-1)':'top:0'}">${s}</svg>`;}
const page=(W,H,c)=>`<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;700;900&family=Great+Vibes&display=block" rel="stylesheet"><style>
*{margin:0;padding:0;box-sizing:border-box}html,body{width:${W}px;height:${H}px;overflow:hidden}
body{font-family:Montserrat,sans-serif;background:radial-gradient(ellipse at 50% 45%,#fffaf0 0%,#f6ead2 70%,#efdcb8 100%);color:${AZUL};position:relative;text-align:center}
.top{font-weight:500;font-size:${c.f1}px;line-height:1.25}
.fn{position:relative;margin:${c.m}px auto 0;width:900px}
.fn b{display:block;font-weight:900;font-size:${c.fz}px;line-height:.92;letter-spacing:-6px;color:${AZUL}}
.fn i{position:absolute;left:50%;top:58%;transform:translate(-50%,-50%) rotate(-8deg);font-family:'Great Vibes',cursive;font-style:normal;font-size:${c.fz*1.05}px;color:${OURO};text-shadow:0 2px 0 rgba(0,0,0,.08);white-space:nowrap}
.j{font-weight:700;font-size:${c.f2}px;line-height:1.35;margin-top:${c.m2}px;color:${VERDE}}
.t{font-weight:500;font-size:${c.f3}px;line-height:1.4;margin-top:22px}
.ass{display:flex;align-items:center;justify-content:center;gap:24px;margin-top:${c.m3}px}
.ass img{width:${c.ft}px;height:${c.ft}px;border-radius:50%;object-fit:cover;border:6px solid ${OURO}}
.ass div{text-align:left}.ass strong{display:block;font-weight:900;font-size:${c.f4}px;color:${AZUL}}.ass span{font-weight:700;font-size:${c.f4*.62}px;color:${VERDE}}
.w{position:absolute;left:80px;right:80px;top:${c.top}px}
</style></head><body>${guirlanda(W,false)}${guirlanda(W,true)}
<div class="w"><div class="top">O Engenheiro Aliff Stéfano<br>deseja a todos um</div>
<div class="fn"><b>Feliz</b><b>Natal</b><i>Natal</i></div>
<div class="j">Que o nascimento de Jesus traga paz e esperança para o seu lar. 🙏</div>
<div class="t">Obrigado pela confiança em 2026. Que 2027 seja de casa nova, obra boa e família reunida.</div>
<div class="ass"><img src="${foto}"><div><strong>Eng. Aliff Stéfano</strong><span>Engenheiro Civil · CREA-MS 68001<br>@eng.aliff</span></div></div></div>
</body></html>`;
(async()=>{const b=await chromium.launch();
 for(const [nome,W,H,c] of [
  ['eng-natal-marketing_story.png',1080,1920,{top:330,f1:44,m:36,fz:250,f2:44,m2:56,f3:38,m3:70,ft:170,f4:44}],
  ['eng-natal-particular.png',1080,1350,{top:250,f1:36,m:14,fz:180,f2:36,m2:34,f3:31,m3:36,ft:130,f4:38}]]){
  const p=await b.newPage({viewport:{width:W,height:H}});await p.setContent(page(W,H,c),{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
  await p.screenshot({path:path.join(OUT,nome)});await p.close();console.log(nome);}
 await b.close();})();
