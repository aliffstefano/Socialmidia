// Stories de Natal 25/12/2026 (Nova Alvorada x3, @eng.aliff, @cfcinteligente).
// Reaproveita o visual do gerador semanal. Rode: node scripts/artes/natal_2026-12-25.js (preserva _aprovado).
const { chromium } = require('playwright'); const fs=require('fs'), path=require('path');
const S=path.join(__dirname,'..','..','assets','artes-base'), R=path.join(__dirname,'..','..','conteudo');
const img=(f,m='png')=>`data:image/${m};base64,`+fs.readFileSync(path.join(S,f)).toString('base64');
const RED='#C00204', D='2026-12-25';
const FONT=`<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@700;900&display=block" rel="stylesheet">`;
const BASECSS=`*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden}body{font-family:Montserrat,sans-serif;position:relative}
.w{position:absolute;left:96px;right:96px;top:300px}.k{font-weight:700;font-size:34px;opacity:.8}
h1{font-weight:900;font-size:112px;line-height:1.15;margin-top:28px;letter-spacing:-2px}
.sub{font-weight:700;font-size:56px;line-height:1.4;margin-top:50px}
.logo{position:absolute;left:50%;transform:translateX(-50%);bottom:140px;max-height:200px;max-width:420px}`;
// Árvore de Natal estilizada (triângulos), cor por parâmetro
const arvore=(c,o)=>`<svg style="position:absolute;right:-60px;bottom:400px;opacity:${o}" width="420" height="520" viewBox="0 0 100 124"><path d="M50 8 L80 48 H64 L88 80 H68 L94 110 H6 L32 80 H12 L36 48 H20 Z" fill="${c}"/><rect x="43" y="110" width="14" height="14" fill="${c}"/><path d="M50 0 L52.4 5 L58 5.6 L53.8 9.2 L55 14.6 L50 11.8 L45 14.6 L46.2 9.2 L42 5.6 L47.6 5 Z" fill="${c}"/></svg>`;
const TH={preto:{bg:'#121212',fg:'#fff',logo:'escuro',drop:.2},branco:{bg:'#FFFFFF',fg:'#111',logo:'orig',drop:.08}};
const na=(th,c,t)=>`<!doctype html><html><head><meta charset="utf-8">${FONT}<style>${BASECSS}
body{background:${TH[th].bg};color:${TH[th].fg}}
em{font-style:normal;text-decoration:underline;text-decoration-color:${RED};text-decoration-thickness:14px;text-underline-offset:14px;text-decoration-skip-ink:none}
.sub em{text-decoration-thickness:8px;text-underline-offset:10px}</style></head><body>${arvore(RED,TH[th].drop)}
<div class="w"><div class="k">${t.k}</div><h1>${t.h}</h1>${t.sub?`<div class="sub">${t.sub}</div>`:''}</div>
<img class="logo" src="${img(`na_${c}_${TH[th].logo}.png`)}"></body></html>`;
const box=(bg,t,logo='')=>`<!doctype html><html><head><meta charset="utf-8">${FONT}<style>${BASECSS}
body{background:${bg};color:#fff}h1 em,.sub em{font-style:normal;background:#fff;color:${bg};padding:0 14px;border-radius:10px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
</style></head><body>${arvore('#fff',.12)}<div class="w"><div class="k">${t.k}</div><h1>${t.h}</h1>${t.sub?`<div class="sub">${t.sub}</div>`:''}</div>${logo}</body></html>`;
const ENG='#0f3b40', CI='#2a1b8f', ciLogo=`<img class="logo" style="height:150px;border-radius:28px" src="${img('cfcint.jpg','jpeg')}">`;
const CID={eldorado:{n:'Eldorado',var:'DYALOG_ELDORADO'},caarapo:{n:'Caarapó',var:'DYALOG_CAARAPO'},itaquirai:{n:'Itaquiraí',var:'DYALOG_ITAQUIRAI'}};
const NA=[
 ['1-natal_SLIDER','preto','09:00','Slider','Slider 🔥: Pronto pra dirigir em 2027?',c=>({k:`Nova Alvorada · ${CID[c].n}`,h:'Feliz <em>Natal</em>! 🎄',sub:'Obrigado por estar com a gente em 2026. Que 2027 venha com a sua CNH na mão.'})],
 ['2-volta-ceia_ENQUETE','branco','18:00','Enquete','Pergunta: Já combinou? · Opções: Já combinamos ✅ / Vamos de carona',c=>({k:'Natal com festa? 🎉',h:'Combina <em>antes</em> quem volta dirigindo.',sub:'Se beber, não dirija. Quem dirige fica no refri.'})]];
const ENGS=[['eng-natal_SLIDER','09:00','Slider','Slider 😍: Quanto você quer construir em 2027?',{k:'Eng. Civil · CREA-MS 68001',h:'Feliz <em>Natal</em>! 🎄',sub:'Que 2027 seja o ano da sua casa sair do papel.'}]];
const CIS=[['cfcint-natal_ENQUETE','09:00','Enquete','Pergunta: Sua meta pra 2027? · Opções: Mais matrículas / Menos faltas',{k:'CFC Inteligente',h:'Feliz <em>Natal</em>, dono de CFC! 🎄',sub:'Que 2027 seja de agenda cheia e financeiro em dia.'}]];
const STK={'1-natal_SLIDER.png':[{type:'slider',question:'Pronto pra dirigir em 2027?',emoji:'🔥'}],
 '2-volta-ceia_ENQUETE.png':[{type:'poll',question:'Já combinou?',options:['Já combinamos ✅','Vamos de carona']}],
 'eng-natal_SLIDER.png':[{type:'slider',question:'Quanto você quer construir em 2027?',emoji:'😍'}],
 'cfcint-natal_ENQUETE.png':[{type:'poll',question:'Sua meta pra 2027?',options:['Mais matrículas','Menos faltas']}]};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 const shot=async(html,file)=>{fs.mkdirSync(path.dirname(file),{recursive:true});await p.setContent(html,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:file});};
 const o={};const add=(key,nome,para,st)=>{o[key]=o[key]||{nome,para,stories:[]};o[key].stories.push(st);};
 for(const [f,th,h,st,op,fn] of NA) for(const c of Object.keys(CID)){const rel=`artes/${D}/autoescola-${c}-${f}.png`;await shot(na(th,c,fn(c)),`${R}/${rel}`);
   add(`autoescola-${c}`,`Nova Alvorada ${CID[c].n}`,CID[c].var,{hora:h,arte:`conteudo/${rel}`,sticker:st,opcoes:op});}
 for(const [f,h,st,op,t] of ENGS){const rel=`artes/${D}/${f}.png`;await shot(box(ENG,t),`${R}/${rel}`);add('eng.aliff','@eng.aliff','DYALOG_NUMERO',{hora:h,arte:`conteudo/${rel}`,sticker:st,opcoes:op});}
 for(const [f,h,st,op,t] of CIS){const rel=`artes/${D}/${f}.png`;await shot(box(CI,t,ciLogo),`${R}/${rel}`);add('cfcinteligente','@cfcinteligente','DYALOG_NUMERO',{hora:h,arte:`conteudo/${rel}`,sticker:st,opcoes:op});}
 for(const [k,cfg] of Object.entries(o)){const pre=k.startsWith('autoescola')?'A':k==='eng.aliff'?'E':'C';cfg.stories.forEach((st,i)=>st.codigo=`25/12-${pre}${i+1}`);
   if(k.startsWith('autoescola')) cfg.obs='Feriado de Natal: respostas no próximo dia de atendimento.';}
 const arq=`${R}/agenda/${D}.json`; let aprovado=false;
 if(fs.existsSync(arq)){const v=JSON.parse(fs.readFileSync(arq,'utf8'));aprovado=!!v._aprovado;for(const k of Object.keys(o)) if(v[k]&&v[k].aprovado===false) o[k].aprovado=false;}
 fs.writeFileSync(arq,JSON.stringify({_aprovado:aprovado,...o},null,1));
 const sp=`${R}/agenda/_stickers_robo.json`, sj=JSON.parse(fs.readFileSync(sp,'utf8'));Object.assign(sj,STK);fs.writeFileSync(sp,JSON.stringify(sj,null,1));
 await b.close();console.log('ok');})();
