PAGE = r'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Stock Control</title>
<style>
:root{--bg:#fff;--card:#fff;--side:#fff;--ink:#0b0b0c;--mute:#6b7280;--line:#e8e8ec;--blue:#0b63c9;--blue2:#eef4fd;--green:#12805c;--green2:#e3f6ee;--red:#c43d2e;--red2:#fdeceb;--amber:#b7791f;--g1:#12805c;--g2:#0b63c9}
:root[data-theme=dark]{color-scheme:dark;--bg:#000;--card:#0b0b0b;--side:#000;--ink:#f4f4f5;--mute:#9a9aa3;--line:#222226;--blue:#5aa2f0;--blue2:#10233a;--green:#4fc79b;--green2:#0f2a20;--red:#f0897d;--red2:#2e1512;--amber:#e0b050;--g1:#4fc79b;--g2:#5aa2f0}
:root[data-theme=aurora]{color-scheme:dark;--bg:#0c0714;--card:#150d24;--side:#0f0919;--ink:#f3eefc;--mute:#a79cc2;--line:#2a1d44;--blue:#a78bfa;--blue2:#241743;--green:#5eead4;--green2:#10302d;--red:#fb7185;--red2:#3a1620;--amber:#fbbf24;--g1:#a78bfa;--g2:#5eead4}
:root[data-theme=sunset]{--bg:#fff8f1;--card:#fffdfb;--side:#fff3e6;--ink:#2a1608;--mute:#8a6a52;--line:#f1dcc8;--blue:#e8590c;--blue2:#ffe9d6;--green:#2f9e44;--green2:#e1f5e6;--red:#d6336c;--red2:#fde4ee;--amber:#d9480f;--g1:#e8590c;--g2:#d6336c}
:root[data-theme=emerald]{color-scheme:dark;--bg:#04110c;--card:#082018;--side:#061611;--ink:#e6fbf1;--mute:#85b5a0;--line:#12362a;--blue:#34d399;--blue2:#0d3326;--green:#6ee7b7;--green2:#0f3a2b;--red:#f87171;--red2:#3b1717;--amber:#fbbf24;--g1:#34d399;--g2:#22d3ee}
[hidden]{display:none!important}*{box-sizing:border-box}body{margin:0;font:15px/1.45 system-ui,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--ink)}
.shell{display:grid;grid-template-columns:250px 1fr;min-height:100vh}
aside{background:var(--side);border-right:1px solid var(--line);padding:20px 14px;position:sticky;top:0;height:100vh;display:flex;flex-direction:column}
.brand{display:flex;gap:12px;align-items:center;padding:0 8px 22px}.logo{width:42px;height:42px;border-radius:12px;background:linear-gradient(135deg,#7a5af8,#0b63c9);display:grid;place-items:center;color:#fff}
.brand b{display:block}.brand span{font-size:13px;color:var(--mute)}
nav a{display:flex;gap:12px;align-items:center;padding:10px 12px;border-radius:10px;color:var(--ink);text-decoration:none;cursor:pointer;margin-bottom:4px}
nav a:hover{background:var(--blue2)}nav a.on{background:var(--blue2);color:var(--blue);font-weight:600}
svg.i{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.who{margin-top:auto;border-top:1px solid var(--line);padding:14px 8px 0;font-size:14px}.who span{color:var(--mute);display:block;font-size:13px}
main{padding:30px 36px;max-width:1280px;width:100%}
h1{margin:0;font-size:30px;background:linear-gradient(90deg,var(--g1),var(--g2));-webkit-background-clip:text;background-clip:text;color:transparent}
h2{font-size:17px;margin:0 0 14px}.mute{color:var(--mute)}.top{display:flex;justify-content:space-between;align-items:flex-end;flex-wrap:wrap;gap:12px;margin-bottom:24px}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px;margin-bottom:20px}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:18px;margin-bottom:20px}
.kpi{background:var(--card);border:1px solid var(--line);border-top:3px solid var(--c);border-radius:16px;padding:18px 20px}
.kpi small{color:var(--mute);font-size:14px}.kpi b{display:block;font-size:34px;line-height:1.2;margin-top:6px}
.bar{height:8px;border-radius:8px;background:var(--line);overflow:hidden;min-width:90px}.bar i{display:block;height:100%;background:linear-gradient(90deg,#0b63c9,#12b886)}
table{width:100%;border-collapse:collapse}th{font-size:12px;text-transform:uppercase;letter-spacing:.05em;color:var(--mute);text-align:left}
th,td{padding:10px 8px;border-bottom:1px solid var(--line)}td.n,th.n{text-align:right}.scroll{overflow-x:auto}
input,select{font:inherit;padding:10px 12px;border:1px solid var(--line);border-radius:10px;background:var(--card);color:var(--ink)}
.btn{font:inherit;font-weight:600;padding:10px 16px;border:0;border-radius:10px;background:var(--blue);color:#fff;cursor:pointer;text-decoration:none;display:inline-block}
.btn.green{background:#12805c}.btn.red{background:#c43d2e}.btn.ghost{background:var(--blue2);color:var(--blue)}.btn:disabled{opacity:.5;cursor:wait}
.row{display:flex;gap:10px;flex-wrap:wrap;align-items:center}.grow{flex:1;min-width:220px}
.badge{padding:2px 10px;border-radius:20px;font-size:12px;font-weight:600;background:var(--blue2);color:var(--blue)}.badge.in{background:var(--green2);color:var(--green)}.badge.out,.badge.failed{background:var(--red2);color:var(--red)}
.item{display:flex;gap:12px;align-items:center;padding:8px 4px;border-bottom:1px solid var(--line);cursor:pointer}.item:last-child{border:0}
.thumb{width:46px;height:46px;border-radius:10px;background:var(--blue2);color:var(--blue);display:grid;place-items:center;font-weight:700;object-fit:cover;flex:none}
.mono{font-family:ui-monospace,Consolas,monospace;font-size:13px;word-break:break-all}.err{color:var(--red)}
.bulk{position:sticky;top:0;z-index:5;box-shadow:0 6px 20px rgba(0,0,0,.08)}
.theme{background:none;border:1px solid var(--line);color:var(--ink);border-radius:10px;padding:7px;cursor:pointer;line-height:0}.tl{position:fixed;top:16px;right:16px}
a{color:var(--blue)}
@keyframes up{from{opacity:0;transform:translateY(14px)}}@keyframes pop{from{opacity:0;transform:scale(.6)}}@keyframes grow{from{width:0}}@keyframes float{50%{transform:translate(30px,-40px) scale(1.15)}}
main>div>*{animation:up .55s cubic-bezier(.2,.8,.2,1) both}main>div>*:nth-child(2){animation-delay:.06s}main>div>*:nth-child(3){animation-delay:.12s}main>div>*:nth-child(4){animation-delay:.18s}main>div>*:nth-child(n+5){animation-delay:.24s}
.card,.kpi,.pc{transition:transform .2s,box-shadow .25s,border-color .2s}.card:hover,.kpi:hover{box-shadow:0 12px 34px rgba(11,99,201,.13)}.kpi:hover{transform:translateY(-3px)}
.bar i{animation:grow 1.2s cubic-bezier(.2,.8,.2,1)}.btn{transition:transform .15s,filter .15s,box-shadow .2s}.btn:hover{transform:translateY(-1px);filter:brightness(1.08);box-shadow:0 6px 16px rgba(11,99,201,.25)}.btn:active{transform:none}
nav a{transition:background .15s,transform .15s}nav a:hover{transform:translateX(3px)}.item{transition:background .15s}.item:hover{background:var(--blue2)}tr:hover td{background:var(--blue2)}
.who::after{content:"© Stock Control. All rights reserved.";display:block;margin-top:10px;font-size:12px;color:var(--mute)}
.login.split{padding:0;place-items:stretch;grid-template-columns:1.1fr 1fr}.hero{position:relative;overflow:hidden;color:#fff;padding:70px;display:flex;flex-direction:column;justify-content:center;background:linear-gradient(135deg,#4f46e5,#0b63c9 55%,#12b886)}
.hero h1{background:none;-webkit-text-fill-color:#fff;color:#fff;font-size:42px;line-height:1.15;max-width:520px;position:relative}.hero p{max-width:460px;opacity:.9;position:relative;font-size:17px}.hero li{margin:8px 0;opacity:.95;position:relative}
.orb{position:absolute;border-radius:50%;filter:blur(50px);opacity:.45;animation:float 10s ease-in-out infinite}.formside{display:grid;place-items:center;padding:30px}.formside .card{animation:up .6s both}
.pw{position:relative;margin-bottom:12px}.pw input{margin:0;padding-right:46px}.pw button{position:absolute;right:6px;top:6px;border:0;background:none;color:var(--mute);cursor:pointer;padding:6px;line-height:0;border-radius:8px}.pw button:hover{color:var(--blue);background:var(--blue2)}
.pgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px}.pc{border:1px solid var(--line);border-radius:14px;padding:14px;cursor:pointer;background:var(--card)}.pc:hover{transform:translateY(-4px);border-color:var(--blue);box-shadow:0 12px 28px rgba(11,99,201,.18)}
.hmt{border-collapse:separate;border-spacing:6px}.hmt th,.hmt td{border:0;background:none!important;padding:0}.hmt th{font-size:12px;white-space:nowrap;padding:0 6px;text-transform:none;letter-spacing:0}
.hm{min-width:50px;padding:11px 8px;text-align:center;border-radius:10px;font-weight:700;font-size:13px;color:#fff;background:var(--c);cursor:pointer;animation:pop .45s both;transition:transform .15s,box-shadow .15s}.hm:hover{transform:scale(1.14);box-shadow:0 8px 20px rgba(0,0,0,.28);position:relative;z-index:2}
@keyframes fade{from{opacity:0}}@keyframes slidein{from{transform:translateX(100%)}}@keyframes pop2{from{opacity:0;transform:scale(.94) translateY(8px)}}@keyframes sx{from{transform:scaleX(0)}}@keyframes sy{from{transform:scaleY(0)}}@keyframes dash{from{stroke-dasharray:0 var(--C)}}
.ov{position:fixed;inset:0;background:rgba(10,20,30,.45);backdrop-filter:blur(3px);animation:fade .2s both;z-index:50;transition:opacity .25s}.ov.out{opacity:0}.ov.mid{display:grid;place-items:center}
.drw{position:absolute;right:0;top:0;bottom:0;width:min(440px,100vw);background:var(--card);border-left:1px solid var(--line);box-shadow:-24px 0 70px rgba(0,0,0,.3);display:flex;flex-direction:column;animation:slidein .32s cubic-bezier(.2,.8,.2,1) both;transition:transform .25s}.drw.out{transform:translateX(100%)}
.drw-h{display:flex;justify-content:space-between;gap:12px;padding:24px 24px 10px}.drw-h h2{margin:0;font-size:20px}.drw-b{padding:12px 24px;overflow:auto;flex:1}.drw-f{display:flex;gap:10px;justify-content:flex-end;padding:16px 24px;border-top:1px solid var(--line)}
.fld{display:block;margin-bottom:18px}.fld span{display:block;font-weight:600;font-size:13px;margin-bottom:6px}.fld input,.fld select{width:100%}.fld small{color:var(--mute);display:block;margin-top:5px}
.dlg{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:26px;width:min(440px,92vw);box-shadow:0 30px 80px rgba(0,0,0,.4);animation:pop2 .26s cubic-bezier(.2,.8,.2,1) both}.dlg h2{margin:0 0 8px}
#toasts{position:fixed;right:20px;bottom:20px;display:flex;flex-direction:column;gap:10px;z-index:60}.toast{padding:13px 18px;border-radius:12px;background:var(--card);border:1px solid var(--line);border-left:4px solid var(--green);box-shadow:0 14px 34px rgba(0,0,0,.22);animation:up .3s both;max-width:380px;transition:.3s}.toast.err{border-left-color:var(--red)}.toast.out{opacity:0;transform:translateX(24px)}
.chart{width:100%;height:auto;max-width:900px}.ct{font-size:12px;fill:var(--mute)}.cv{font-size:12px;font-weight:700;fill:var(--ink)}.cbig{font-size:28px;font-weight:700;fill:var(--ink)}.ctrack{fill:var(--line)}.grid{stroke:var(--line)}
.cbar{transform-box:fill-box;transform-origin:left;animation:sx .9s cubic-bezier(.2,.8,.2,1) both;animation-delay:var(--d)}.ccol{transform-box:fill-box;transform-origin:bottom;animation:sy .9s cubic-bezier(.2,.8,.2,1) both;animation-delay:var(--d)}.cseg{animation:dash 1s ease-out both;animation-delay:var(--d)}
.cbar:hover,.ccol:hover,.cseg:hover{filter:brightness(1.18)}.seg{display:inline-flex;border:1px solid var(--line);border-radius:10px;overflow:hidden}.seg button{border:0;background:none;color:var(--ink);padding:8px 14px;cursor:pointer;font:inherit;transition:background .15s}.seg button:hover{background:var(--blue2)}.seg button.on{background:var(--blue);color:#fff}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 12px}.chip{border:1px solid var(--line);background:var(--card);color:var(--ink);border-radius:20px;padding:5px 13px;cursor:pointer;font:inherit;font-size:13px;transition:.15s}.chip:hover{border-color:var(--blue);transform:translateY(-1px)}.chip.on{background:var(--blue);border-color:var(--blue);color:#fff}.chip span{opacity:.65;margin-left:4px}
.tmenu{position:fixed;z-index:70;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:6px;box-shadow:0 18px 50px rgba(0,0,0,.28);width:184px;animation:pop2 .18s both}.tmenu button{display:flex;gap:10px;align-items:center;width:100%;background:none;border:0;color:var(--ink);padding:9px 10px;border-radius:9px;cursor:pointer;font:inherit}.tmenu button:hover,.tmenu button.on{background:var(--blue2)}
.sw{width:16px;height:16px;border-radius:50%;border:1px solid var(--line);display:inline-block}.sw-light{background:#fff}.sw-dark{background:#000}.sw-aurora{background:linear-gradient(135deg,#a78bfa,#0c0714)}.sw-sunset{background:linear-gradient(135deg,#e8590c,#fff3e6)}.sw-emerald{background:linear-gradient(135deg,#34d399,#04110c)}.sw-auto{background:linear-gradient(90deg,#fff 50%,#000 50%)}
.switch{display:inline-flex;align-items:center;gap:8px;cursor:pointer;user-select:none;font-weight:600}.switch input{display:none}.switch i{width:40px;height:23px;border-radius:20px;background:var(--line);position:relative;transition:background .2s}.switch i::after{content:"";position:absolute;left:3px;top:3px;width:17px;height:17px;border-radius:50%;background:#fff;transition:transform .2s;box-shadow:0 1px 3px rgba(0,0,0,.3)}.switch input:checked+i{background:var(--red)}.switch input:checked+i::after{transform:translateX(17px)}
.drw.wide{width:min(820px,100vw)}.pc{position:relative;overflow:hidden}.pcbg{position:absolute;inset:-14px;background-size:cover;background-position:center;filter:blur(14px) saturate(1.25);opacity:.38;transform:scale(1.1);transition:filter .4s,opacity .4s;z-index:0}.pc:hover .pcbg{filter:blur(5px) saturate(1.3);opacity:.55}.pc>*:not(.pcbg){position:relative;z-index:1}
.login.aur{background:#07050f}.login.aur .hero{background:none}.blob{position:absolute;border-radius:50%;filter:blur(90px);opacity:.55;animation:float 14s ease-in-out infinite}.b1{width:540px;height:540px;background:#6d28d9;top:-170px;left:-120px}.b2{width:470px;height:470px;background:#0ea5e9;bottom:-190px;left:30%;animation-delay:-5s}.b3{width:380px;height:380px;background:#ec4899;top:18%;right:-110px;animation-delay:-9s}
.pill{display:inline-block;padding:6px 14px;border-radius:20px;border:1px solid rgba(255,255,255,.22);background:rgba(255,255,255,.08);font-size:13px;margin-bottom:20px;position:relative}.hero h1{font-size:56px;letter-spacing:-.02em}
.floaters{position:relative;margin-top:36px;display:flex;gap:14px;flex-wrap:wrap}.fl{background:rgba(255,255,255,.09);backdrop-filter:blur(14px);border:1px solid rgba(255,255,255,.16);border-left:4px solid var(--c);border-radius:16px;padding:14px 18px;animation:bob 6s ease-in-out infinite}.fl b,.fl span{display:block}.fl span{opacity:.75;font-size:13px}@keyframes bob{50%{transform:translateY(-12px)}}
.login.aur .formside .card{background:rgba(255,255,255,.07);backdrop-filter:blur(26px);border:1px solid rgba(255,255,255,.18);color:#fff;box-shadow:0 30px 80px rgba(0,0,0,.45)}.login.aur .card input{background:rgba(255,255,255,.08);border-color:rgba(255,255,255,.2);color:#fff}.login.aur .card input::placeholder{color:rgba(255,255,255,.5)}.login.aur .card .mute,.login.aur .brand span{color:rgba(255,255,255,.65)}.login.aur .card a{color:#a5b4fc}.login.aur .theme{color:#fff;border-color:rgba(255,255,255,.25)}.login.aur .pw button{color:rgba(255,255,255,.7)}
.tl{color:#fff;border-color:rgba(255,255,255,.3);background:rgba(255,255,255,.07);z-index:5}
textarea{font:inherit;padding:10px 12px;border:1px solid var(--line);border-radius:10px;background:var(--card);color:var(--ink);resize:vertical}
.shell>main{min-width:0}.scroll{max-width:100%}
@media(max-width:900px){.split{grid-template-columns:1fr}.hero{display:none}}.login{min-height:100vh;display:grid;place-items:center;padding:20px}.login .card{width:380px;max-width:100%}.login input{width:100%;margin-bottom:12px}
@media(max-width:820px){.shell{grid-template-columns:1fr}aside{position:static;height:auto}main{padding:20px 14px}}
</style><div id=app></div>
<script>
const $=s=>document.querySelector(s);
const h=(t,a={},...k)=>{const e=document.createElement(t);for(const[x,v]of Object.entries(a)){if(x==='class')e.className=v;else if(x.startsWith('on'))e[x]=v;else if(v!==false&&v!=null)e.setAttribute(x,v===true?'':v)}e.append(...k.flat().filter(x=>x!=null&&x!==false));return e};
const ic=p=>{const s=h('span');s.innerHTML='<svg class=i viewBox="0 0 24 24">'+p+'</svg>';return s.firstChild};
const EYE='<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',EYEOFF='<path d="M3 3l18 18M10.6 6.1A9.6 9.6 0 0112 5c6 0 10 7 10 7a17 17 0 01-3.2 3.9M6.6 6.7C3.7 8.6 2 12 2 12s4 7 10 7a9.7 9.7 0 004.3-1"/><path d="M9.9 9.9a3 3 0 004.2 4.2"/>';
const ICONS={add:'<path d="M12 5v14M5 12h14"/>',ord:'<path d="M6 2h12l2 5H4zM4 7v13h16V7M9 12h6"/>',ana:'<path d="M4 20V10M10 20V4M16 20v-8M22 20H2"/>',prod:'<path d="M4 6h16M4 12h16M4 18h10"/>',dash:'<rect x="3" y="3" width="7" height="9" rx="1"/><rect x="14" y="3" width="7" height="5" rx="1"/><rect x="14" y="12" width="7" height="9" rx="1"/><rect x="3" y="16" width="7" height="5" rx="1"/>',stock:'<path d="M21 8l-9-5-9 5v8l9 5 9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/>',act:'<path d="M3 12h4l3-8 4 16 3-8h4"/>',rep:'<path d="M12 3v12m0 0l-4-4m4 4l4-4M4 21h16"/>',users:'<circle cx="9" cy="8" r="4"/><path d="M2 21c0-4 3-6 7-6s7 2 7 6M17 4a4 4 0 010 8M22 21c0-3-2-5-4-5.5"/>'};
const store=(k,v)=>{try{if(v===undefined)return JSON.parse(localStorage.getItem('ui:'+k));if(v===null)localStorage.removeItem('ui:'+k);else localStorage.setItem('ui:'+k,JSON.stringify(v))}catch{return null}};
let _st;addEventListener('scroll',()=>{clearTimeout(_st);_st=setTimeout(()=>store('scroll:'+(location.hash.slice(1)||'dash'),scrollY),200)});
const THEMES={light:'Light',dark:'Dark',aurora:'Aurora',sunset:'Sunset',emerald:'Emerald'};
const mq=matchMedia('(prefers-color-scheme:dark)'),getMode=()=>{try{return localStorage.getItem('theme')}catch{return null}};   // nothing saved = follow the browser
const applyTheme=()=>{const m=getMode();document.documentElement.dataset.theme=THEMES[m]?m:(mq.matches?'dark':'light')};
mq.addEventListener('change',()=>{if(!getMode())applyTheme()});applyTheme();
const PALETTE='<circle cx="12" cy="12" r="9"/><circle cx="8" cy="10.5" r="1.2"/><circle cx="12" cy="7.5" r="1.2"/><circle cx="16" cy="10.5" r="1.2"/><path d="M12 21a2 2 0 010-4h2a3 3 0 003-3"/>';
function themeBtn(cls=''){const b=h('button',{class:'theme '+cls,title:'Choose a theme','aria-haspopup':'menu'},ic(PALETTE));
  b.onclick=e=>{e.stopPropagation();document.querySelectorAll('.tmenu').forEach(x=>x.remove());const cur=getMode()||'auto';
    const m=h('div',{class:'tmenu',role:'menu'},...[['auto','Auto (your browser)'],...Object.entries(THEMES)].map(([k,l])=>h('button',{class:k===cur?'on':'',onclick:()=>{try{k==='auto'?localStorage.removeItem('theme'):localStorage.setItem('theme',k)}catch{}applyTheme();m.remove()}},h('i',{class:'sw sw-'+k}),l)));
    const r=b.getBoundingClientRect();m.style.top=Math.max(8,r.bottom+6+260>innerHeight?r.top-266:r.bottom+6)+'px';m.style.left=Math.max(8,Math.min(r.left,innerWidth-196))+'px';document.body.append(m);setTimeout(()=>addEventListener('click',()=>m.remove(),{once:true}),0)};return b}
const toast=(msg,kind='ok')=>{let c=$('#toasts');if(!c){c=h('div',{id:'toasts'});document.body.append(c)}const t=h('div',{class:'toast '+kind,role:'status'},msg);c.append(t);setTimeout(()=>{t.classList.add('out');setTimeout(()=>t.remove(),320)},kind==='err'?6500:3400)};
function drawer({title,sub,fields,save='Save',onSave}){
  const ov=h('div',{class:'ov'}),pn=h('aside',{class:'drw',role:'dialog','aria-modal':'true','aria-label':title}),err=h('p',{class:'err'}),ins={};
  const esc=e=>{if(e.key==='Escape')close()},close=()=>{pn.classList.add('out');ov.classList.add('out');setTimeout(()=>ov.remove(),260);removeEventListener('keydown',esc)};addEventListener('keydown',esc);
  const body=fields.map(f=>{
    if(f.type==='checks'){const bx=f.options.map(([k,l])=>{const c=h('input',{type:'checkbox',checked:(f.value||[]).includes(k)});c.dataset.k=k;return h('label',{style:'display:flex;gap:10px;padding:7px 0;cursor:pointer'},c,l)}),w=h('div',{class:'fld'},h('span',{},f.label),...bx);Object.defineProperty(w,'value',{get:()=>bx.map(x=>x.firstChild).filter(c=>c.checked).map(c=>c.dataset.k)});ins[f.key]=w;return w}
    if(f.type==='file'){const inp=h('input',{type:'file',accept:'image/*'}),pv=h('div',{class:'mute',style:'margin-top:8px'},f.hint||''),w=h('label',{class:'fld'},h('span',{},f.label),inp,pv);let url='';
      inp.onchange=async()=>{const fl=inp.files[0];if(!fl)return;pv.textContent='Preparing…';try{url=await shrink(fl);pv.replaceChildren(h('img',{src:url,style:'width:100%;height:130px;object-fit:cover;border-radius:12px'}))}catch{pv.textContent='That file could not be read as a picture'}};
      Object.defineProperty(w,'value',{get:()=>url});ins[f.key]=w;return w}
    const i=f.type==='select'?h('select',{},...f.options.map(o=>h('option',{value:o},o))):h('input',{type:f.type||'text',placeholder:f.placeholder||'',list:f.list?'dl-'+f.key:null,autocomplete:'off'});
    i.value=f.value??'';ins[f.key]=i;return h('label',{class:'fld'},h('span',{},f.label),i,f.list?h('datalist',{id:'dl-'+f.key},...f.list.map(o=>h('option',{value:o}))):null,f.hint?h('small',{},f.hint):null)});
  const ok=h('button',{class:'btn'},save),submit=async()=>{err.textContent='';ok.disabled=true;const v={};for(const k in ins)v[k]=ins[k].value;try{await onSave(v);close()}catch(e){err.textContent=e.message;ok.disabled=false}};
  ok.onclick=submit;pn.onkeydown=e=>{if(e.key==='Enter'&&e.target.tagName==='INPUT')submit()};
  pn.append(h('div',{class:'drw-h'},h('div',{},h('h2',{},title),sub?h('p',{class:'mute',style:'margin:4px 0 0'},sub):null),h('button',{class:'theme','aria-label':'Close',onclick:close},'✕')),h('div',{class:'drw-b'},...body,err),h('div',{class:'drw-f'},h('button',{class:'btn ghost',onclick:close},'Cancel'),ok));
  ov.onclick=e=>{if(e.target===ov)close()};ov.append(pn);document.body.append(ov);setTimeout(()=>Object.values(ins)[0]&&Object.values(ins)[0].focus(),80)}
function confirmBox({title,body,ok='Confirm',danger}){return new Promise(res=>{
  const ov=h('div',{class:'ov mid'}),k=e=>{if(e.key==='Escape')done(false);if(e.key==='Enter')done(true)},done=v=>{ov.classList.add('out');setTimeout(()=>ov.remove(),220);removeEventListener('keydown',k);res(v)};addEventListener('keydown',k);
  ov.onclick=e=>{if(e.target===ov)done(false)};
  ov.append(h('div',{class:'dlg',role:'alertdialog','aria-label':title},h('h2',{},title),h('p',{class:'mute'},body),h('div',{class:'drw-f',style:'padding:12px 0 0;border:0'},h('button',{class:'btn ghost',onclick:()=>done(false)},'Cancel'),h('button',{class:'btn '+(danger?'red':'green'),onclick:()=>done(true)},ok))));document.body.append(ov)})}
const PAL=['#0b63c9','#12b886','#b7791f','#7a5af8','#c43d2e','#0ea5e9','#e879f9','#64748b'];
const sv=(t,a={},...k)=>{const e=document.createElementNS('http://www.w3.org/2000/svg',t);for(const[x,v]of Object.entries(a))e.setAttribute(x,v);e.append(...k.filter(x=>x!=null));return e};
const cut=(s,n)=>s.length>n?s.slice(0,n-1)+'…':s;
function hbars(items,u=''){const max=Math.max(...items.map(i=>i.v),1),W=760,rh=34,H=items.length*rh+6;
  return sv('svg',{viewBox:`0 0 ${W} ${H}`,class:'chart',role:'img'},...items.flatMap((it,i)=>{const w=it.v?Math.max(it.v/max*(W-300),4):0,y=i*rh+4;
    return [sv('text',{x:0,y:y+16,class:'ct'},cut(it.l,24)),sv('rect',{x:190,y,width:W-300,height:22,rx:6,class:'ctrack'}),
      sv('rect',{x:190,y,width:w,height:22,rx:6,fill:PAL[i%PAL.length],class:'cbar',style:`--d:${i*60}ms`},sv('title',{},`${it.l}: ${fmt(it.v)}${u}`)),sv('text',{x:190+w+8,y:y+16,class:'cv'},fmt(it.v)+u)]}))}
function column(items,u=''){const max=Math.max(...items.map(i=>i.v),1),W=Math.max(560,items.length*90),bw=46,gap=(W-items.length*bw)/(items.length+1);
  return h('div',{class:'scroll'},sv('svg',{viewBox:`0 0 ${W} 250`,class:'chart',role:'img'},...[0,.5,1].map(f=>sv('line',{x1:0,x2:W,y1:200-f*170,y2:200-f*170,class:'grid'})),
    ...items.flatMap((it,i)=>{const hh=it.v/max*170,x=gap+i*(bw+gap);return [sv('rect',{x,y:200-hh,width:bw,height:it.v?Math.max(hh,3):0,rx:8,fill:PAL[i%PAL.length],class:'ccol',style:`--d:${i*60}ms`},sv('title',{},`${it.l}: ${fmt(it.v)}${u}`)),
      sv('text',{x:x+bw/2,y:Math.max(200-hh-6,12),'text-anchor':'middle',class:'cv'},fmt(it.v)+u),sv('text',{x:x+bw/2,y:222,'text-anchor':'middle',class:'ct'},cut(it.l,13))]})))}
function donut(items){const live=items.filter(i=>i.v>0),tot=live.reduce((a,i)=>a+i.v,0)||1,R=70,C=2*Math.PI*R;let off=0;
  const segs=live.map((it,i)=>{const len=it.v/tot*C,c=sv('circle',{cx:100,cy:100,r:R,fill:'none',stroke:PAL[i%PAL.length],'stroke-width':28,'stroke-dasharray':`${len} ${C-len}`,'stroke-dashoffset':-off,class:'cseg',style:`--C:${C};--d:${i*90}ms`},sv('title',{},`${it.l}: ${fmt(it.v)} (${Math.round(it.v/tot*100)}%)`));off+=len;return c});
  return h('div',{class:'row',style:'align-items:center;gap:34px'},sv('svg',{viewBox:'0 0 200 200',width:230,height:230,class:'chart',role:'img'},sv('g',{transform:'rotate(-90 100 100)'},...segs),sv('text',{x:100,y:104,'text-anchor':'middle',class:'cbig'},fmt(tot)),sv('text',{x:100,y:124,'text-anchor':'middle',class:'ct'},'total')),
    h('div',{},...live.map((it,i)=>h('div',{style:'margin:7px 0;display:flex;gap:9px;align-items:center'},h('span',{style:`width:12px;height:12px;border-radius:4px;background:${PAL[i%PAL.length]}`}),it.l+': ',h('b',{},fmt(it.v)),h('span',{class:'mute'},` (${Math.round(it.v/tot*100)}%)`)))))}
function chartCard(s,cat){
  const byCat={};cat.forEach(r=>{const c=byCat[r.main]??={n:0,out:0};c.n+=r.n;c.out+=r.out});const all=['bar','column','donut'],ld=s.stores.filter(r=>r.loaded);
  const sets={'Out of stock by store':{types:all,items:ld.map(r=>({l:r.store,v:r.out_now}))},
    'Out of stock by category':{types:all,items:Object.entries(byCat).filter(([k,v])=>v.n).map(([k,v])=>({l:k,v:v.out}))},
    'Stock health by store (%)':{types:['bar','column'],unit:'%',items:ld.map(r=>({l:r.store,v:r.total?Math.round((r.total-r.out_now)/r.total*100):0}))},
    'Stocked out today by store':{types:all,items:s.stores.map(r=>({l:r.store,v:r.out_today}))}};
  let ds=store('chart:ds');if(!sets[ds])ds=Object.keys(sets)[0];let ty=store('chart:ty')||'bar';
  const body=h('div'),sel=h('select',{'aria-label':'Chart data'},...Object.keys(sets).map(k=>h('option',{value:k},k))),seg=h('div',{class:'seg'});
  const draw=()=>{const d=sets[ds];if(!d.types.includes(ty))ty=d.types[0];store('chart:ds',ds);store('chart:ty',ty);sel.value=ds;
    seg.replaceChildren(...d.types.map(t=>h('button',{class:t===ty?'on':'',onclick:()=>{ty=t;draw()}},{bar:'Bars',column:'Columns',donut:'Donut'}[t])));
    body.replaceChildren(d.items.some(i=>i.v>0)||d.unit?(ty==='donut'?donut(d.items):ty==='column'?column(d.items,d.unit):hbars(d.items,d.unit)):h('p',{class:'mute'},'Nothing to show for this chart yet.'))};
  sel.onchange=()=>{ds=sel.value;draw()};draw();
  return h('div',{class:'card'},h('div',{class:'row',style:'margin-bottom:12px'},h('h2',{class:'grow',style:'margin:0'},'Charts'),sel,seg),body)}
let me=null;
async function api(u,b){const r=await fetch(u,b===undefined?{}:{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b)});const j=await r.json().catch(()=>({}));
  if(r.status===401&&j.error==='login'&&me){me=null;boot();throw Error('Please sign in again')}if(!r.ok)throw Error(j.error||('Error '+r.status));return j}
const fmt=n=>n==null?'-':Number(n).toLocaleString();
const busy=(on,root=document)=>root.querySelectorAll('button').forEach(b=>b.disabled=on);

async function boot(){
  let j;try{j=await api('/api/me')}catch{j={error:'login'}}
  if(j.setup)return loginView(true);if(j.error)return loginView(false);
  me=j;shell();go(location.hash.slice(1)||'dash');
}
let timer;
function loginView(setup){
  clearInterval(timer);
  const box=h('div',{class:'card'}),msg=h('p',{class:'err'});
  const brand=h('div',{class:'brand'},h('div',{class:'logo'},ic(ICONS.stock)),h('div',{},h('b',{},'Stock Control'),h('span',{},'OnBuy multi-store')));
  const render=(...k)=>{clearInterval(timer);msg.textContent='';box.replaceChildren(brand,...k.filter(Boolean))};
  const inp=(ph,type='text',ac)=>{if(type!=='password')return h('input',{placeholder:ph,type,autocomplete:ac});
    const i=h('input',{placeholder:ph,type,autocomplete:ac}),b=h('button',{type:'button',title:'Show or hide password','aria-label':'Show or hide password'},ic(EYE)),w=h('div',{class:'pw'},i,b);
    b.onclick=()=>{const s=i.type==='password';i.type=s?'text':'password';b.replaceChildren(ic(s?EYEOFF:EYE))};
    Object.defineProperty(w,'value',{get:()=>i.value});w.focus=()=>i.focus();return w};
  const btn=(t,f,cls='btn')=>{const x=h('button',{class:cls,style:'width:100%;margin-bottom:10px'},t);x.onclick=async()=>{x.disabled=true;try{await f()}catch(e){msg.textContent=e.message}x.disabled=false};return x};
  const link=(t,f)=>h('a',{href:'#',onclick:e=>{e.preventDefault();f()}},t);
  function signin(note){
    const u=inp('Username','text','username'),p=inp('Password','password','current-password');
    const go=btn('Sign in',async()=>{await api('/api/login',{username:u.value,password:p.value});boot()});p.onkeydown=e=>{if(e.key==='Enter')go.click()};
    render(h('h2',{},'Sign in'),note?h('p',{style:'color:var(--green)'},note):null,u,p,msg,go,h('p',{},link('Forgot password?',forgot)));u.focus()}
  function first(){
    const u=inp('Username','text','username'),e=inp('Email address','email','email'),p=inp('Choose a password (8+ characters)','password','new-password'),k=inp('Setup key (from your hosting settings)','password');
    render(h('h2',{},'Create the first admin account'),u,e,p,k,h('p',{class:'mute'},'Running on your own computer? Leave the setup key empty.'),msg,
      btn('Create admin',async()=>{await api('/api/setup',{username:u.value,email:e.value,password:p.value,setup_key:k.value});await api('/api/login',{username:u.value,password:p.value});boot()}))}
  function forgot(){
    const e=inp('Your email address','email','email');e.onkeydown=ev=>{if(ev.key==='Enter')go.click()};
    const go=btn('Send code',async()=>{await api('/api/forgot',{email:e.value});code(e.value.trim().toLowerCase())});
    render(h('h2',{},'Forgot password'),h('p',{class:'mute'},'We will email you a 6-digit code.'),e,msg,go,h('p',{},link('Back to sign in',()=>signin())));e.focus()}
  function code(email){
    let left=60;const t=h('b',{},'60'),c=inp('6-digit code','text','one-time-code');c.maxLength=6;c.inputMode='numeric';
    const ok=btn('Verify code',async()=>{const r=await api('/api/verify',{email,code:c.value});newpw(email,r.token)});
    const again=btn('Send a new code',async()=>{await api('/api/forgot',{email});code(email)},'btn ghost');again.hidden=true;
    const info=h('p',{class:'mute'},'Enter the code within ',t,' seconds');c.onkeydown=ev=>{if(ev.key==='Enter')ok.click()};
    render(h('h2',{},'Check your email'),h('p',{class:'mute'},'If an account uses '+email+', a code was sent to it.'),c,info,msg,ok,again);c.focus();
    timer=setInterval(()=>{left--;t.textContent=Math.max(left,0);if(left<=0){clearInterval(timer);ok.disabled=true;info.textContent='The code has expired.';again.hidden=false}},1000)}
  function newpw(email,token){
    const a=inp('New password (8+ characters)','password','new-password'),b=inp('Repeat the new password','password','new-password');
    render(h('h2',{},'Choose a new password'),a,b,msg,btn('Save password',async()=>{if(a.value!==b.value)throw Error('The passwords do not match');await api('/api/reset',{email,token,password:a.value});signin('Password changed. Please sign in.')}))}
  $('#app').replaceChildren(h('div',{class:'login split aur'},h('div',{class:'blob b1'}),h('div',{class:'blob b2'}),h('div',{class:'blob b3'}),
    h('div',{class:'hero'},h('div',{class:'pill'},'● Live across all your stores'),h('h1',{},'Stock. Orders.',h('br'),'Insight.'),h('p',{},'One calm workspace for every OnBuy store. Search any product, change stock everywhere in one click, and see what sells.'),
      h('div',{class:'floaters'},...[['Shaggy Rug','92% in stock','#12b886'],['Pillowcases','Running low','#f59f00'],['Today','Orders flowing in','#a78bfa']].map(([a,b,c],i)=>h('div',{class:'fl',style:`--c:${c};animation-delay:${-i*2}s`},h('b',{},a),h('span',{},b))))),
    h('div',{class:'formside'},box)),themeBtn('tl'));setup?first():signin()}
const ADMIN=['stores','users'];
const VIEWS={dash:['Dashboard','dash',dash],analytics:['Analytics','ana',analyticsView],orders:['Orders','ord',ordersView],prod:['Products','prod',prodView],stock:['Stock update','stock',stockView],create:['Create listing','add',createView],act:['Activity','act',actView],rep:['Reports','rep',repView],stores:['Stores','stock',storesView],users:['Users','users',usersView]};
function shell(){
  const nav=h('nav',{});for(const[k,[t,i]]of Object.entries(VIEWS)){if(!me.pages.includes(k))continue;nav.append(h('a',{'data-k':k,onclick:()=>go(k)},ic(ICONS[i]),t))}
  $('#app').replaceChildren(h('div',{class:'shell'},h('aside',{},h('div',{class:'brand'},h('div',{class:'logo'},ic(ICONS.stock)),h('div',{},h('b',{},'Stock Control'),h('span',{},'OnBuy · '+me.stores.length+' stores'))),nav,
    h('div',{class:'who'},h('div',{class:'row'},h('div',{class:'grow',style:'cursor:pointer',title:'Your profile and page access',onclick:profile},h('b',{},me.user),h('span',{},me.role)),themeBtn()),h('a',{href:'#',onclick:async e=>{e.preventDefault();await api('/api/logout',{});me=null;boot()}},'Sign out'))),h('main',{id:'main'})))}
async function go(k){if(!VIEWS[k]||!me.pages.includes(k))k=me.pages[0]||'dash';location.hash=k;
  document.querySelectorAll('nav a').forEach(a=>a.classList.toggle('on',a.dataset.k===k));
  const m=$('#main');m.replaceChildren(h('p',{class:'mute'},'Loading…'));
  try{m.replaceChildren(await VIEWS[k][2]());setTimeout(()=>scrollTo(0,store('scroll:'+k)||0),300)}catch(e){m.replaceChildren(h('p',{class:'err'},e.message))}}

const countUp=(e,v)=>{v=Number(v)||0;const t0=performance.now();const f=t=>{const k=Math.min((t-t0)/900,1);e.textContent=fmt(Math.round(v*(1-Math.pow(1-k,3))));if(k<1)requestAnimationFrame(f)};requestAnimationFrame(f)};
const kpi=(l,v,c)=>{const b=h('b',{},'0');countUp(b,v);return h('div',{class:'kpi',style:'--c:'+c},h('small',{},l),b)};
const actTable=rows=>h('div',{class:'scroll'},h('table',{},h('tr',{},...['Time','User','Store','SKU','Old','New','Action','Status'].map((t,i)=>h('th',{class:i>3&&i<6?'n':''},t))),
  ...rows.map(r=>h('tr',{},h('td',{},r.ts),h('td',{},r.user),h('td',{},r.store),h('td',{class:'mono'},r.sku),h('td',{class:'n'},fmt(r.old_stock)),h('td',{class:'n'},fmt(r.new_stock)),
  h('td',{},h('span',{class:'badge '+r.action},r.action==='out'?'Stock out':'Stock in')),h('td',{},h('span',{class:'badge '+(r.status==='ok'?'in':'failed'),title:r.note||''},r.status==='ok'?'Done':'Failed')))),
  rows.length?null:h('tr',{},h('td',{colspan:8,class:'mute'},'No activity yet'))));

async function dash(){
  const[s,a,cat]=await Promise.all([api('/api/stats'),api('/api/activity?days=1&limit=10'),api('/api/catalog')]);const t=s.totals;
  const hr=new Date().getHours(),pct=t.total?Math.round((t.total-t.out_now)/t.total*100):0;
  const bar=p=>h('div',{class:'bar'},h('i',{style:'width:'+p+'%'}));
  const rows=s.stores.map(r=>h('tr',{},h('td',{},h('b',{},r.store)),
    r.loaded?[h('td',{class:'n'},fmt(r.total)),h('td',{class:'n'},fmt(r.out_now)),h('td',{class:'n'},fmt(r.out_today)),h('td',{class:'n'},fmt(r.in_today)),h('td',{},bar(r.total?Math.round((r.total-r.out_now)/r.total*100):0))]
      :[h('td',{colspan:5,class:'mute'},'Product list not loaded. An admin can add it on the Stores page.')]));
  return h('div',{},h('div',{class:'top'},h('div',{},h('h1',{},(hr<12?'Good morning, ':hr<18?'Good afternoon, ':'Good evening, ')+me.user),h('div',{class:'mute'},"Here's what's happening with your stock today")),
    h('div',{class:'mute'},new Date().toLocaleDateString(undefined,{weekday:'long',day:'numeric',month:'long'}))),
    h('div',{class:'kpis'},kpi('Total variations',t.total,'#0b63c9'),kpi('Out of stock now',t.out_now,'#c43d2e'),kpi('Stocked out today',t.out_today,'#b7791f'),kpi('Stocked in today',t.in_today,'#12805c')),
    h('div',{class:'card'},h('div',{class:'row'},h('div',{class:'grow'},h('b',{},'Stock health'),h('div',{class:'mute'},fmt(t.total-t.out_now)+' of '+fmt(t.total)+' variations in stock')),h('div',{style:'width:260px'},bar(pct)),h('b',{style:'color:var(--blue);font-size:22px'},pct+'%'))),
    chartCard(s,cat),h('div',{class:'card'},h('h2',{},'Stores'),h('div',{class:'scroll'},h('table',{},h('tr',{},h('th',{},'Store'),...['Variations','Out now','Out today','In today'].map(x=>h('th',{class:'n'},x)),h('th',{},'In stock')),rows))),
    h('div',{class:'card'},h('h2',{},'Today’s activity'),actTable(a)),
    h('p',{class:'mute'},'Counts use each store’s saved product list. Sales on OnBuy change stock after the list was saved, so refresh a store on the Stores page now and then.'))}

function stockView(){
  const sku=h('input',{class:'grow',placeholder:'Type a product like PVCC_18x18_Teal, or any part of a SKU'}),qty=h('input',{type:'number',min:'1',value:'10',style:'width:90px'}),
    res=h('div'),box=h('div'),sum=h('div');
  sku.value=store('q')||'';qty.value=store('qty')||qty.value;qty.oninput=()=>store('qty',qty.value);sku.oninput=()=>store('q',sku.value);
  const vis=c=>{const l=c.closest('.item');return !l||!l.hidden};
  const saveSel=()=>{const s={};res.querySelectorAll('label.item input[type=checkbox]').forEach(c=>s[c.dataset.store+'|'+c.dataset.sku]=c.checked);store('sel',s)};
  const restoreSel=()=>{const s=store('sel')||{};res.querySelectorAll('label.item input[type=checkbox]').forEach(c=>{const k=c.dataset.store+'|'+c.dataset.sku;if(k in s)c.checked=s[k];c.onchange=saveSel})};
  function addFilter(d){
    const all=d.stores.flatMap(s=>s.items);if(all.length<2)return;
    const sv=store('flt')||{},F={q:sv.q||'',sizes:new Set(sv.sizes||[]),cols:new Set(sv.cols||[]),oos:!!sv.oos};
    const count=k=>{const m={};all.forEach(i=>{if(i[k])m[i[k]]=(m[i[k]]||0)+1});return Object.entries(m).sort((a,b)=>a[0].localeCompare(b[0],undefined,{numeric:true}))};
    const sizes=count('size'),cols=count('colour'),note=h('span',{class:'mute'}),q=h('input',{placeholder:'Type to narrow down, e.g. teal or 18x18 (like Ctrl+F)',class:'grow',value:F.q}),sizeBox=h('div',{class:'chips'}),colBox=h('div',{class:'chips'});
    const apply=()=>{const w=F.q.toLowerCase().split(/\s+/).filter(Boolean);let shown=0;
      res.querySelectorAll('label.item').forEach(l=>{const ok=w.every(x=>l.dataset.text.includes(x))&&(!F.sizes.size||F.sizes.has(l.dataset.size))&&(!F.cols.size||F.cols.has(l.dataset.colour))&&(!F.oos||l.dataset.stock==='0');l.hidden=!ok;if(ok)shown++});
      res.querySelectorAll('.store-card').forEach(c=>{const n=c.querySelectorAll('label.item:not([hidden])').length,t=c.querySelectorAll('label.item').length;if(t)c.querySelector('.cnt').textContent=n+' of '+t+' shown'});
      note.textContent='Showing '+shown+' of '+all.length;store('flt',{q:F.q,sizes:[...F.sizes],cols:[...F.cols],oos:F.oos});
      const chip=(set,box,list)=>box.replaceChildren(...list.map(([v,n])=>h('button',{class:'chip'+(set.has(v)?' on':''),onclick:()=>{set.has(v)?set.delete(v):set.add(v);apply()}},v,h('span',{},n))))
      chip(F.sizes,sizeBox,sizes);chip(F.cols,colBox,cols)};
    q.oninput=()=>{F.q=q.value;apply()};
    const swin=h('input',{type:'checkbox',checked:F.oos}),swEl=h('label',{class:'switch',title:'Show only listings that are out of stock'},swin,h('i'),'Out of stock only');swin.onchange=()=>{F.oos=swin.checked;apply()};
    const clear=h('button',{class:'btn ghost',onclick:()=>{F.q='';q.value='';F.sizes.clear();F.cols.clear();F.oos=false;swin.checked=false;apply()}},'Clear');
    const bar=h('div',{class:'card'},h('div',{class:'row'},h('b',{},'Narrow down'),q,swEl,clear,note),sizes.length?h('div',{class:'mute',style:'margin-top:10px'},'Size'):null,sizes.length?sizeBox:null,cols.length?h('div',{class:'mute',style:'margin-top:4px'},'Colour'):null,cols.length?colBox:null);
    const first=res.querySelector('.store-card');first?res.insertBefore(bar,first):res.append(bar);apply()}
  async function run(fresh){store('q',sku.value);if(store('qterm')!==sku.value){store('sel',{});store('flt',null);store('qterm',sku.value)}busy(true);res.replaceChildren(h('p',{class:'mute'},fresh?'Downloading products from OnBuy… this can take a while.':'Searching…'));
    try{const d=await api('/api/search',{sku:sku.value,fresh});res.replaceChildren(...(d.understood?[h('div',{class:'card',style:'padding:12px 20px'},h('b',{},'Understood as: '),'Product '+d.understood.product+' · '+d.understood.size+' · '+d.understood.colour)]:[]),...d.stores.map(card));addFilter(d);restoreSel()}catch(e){res.replaceChildren(h('p',{class:'err'},e.message))}busy(false)}
  function card(s){
    if(s.error)return h('div',{class:'card'},h('h2',{},s.store),h('p',{class:'err'},'Could not load: '+s.error));
    const cbs=[];const rows=s.items.map(i=>{const cb=h('input',{type:'checkbox',checked:!i.extra});cb.dataset.store=s.store;cb.dataset.sku=i.sku;cbs.push(cb);
      return h('label',{class:'item','data-size':i.size||'','data-colour':i.colour||'','data-stock':String(i.stock),'data-text':[i.sku,i.name,i.colour,i.size].join(' ').toLowerCase()},cb,i.image?h('img',{class:'thumb',src:i.image,loading:'lazy',alt:''}):h('div',{class:'thumb'},(i.sku||'?')[0]),
        h('div',{class:'grow'},h('div',{class:'mono'},i.sku),h('div',{class:'mute'},i.name)),i.extra?h('span',{class:'badge'},'in a combined pack · not ticked'):null,h('span',{class:'badge '+(i.stock===0?'out':'in')},i.stock===0?'Out':'Stock '+fmt(i.stock)))});
    return h('div',{class:'card store-card'},h('div',{class:'row',style:'margin-bottom:6px'},h('h2',{class:'grow',style:'margin:0'},s.store+' · ',h('span',{class:'cnt'},s.items.length+' found')),h('span',{class:'mute'},'of '+fmt(s.total)+' SKUs · list from '+s.loaded),
      s.items.length?h('button',{class:'btn ghost',onclick:()=>{const vs=cbs.filter(vis),all=vs.every(c=>c.checked);vs.forEach(c=>c.checked=!all);saveSel()}},'Select / clear'):null),rows.length?rows:h('p',{class:'mute'},'No matching SKU'))}
  async function set(stock){
    const picked={};res.querySelectorAll('label.item input[type=checkbox]:checked').forEach(c=>{if(vis(c))(picked[c.dataset.store]??=[]).push(c.dataset.sku)});
    const n=Object.values(picked).flat().length;if(!n)return toast('Search for a SKU and tick at least one variation.','err');
    if(!Number.isInteger(stock)||stock<0)return toast('Enter a valid stock level.','err');const ns=Object.keys(picked).length;if(!await confirmBox({title:stock===0?'Stock out':'Set stock level',body:`This sets ${n} listing${n>1?'s':''} to ${stock} in ${ns} store${ns>1?'s':''}.`,ok:stock===0?'Stock out':'Set stock',danger:stock===0}))return;
    busy(true);try{const d=await api('/api/update',{stock,picked});toast('Updated '+d.reduce((a,r)=>a+r.sent,0)+' listings'+(d.some(r=>r.failed)?'. Some failed, see below.':''),d.some(r=>r.failed)?'err':'ok');
      sum.replaceChildren(h('div',{class:'card'},h('h2',{},'Result'),...d.map(r=>h('p',{class:r.error||r.failed?'err':''},r.store+': '+(r.error?'failed, '+r.error:`${r.sent} updated`+(r.failed?`, ${r.failed} failed (${r.note})`:'')))))); busy(false);await run(false)}
    catch(e){toast('Update failed: '+e.message+'. Search again to check stock.','err');busy(false)}}
  sku.onkeydown=e=>{if(e.key==='Enter')run(false)};
  if(window.pendingQ){sku.value=window.pendingQ;window.pendingQ='';store('q',sku.value);setTimeout(()=>run(false),50)}else if(sku.value.trim())setTimeout(()=>run(false),50)
  return h('div',{},h('div',{class:'top'},h('div',{},h('h1',{},'Stock update'),h('div',{class:'mute'},'Search once, tick the variations, then fill or empty them in every store'))),
    h('div',{class:'card bulk'},h('div',{class:'row'},sku,h('button',{class:'btn',onclick:()=>run(false)},'Search all stores'),h('button',{class:'btn ghost',onclick:()=>{res.querySelectorAll('label.item input[type=checkbox]').forEach(c=>{if(vis(c))c.checked=true});saveSel()}},'Select all'),h('button',{class:'btn ghost',onclick:()=>{res.querySelectorAll('label.item input[type=checkbox]').forEach(c=>{if(vis(c))c.checked=false});saveSel()}},'Deselect all')),
      h('div',{class:'row',style:'margin-top:12px'},h('span',{},'Quantity'),qty,h('button',{class:'btn green',onclick:()=>set(Number(qty.value))},'Stock in (set level)'),h('button',{class:'btn red',onclick:()=>set(0)},'Stock out (set 0)'))),sum,res)}

async function actView(){
  const st=h('select',{},h('option',{value:''},'All stores'),...me.stores.map(s=>h('option',{},s))),dy=h('select',{},...[[1,'Today'],[7,'Last 7 days'],[30,'Last 30 days'],[0,'All time']].map(([v,t])=>h('option',{value:v},t))),out=h('div');
  dy.value=7;const load=async()=>out.replaceChildren(actTable(await api(`/api/activity?days=${dy.value}&store=${encodeURIComponent(st.value)}`)));
  st.onchange=dy.onchange=load;await load();
  return h('div',{},h('div',{class:'top'},h('div',{},h('h1',{},'Activity'),h('div',{class:'mute'},'Every stock in and stock out, with who did it and when'))),h('div',{class:'card'},h('div',{class:'row',style:'margin-bottom:12px'},st,dy),out))}

function repView(){
  const dy=h('select',{},...[[1,'Today'],[7,'Last 7 days'],[30,'Last 30 days'],[0,'All time']].map(([v,t])=>h('option',{value:v},t))),a=h('a',{class:'btn'},'Download CSV');dy.value=30;
  const link=()=>a.href='/report/activity?days='+dy.value;dy.onchange=link;link();
  const one=(t,d,l)=>h('div',{class:'card'},h('h2',{},t),h('p',{class:'mute'},d),l);
  return h('div',{},h('div',{class:'top'},h('div',{},h('h1',{},'Reports'),h('div',{class:'mute'},'CSV files that open in Excel'))),
    one('Activity log','Every stock in and out: time, user, store, SKU, old and new stock.',h('div',{class:'row'},dy,a)),
    one('Current stock','All variations in all stores with their saved stock.',h('a',{class:'btn',href:'/report/stock'},'Download CSV')),
    one('Out of stock now','Only variations with zero stock.',h('a',{class:'btn',href:'/report/out_of_stock'},'Download CSV')))}

async function usersView(){
  const list=await api('/api/users'),u=h('input',{placeholder:'Username'}),em=h('input',{type:'email',placeholder:'Email address'}),p=h('input',{type:'password',placeholder:'Password (8+ characters)'}),r=h('select',{},h('option',{value:'staff'},'Staff'),h('option',{value:'admin'},'Admin'));
  const act=async(name,b)=>{try{await api('/api/users/'+encodeURIComponent(name),b);go('users')}catch(e){toast(e.message,'err')}};
  return h('div',{},h('div',{class:'top'},h('div',{},h('h1',{},'Users'),h('div',{class:'mute'},'Each person signs in with their own password'))),
    h('div',{class:'card'},h('h2',{},'Add a user'),h('div',{class:'row'},u,em,p,r,h('button',{class:'btn',onclick:async()=>{try{await api('/api/users',{username:u.value,email:em.value,password:p.value,role:r.value});go('users')}catch(e){toast(e.message,'err')}}},'Add user'))),
    h('div',{class:'card scroll'},h('table',{},h('tr',{},...['User','Email','Role','Status','Created',''].map(t=>h('th',{},t))),...list.map(x=>h('tr',{},h('td',{},h('b',{},x.username)),h('td',{},x.email),h('td',{},x.role),
      h('td',{},h('span',{class:'badge '+(x.active?'in':'out')},x.active?'Active':'Disabled')),h('td',{class:'mute'},x.created),
      h('td',{},h('div',{class:'row'},x.role==='admin'?null:h('button',{class:'btn ghost',onclick:()=>drawer({title:'Page access',sub:x.username,fields:[{key:'pages',label:'Pages this person can open',type:'checks',options:ALLP,value:x.pages}],onSave:async v=>{await api('/api/users/'+encodeURIComponent(x.username),{pages:v.pages});toast('Page access saved');go('users')}})},'Pages'),h('button',{class:'btn ghost',onclick:()=>drawer({title:'Edit email',sub:x.username,fields:[{key:'email',label:'Email address',type:'email',value:x.email||''}],onSave:async v=>{await api('/api/users/'+encodeURIComponent(x.username),{email:v.email});toast('Email saved');go('users')}})},'Edit email'),h('button',{class:'btn ghost',onclick:()=>drawer({title:'Reset password',sub:x.username,fields:[{key:'password',label:'New password',type:'password',hint:'At least 8 characters'}],save:'Change password',onSave:async v=>{await api('/api/users/'+encodeURIComponent(x.username),{password:v.password});toast('Password changed for '+x.username);go('users')}})},'Reset password'),
        x.username===me.user?null:h('button',{class:'btn ghost',onclick:()=>act(x.username,{active:!x.active})},x.active?'Disable':'Enable'))))))))}
async function prodView(){
  const all=await api('/api/catalog'),rows=all.filter(r=>!r.hidden&&!r.into),retired=all.filter(r=>r.hidden&&!r.into),panel=h('div'),tree={};rows.forEach(r=>((tree[r.main]??={})[r.sub]??=[]).push(r));
  const pct=r=>r.n?Math.round((r.n-r.out)/r.n*100):null,col=p=>p>=70?'var(--green)':p>=40?'var(--amber)':'var(--red)',admin=me.role==='admin';
  async function open(r){store('prod',r.code);panel.replaceChildren(h('p',{class:'mute'},'Loading…'));
    const g=await api('/api/grid?code='+encodeURIComponent(r.code)),m={};g.cells.forEach(x=>m[x.size+'|'+x.key]=x);let i=0;
    const opt=async(kind,val,mode)=>{try{await api('/api/prodopt',{code:r.code,kind,val,mode});open(r)}catch(e){toast(e.message,'err')}};
    const chip=(kind,val)=>h('span',{class:'badge',style:'display:inline-flex;gap:6px;align-items:center;margin:3px'},val,admin?h('a',{href:'#',title:'Remove',onclick:e=>{e.preventDefault();opt(kind,val,'remove')}},'✕'):null);
    const addBox=(kind,ph)=>{const x=h('input',{placeholder:ph,style:'width:150px;padding:6px 10px'}),b=h('button',{class:'btn ghost',style:'padding:6px 12px',onclick:()=>x.value.trim()&&opt(kind,x.value.trim(),'add')},'Add');x.onkeydown=e=>{if(e.key==='Enter')b.click()};return h('span',{class:'row',style:'display:inline-flex;margin-left:8px'},x,b)};
    const gone=(kind,a)=>a.length?h('div',{class:'mute',style:'margin-top:4px'},'Removed (click to bring back): ',...a.map(v=>h('a',{href:'#',style:'margin-right:10px',onclick:e=>{e.preventDefault();opt(kind,v,'reset')}},v))):null;
    const cell=(s,c,k)=>{const x=m[s+'|'+c.key];if(!x)return h('td',{},h('div',{class:'hm',style:'--c:var(--line);color:var(--mute);cursor:default',title:'No listing for '+s+' '+c.label},'–'));const p=Math.round((x.n-x.out)/x.n*100);
      return h('td',{},h('div',{class:'hm',style:`--c:${p>=70?'#12805c':p>=40?'#b7791f':'#c43d2e'};animation-delay:${k*14}ms`,title:`${r.name||r.code} · ${s} · ${c.label}\n${x.out} of ${x.n} out of stock. Click to open.`,onclick:()=>{window.pendingQ=[r.code,s,c.label].join(' ');go('stock')}},x.out?x.out+'/'+x.n:'✓'))};
    panel.replaceChildren(h('div',{class:'card'},h('div',{class:'row'},h('h2',{class:'grow',style:'margin:0'},(r.name||r.code)+' · sizes and colours'),h('button',{class:'btn',onclick:()=>{window.pendingQ=r.code;go('stock')}},'Open all in Stock update'),h('button',{class:'btn ghost',onclick:()=>{store('prod',null);panel.replaceChildren()}},'Close')),
      r.merged&&r.merged.length?h('div',{style:'margin:6px 0'},h('b',{},'Merged codes: '),...r.merged.map(c=>h('span',{class:'badge',style:'display:inline-flex;gap:6px;margin:3px'},c,admin?h('a',{href:'#',title:'Split back out',onclick:e=>{e.preventDefault();unmergeDlg(c)}},'✕'):null))):null,
      h('p',{class:'mute'},'Green: in stock. Red: mostly out. Grey dash: no listing yet. Click a square to open exactly that size and colour.'),
      h('div',{style:'margin:8px 0'},h('b',{},'Sizes: '),...g.sizes.map(s=>chip('size',s)),admin?addBox('size','e.g. 80x150'):null,gone('size',g.removed.sizes)),
      h('div',{style:'margin:8px 0 14px'},h('b',{},'Colours: '),...g.colours.map(c=>chip('colour',c.label)),admin?addBox('colour','e.g. Sage'):null,gone('colour',g.removed.colours)),
      g.sizes.length&&g.colours.length?h('div',{class:'scroll'},h('table',{class:'hmt'},h('tr',{},h('th',{},''),...g.colours.map(c=>h('th',{},c.label))),...g.sizes.map(s=>h('tr',{},h('th',{},s),...g.colours.map(c=>cell(s,c,i++)))))):h('p',{class:'mute'},'No sizes or colours yet for this product.')));
    panel.scrollIntoView({behavior:'smooth',block:'start'})}
  const done=async(f,msg)=>{try{await f();toast(msg);go('prod')}catch(e){toast(e.message,'err')}};
  const mergeDlg=r=>drawer({title:'Merge '+r.code,sub:'Every listing with the code '+r.code+' will count as the product you pick, in search and in stock health. You can undo it later.',save:'Merge',
    fields:[{key:'into',label:'Merge into',type:'select',options:rows.filter(x=>x.code!==r.code).sort((a,b)=>a.code.localeCompare(b.code)).map(x=>x.code+' · '+(x.name||'unnamed'))}],
    onSave:async v=>{await api('/api/catalog/merge',{code:r.code,into:v.into.split(' · ')[0]});toast(r.code+' merged');go('prod')}});
  const removeDlg=async r=>{if(await confirmBox({title:'Remove '+(r.name||r.code)+'?',body:'It disappears from the Products page. Its listings stay in your stores and can still be found by search. You can restore it at any time.',ok:'Remove',danger:true}))done(()=>api('/api/catalog/remove',{code:r.code}),'Removed')};
  const unmergeDlg=async c=>{if(await confirmBox({title:'Split '+c+' back out?',body:'Listings with the code '+c+' will count as their own product again.',ok:'Split out'}))done(()=>api('/api/catalog/unmerge',{code:c}),c+' split out')};
  const edit=(r,isNew)=>drawer({title:isNew?'Add product':'Edit product',sub:isNew?'Give the short SKU code a name and a category':'Code '+r.code,save:isNew?'Add product':'Save changes',
    fields:[...(isNew?[{key:'code',label:'Short SKU code',placeholder:'e.g. MD',hint:'The letters used in your SKUs'}]:[]),{key:'name',label:'Product name',value:r.name||r.sample||'',placeholder:'e.g. Microfiber Duvet'},
      {key:'main',label:'Main category',value:r.main==='Uncategorised'?'':r.main,list:[...new Set(rows.map(x=>x.main))],placeholder:'e.g. Duvets'},{key:'sub',label:'Sub category',value:r.sub==='Other'?'':r.sub,list:[...new Set(rows.map(x=>x.sub))],placeholder:'e.g. Microfiber'},{key:'cover',label:'Cover picture (optional)',type:'file',hint:'Shown softly blurred behind the product card'}],
    onSave:async v=>{await api('/api/catalog',{code:isNew?v.code:r.code,name:v.name,main:v.main,sub:v.sub,cover:v.cover});toast('Saved');go('prod')}});
  const card=r=>{const p=pct(r);return h('div',{class:'pc',onclick:()=>open(r)},r.clen?h('div',{class:'pcbg',style:`background-image:url(/api/cover?code=${encodeURIComponent(r.code)}&v=${r.clen})`}):null,h('div',{class:'row'},h('b',{class:'grow'},r.name||'Unnamed product, click Edit'),h('span',{class:'badge mono'},r.code)),r.name||!r.sample?null:h('div',{class:'mute',style:'font-size:12px;margin-top:6px'},r.sample),r.merged&&r.merged.length?h('div',{class:'mute',style:'font-size:12px;margin-top:6px'},'Includes '+r.merged.join(', ')):null,
    h('div',{class:'bar',style:'margin:12px 0 6px'},h('i',{style:`width:${p||0}%;background:${p==null?'var(--line)':col(p)}`})),
    h('div',{class:'row'},h('span',{style:'font-weight:700;color:'+(p==null?'var(--mute)':col(p))},p==null?'No listings':p+'% in stock'),h('span',{class:'mute grow',style:'text-align:right'},r.n?r.out+' of '+r.n+' out':''),
      admin?h('span',{class:'row',style:'gap:4px'},...[['Edit',()=>edit(r)],['Merge',()=>mergeDlg(r)],['Remove',()=>removeDlg(r)]].map(([t,f])=>h('button',{class:'btn ghost',style:'padding:4px 9px',onclick:e=>{e.stopPropagation();f()}},t))):null))};
  const add=h('button',{class:'btn ghost',onclick:()=>edit({code:'',name:'',main:'',sub:''},true)},'Add product'),
    file=h('input',{type:'file',accept:'.csv,text/csv',hidden:true}),imp=h('button',{class:'btn ghost',title:'Columns: code, name, main, sub',onclick:()=>file.click()},'Import catalogue (CSV)');
  file.onchange=async()=>{try{const r=await api('/api/catalog/import',{csv:await file.files[0].text()});toast('Saved '+r.saved+' products');go('prod')}catch(e){toast(e.message,'err')}};
  const skuFile=h('input',{type:'file',accept:'.xlsx,.csv,text/csv',hidden:true}),skuBtn=h('button',{class:'btn ghost',title:'Upload the SKU export from your other system. Every SKU gets its product, size and colour from it',onclick:()=>skuFile.click()},'Import SKU file');
  skuFile.onchange=async()=>{const f=skuFile.files[0];if(!f)return;if(f.size>3e6)return toast('That file is too big (3 MB at most)','err');skuBtn.disabled=true;skuBtn.textContent='Reading…';
    const data=await new Promise(ok=>{const r=new FileReader();r.onload=()=>ok(r.result);r.readAsDataURL(f)});
    try{const r=await api('/api/skufile',{name:f.name,data});toast(`Linked ${r.linked} SKUs`+(r.learned?`, learned ${r.learned} colour codes`:'')+(r.products?`, added ${r.products} products`:''));go('prod')}catch(e){toast(e.message,'err');skuBtn.disabled=false;skuBtn.textContent='Import SKU file'}};
  const lr=rows.find(x=>x.code===store('prod'));if(lr)setTimeout(()=>open(lr),60);
  return h('div',{},h('div',{class:'top'},h('div',{},h('h1',{},'Products'),h('div',{class:'mute'},'Browse by category, see stock health, then open a size and colour')),admin?h('div',{class:'row'},add,imp,file,skuBtn,skuFile):null),panel,
    ...(retired.length&&admin?[h('div',{class:'card'},h('h2',{},'Removed products ('+retired.length+')'),...retired.map(r=>h('div',{class:'row',style:'padding:6px 0;border-top:1px solid var(--line)'},h('span',{class:'grow'},(r.name||'Unnamed')+' '),h('span',{class:'badge mono'},r.code),h('button',{class:'btn ghost',style:'padding:4px 10px',onclick:()=>done(()=>api('/api/catalog/restore',{code:r.code}),'Restored')},'Restore'))))]:[]),...Object.entries(tree).map(([main,subs])=>h('div',{class:'card'},h('h2',{},main),...Object.entries(subs).map(([sub,items])=>h('div',{style:'margin-bottom:18px'},h('div',{class:'mute',style:'margin-bottom:10px;font-weight:600'},sub),h('div',{class:'pgrid'},items.map(card)))))))}


async function storesView(){
  const s=await api('/api/stats');
  const row=r=>{const st=h('span',{class:'mute'},r.loaded?fmt(r.total)+' SKUs · updated '+r.loaded_at:'No product list yet'),
    file=h('input',{type:'file',accept:'.csv,text/csv',hidden:true}),
    b1=h('button',{class:'btn ghost',onclick:()=>file.click()},'Import SKU file (CSV)'),b2=h('button',{class:'btn ghost'},'Download from OnBuy');
    file.onchange=async()=>{if(!file.files[0])return;busy(true);st.textContent='Importing…';try{const d=await api('/api/import',{store:r.store,csv:await file.files[0].text()});st.textContent='Imported '+fmt(d.count)+' SKUs'}catch(e){st.textContent=e.message}busy(false)};
    b2.onclick=async()=>{busy(true);let offset=0,ver=0,fails=0;try{for(;;){try{const d=await api('/api/reload',{store:r.store,offset,ver});offset=d.offset;ver=d.ver;fails=0;st.textContent='Downloaded '+fmt(offset)+' listings…';if(d.done){st.textContent='Done: '+fmt(offset)+' listings';break}}catch(e){if(++fails>3)throw e;st.textContent='Retrying…'}}}catch(e){st.textContent='Stopped: '+e.message}busy(false)};
    return h('tr',{},h('td',{},h('b',{},r.store)),h('td',{},st),h('td',{},h('div',{class:'row'},b1,b2,file)))};
  return h('div',{},h('div',{class:'top'},h('div',{},h('h1',{},'Stores'),h('div',{class:'mute'},'Load each store’s product list so searching is instant'))),
    h('div',{class:'card scroll'},h('table',{},h('tr',{},h('th',{},'Store'),h('th',{},'Product list'),h('th',{},'')),s.stores.map(row))),
    h('p',{class:'mute'},'Product lists also refresh by themselves every evening around 7 pm (Pakistan time). The CSV needs a column called sku (and can have stock and name). Importing replaces that store’s list. Downloading from OnBuy is slower, so use it when you have no export.'))}
const PAGENAMES={create:'Create listing',dash:'Dashboard',analytics:'Analytics',orders:'Orders',prod:'Products',stock:'Stock update',act:'Activity',rep:'Reports',stores:'Stores',users:'Users'},ALLP=Object.entries(PAGENAMES).filter(([k])=>k!=='stores'&&k!=='users');
const shrink=file=>new Promise((ok,no)=>{const img=new Image(),u=URL.createObjectURL(file);img.onload=()=>{const s=Math.min(1,900/Math.max(img.width,img.height)),c=document.createElement('canvas');c.width=Math.round(img.width*s);c.height=Math.round(img.height*s);c.getContext('2d').drawImage(img,0,0,c.width,c.height);URL.revokeObjectURL(u);ok(c.toDataURL('image/jpeg',.72))};img.onerror=no;img.src=u});
function sheet({title,sub,content,wide}){const ov=h('div',{class:'ov'}),pn=h('aside',{class:'drw'+(wide?' wide':''),role:'dialog','aria-label':title}),body=h('div',{class:'drw-b'},content);
  const esc=e=>{if(e.key==='Escape')close()},close=()=>{pn.classList.add('out');ov.classList.add('out');setTimeout(()=>ov.remove(),260);removeEventListener('keydown',esc)};addEventListener('keydown',esc);
  pn.append(h('div',{class:'drw-h'},h('div',{},h('h2',{},title),sub?h('p',{class:'mute',style:'margin:4px 0 0'},sub):null),h('button',{class:'theme','aria-label':'Close',onclick:close},'✕')),body);
  ov.onclick=e=>{if(e.target===ov)close()};ov.append(pn);document.body.append(ov);return{close,body}}
function profile(){sheet({title:me.user,sub:me.email+' · '+me.role,content:h('div',{},h('h2',{style:'font-size:16px'},'Pages you can open'),
  ...Object.entries(PAGENAMES).map(([k,l])=>h('div',{class:'row',style:'padding:10px 0;border-top:1px solid var(--line)'},h('span',{class:'grow'},l),me.pages.includes(k)?h('span',{class:'badge in'},'Allowed'):h('span',{class:'badge out'},'No access'))),
  h('p',{class:'mute',style:'margin-top:14px'},'Need another page? Ask an admin.'))})}
const fmtDate=s=>{const d=new Date(s);return isNaN(d)?s:d.toLocaleString(undefined,{day:'numeric',month:'short',hour:'2-digit',minute:'2-digit'})};
const stBadge=s=>h('span',{class:'badge '+(/dispatched|complete/.test(s)&&!/partially/.test(s)?'in':/cancel/.test(s)?'out':'')},String(s).replace(/_/g,' '));
function orderSheet(o){sheet({title:'Order '+o.id,sub:o.store+' · '+fmtDate(o.created),content:h('div',{},h('div',{class:'row'},stBadge(o.status),o.total?h('b',{},o.total):null,o.buyer?h('span',{class:'mute'},o.buyer):null),
  h('h2',{style:'font-size:16px;margin-top:18px'},'Items'),...o.items.map(i=>h('div',{style:'padding:10px 0;border-top:1px solid var(--line)'},h('div',{class:'mono'},i.sku+'  ×'+i.qty),h('div',{class:'mute'},i.name))),o.items.length?null:h('p',{class:'mute'},'OnBuy did not send item details for this order.'))})}
async function ordersView(){
  const TABS=[['awaiting','Undispatched'],['priority','Priority'],['partial','Partly dispatched'],['dispatched','Dispatched'],['complete','Complete'],['cancelled','Cancelled'],['last24','Last 24 hours']];
  let tab=store('ord:tab')||'awaiting',rows=[];const stSel=h('select',{'aria-label':'Store'},h('option',{value:''},'All stores'),...me.stores.map(s=>h('option',{value:s},s))),tabs=h('div',{class:'chips'}),sum=h('div'),list=h('div'),qb=h('input',{placeholder:'Filter these orders: number, SKU, buyer…',class:'grow'});
  stSel.value=window.pendingOrders||store('ord:store')||'';window.pendingOrders='';
  const show=()=>{const w=qb.value.toLowerCase().split(/\s+/).filter(Boolean),f=rows.filter(o=>w.every(x=>(o.id+' '+o.store+' '+o.buyer+' '+o.items.map(i=>i.sku+' '+i.name).join(' ')).toLowerCase().includes(x)));
    list.querySelector('.olist')&&list.querySelector('.olist').remove();
    list.append(h('div',{class:'card scroll olist'},f.length?h('table',{},h('tr',{},...['Order','Store','Placed','Status','Items','Total'].map(t=>h('th',{},t))),...f.map(o=>h('tr',{style:'cursor:pointer',onclick:()=>orderSheet(o)},h('td',{},h('b',{class:'mono'},o.id)),h('td',{},o.store),h('td',{class:'mute'},fmtDate(o.created)),h('td',{},stBadge(o.status)),
      h('td',{class:'mono'},o.items.slice(0,2).map(i=>i.sku+' ×'+i.qty).join(', ')+(o.items.length>2?' +'+(o.items.length-2):'')),h('td',{},o.total)))):h('p',{class:'mute'},'No orders in this view.')))};
  const drawTabs=()=>tabs.replaceChildren(...TABS.map(([k,l])=>h('button',{class:'chip'+(k===tab?' on':''),title:k==='priority'?'Undispatched for more than 24 hours':'',onclick:()=>{tab=k;store('ord:tab',k);drawTabs();load()}},l)));
  async function load(refresh){store('ord:store',stSel.value);list.replaceChildren(h('p',{class:'mute'},'Loading orders from OnBuy…'));
    try{const d=await api('/api/orders?tab='+tab+'&store='+encodeURIComponent(stSel.value)+(refresh?'&refresh=1':''));rows=d.orders;list.replaceChildren();const e=Object.entries(d.errors||{});
      if(e.length)list.append(h('div',{class:'card'},h('b',{class:'err'},'Some stores could not be read'),...e.map(([s,m])=>h('div',{class:'mute',style:'font-size:13px'},s+': '+m))));show()}catch(e){list.replaceChildren(h('p',{class:'err'},e.message))}}
  async function loadSum(refresh){sum.replaceChildren(h('p',{class:'mute'},'Counting orders…'));
    try{const d=await api('/api/orders/summary'+(refresh?'?refresh=1':'')),ok=d.filter(x=>!x.error),T=k=>ok.reduce((a,x)=>a+(x[k]||0),0);
      sum.replaceChildren(h('div',{class:'kpis'},kpi('Undispatched',T('awaiting'),'#b7791f'),kpi('Priority (over 24h)',T('priority'),'#c43d2e'),kpi('Orders, last 24h',T('last24'),'#0b63c9'),kpi('Sales, last 24h',Math.round(T('revenue24')),'#12805c')),
        h('div',{class:'card scroll'},h('table',{},h('tr',{},...['Store','Undispatched','Priority','Last 24h','Sales 24h'].map((t,i)=>h('th',{class:i?'n':''},t))),...d.map(x=>h('tr',{style:'cursor:pointer',onclick:()=>{stSel.value=x.store;load()}},h('td',{},h('b',{},x.store)),
          x.error?h('td',{colspan:4,class:'mute'},'Could not read: '+x.error):[h('td',{class:'n'},x.awaiting),h('td',{class:'n'},x.priority),h('td',{class:'n'},x.last24),h('td',{class:'n'},x.revenue24)])))),h('p',{class:'mute',style:'margin:8px 0 0'},'Click a store to see only its orders. Figures refresh every few minutes.'))}
    catch(e){sum.replaceChildren(h('p',{class:'err'},e.message))}}
  stSel.onchange=()=>load();qb.oninput=show;drawTabs();load();loadSum();
  return h('div',{},h('div',{class:'top'},h('div',{},h('h1',{},'Orders'),h('div',{class:'mute'},'Every store’s orders from OnBuy, in one place')),h('button',{class:'btn ghost',onclick:()=>{load(true);loadSum(true)}},'Refresh from OnBuy')),sum,
    h('div',{class:'card'},h('div',{class:'row'},stSel,qb),tabs),list)}
async function storeSheet(name){const {close,body}=sheet({title:name,sub:'Stock and orders',wide:true,content:h('p',{class:'mute'},'Loading…')});
  try{const d=await api('/api/store?name='+encodeURIComponent(name)),inn=d.total-d.out,pct=d.total?Math.round(inn/d.total*100):0,oos=h('div'),filt=h('input',{placeholder:'Filter the out of stock list…',style:'min-width:220px'}),ordEl=h('div',{class:'mute'},'Loading orders…');
    const draw=()=>{const w=filt.value.toLowerCase(),L=d.oos.filter(o=>(o.sku+' '+o.name).toLowerCase().includes(w));oos.replaceChildren(...L.map(o=>h('div',{class:'row',style:'padding:6px 0;border-top:1px solid var(--line)'},h('span',{class:'mono grow'},o.sku),h('span',{class:'mute'},cut(o.name||'',38)))),d.out>d.oos.length?h('p',{class:'mute'},'Showing the first '+d.oos.length+' of '+fmt(d.out)):null,L.length||!d.out?null:h('p',{class:'mute'},'No match.'))};filt.oninput=draw;draw();
    body.replaceChildren(h('div',{class:'kpis'},kpi('Variations',d.total,'#0b63c9'),kpi('In stock',inn,'#12805c'),kpi('Out of stock',d.out,'#c43d2e')),h('div',{class:'bar',style:'margin:2px 0 20px'},h('i',{style:'width:'+pct+'%'})),
      h('h2',{},'Orders'),ordEl,h('h2',{style:'margin-top:22px'},'Out of stock by category'),hbars(d.cats.filter(c=>c.n).map(c=>({l:c.main,v:c.out}))),
      h('div',{class:'row',style:'margin:22px 0 8px'},h('h2',{class:'grow',style:'margin:0'},'Out of stock ('+fmt(d.out)+')'),filt),oos);
    Promise.all([api('/api/orders?tab=awaiting&store='+encodeURIComponent(name)),api('/api/orders?tab=last24&store='+encodeURIComponent(name))]).then(([a,l])=>{
      const pr=a.orders.filter(o=>(Date.parse(o.created)||Infinity)<Date.now()-864e5).length,err=Object.values({...a.errors,...l.errors})[0];
      ordEl.replaceChildren(err?h('p',{class:'err'},'Orders could not be read: '+err):h('div',{},h('div',{class:'row'},h('span',{class:'badge'},a.orders.length+' undispatched'),h('span',{class:'badge out'},pr+' priority'),h('span',{class:'badge in'},l.orders.length+' in the last 24 hours'),
        h('button',{class:'btn ghost',style:'padding:5px 12px',onclick:()=>{window.pendingOrders=name;close();go('orders')}},'Open in Orders')),...a.orders.slice(0,5).map(o=>h('div',{class:'row',style:'padding:7px 0;border-top:1px solid var(--line);margin-top:6px',onclick:()=>orderSheet(o)},h('b',{class:'mono'},o.id),h('span',{class:'mute grow'},o.items.map(i=>i.sku+' ×'+i.qty).join(', ')),h('span',{},o.total)))))}).catch(e=>{ordEl.textContent='Orders unavailable: '+e.message})}
  catch(e){body.replaceChildren(h('p',{class:'err'},e.message))}}
async function analyticsView(){
  const[s,cat]=await Promise.all([api('/api/stats'),api('/api/catalog')]),t=s.totals,inn=t.total-t.out_now,ob={},col=p=>p>=70?'var(--green)':p>=40?'var(--amber)':'var(--red)';
  const ring=(p,c)=>sv('svg',{viewBox:'0 0 44 44',width:66,height:66},sv('circle',{cx:22,cy:22,r:17,fill:'none',stroke:'var(--line)','stroke-width':6}),sv('circle',{cx:22,cy:22,r:17,fill:'none',stroke:c,'stroke-width':6,'stroke-linecap':'round','stroke-dasharray':`${p/100*106.8} 106.8`,transform:'rotate(-90 22 22)',class:'cseg'}),sv('text',{x:22,y:25.5,'text-anchor':'middle',class:'cv',style:'font-size:10px'},p+'%'));
  const cards=s.stores.map(r=>{const p=r.total?Math.round((r.total-r.out_now)/r.total*100):0,o=h('div',{class:'mute',style:'font-size:12.5px;margin-top:8px'},'Orders: …');ob[r.store]=o;
    return h('div',{class:'pc',onclick:()=>storeSheet(r.store)},h('div',{class:'row'},ring(p,col(p)),h('div',{class:'grow'},h('b',{},r.store),h('div',{class:'mute'},r.loaded?fmt(r.total)+' variations':'No list loaded yet'))),
      r.loaded?h('div',{class:'row',style:'margin-top:10px'},h('span',{class:'badge in'},fmt(r.total-r.out_now)+' in stock'),h('span',{class:'badge out'},fmt(r.out_now)+' out')):null,o)});
  api('/api/orders/summary').then(d=>d.forEach(x=>{const e=ob[x.store];if(e)e.textContent=x.error?'Orders: could not be read':`Orders: ${x.awaiting} undispatched · ${x.priority} priority · ${x.last24} in 24h`})).catch(()=>Object.values(ob).forEach(e=>e.textContent='Orders: not available to you'));
  return h('div',{},h('div',{class:'top'},h('div',{},h('h1',{},'Analytics'),h('div',{class:'mute'},'All stores together, then store by store. Click a store for the details'))),
    h('div',{class:'kpis'},kpi('Variations',t.total,'#0b63c9'),kpi('In stock',inn,'#12805c'),kpi('Out of stock',t.out_now,'#c43d2e'),kpi('Stocked out today',t.out_today,'#b7791f')),chartCard(s,cat),h('div',{class:'card'},h('h2',{},'Stores'),h('div',{class:'pgrid'},cards)))}
const DEF_TECH='[{"detail_id":274,"value":"{colour}"},{"detail_id":11,"value":"100% Polyester"},{"detail_id":1,"value":"{width}","unit":"cm"},{"detail_id":2,"value":"{length}","unit":"cm"},{"detail_id":145,"value":"{weight}","unit":"kg"},{"detail_id":3,"value":"10","unit":"mm"}]';
const DEF_BUL="Soft short-pile 100% polyester with cashmere-feel texture, comfortable underfoot and ideal for everyday family living.\nNon-slip rubber backing grips wood, laminate, vinyl and tiled floors to help the rug stay securely in place.\nMachine washable on a gentle cycle for easy care.";
const ean=(base,i)=>{const b=String(Number(String(base).replace(/\D/g,'').slice(0,12))+i).padStart(12,'0');let s=0;for(let k=0;k<12;k++)s+=Number(b[k])*(k%2?3:1);return b+((10-s%10)%10)};
const ft=c=>String(Math.round(c/30.48*10)/10).replace(/\.0$/,''),slug=s=>String(s).toUpperCase().replace(/[^A-Z0-9]+/g,'_').replace(/^_|_$/g,''),lines=s=>String(s||'').split(/[\n,]+/).map(x=>x.trim()).filter(Boolean);
function buildListing(S){
  const issues=[],sizes=S.sizes.filter(z=>z.w&&z.l),cols=S.colours.filter(c=>c.name.trim());
  for(const[k,l]of Object.entries({store:'store code',brand:'brand',prod:'product code',name:'product name',cat:'category ID'}))if(!String(S[k]||'').trim())issues.push(['err','Fill in the '+l]);
  if(!sizes.length)issues.push(['err','Add at least one size']);if(!cols.length)issues.push(['err','Add at least one colour']);if(!String(S.bc).replace(/\D/g,'').length)issues.push(['err','Enter the starting barcode']);
  let tech=[];try{tech=JSON.parse(S.tech)}catch{issues.push(['err','The technical details are not valid JSON'])}
  const seen=new Set(),variants=[],group=S.group||`${S.prod}_${S.store}-NEW_1`;let i=0;
  for(const c of cols){if(!c.img)issues.push(['warn','No main picture for '+c.name]);
    for(const z of sizes){const w=+z.w,l=+z.l,price=+z.price,sale=z.sale!==''&&z.sale!=null?+z.sale:Math.floor(price*(+S.ratio||50))/100,sz=`${w}x${l}`;
      const sku=`SF_ON_${S.store}_${S.prod}_${w}X${l}_${slug(c.name)}_1`;if(seen.has(sku))issues.push(['err','Duplicate SKU '+sku]);seen.add(sku);
      if(!(price>0))issues.push(['err','Price missing for '+sz]);else if(sale>=price)issues.push(['warn','Sale price is not below the price for '+sz]);
      if(JSON.stringify(tech).includes('{weight}')&&!z.weight)issues.push(['warn','Weight missing for '+sz]);
      const rep=t=>String(t).replace(/\{colour\}/g,c.name).replace(/\{width\}/g,w).replace(/\{length\}/g,l).replace(/\{weight\}/g,z.weight||'').replace(/\{size\}/g,sz);
      variants.push({product_codes:[ean(S.bc,i++)],variant_1:{name:z.label||`${sz}cm (${ft(w)}ft x ${ft(l)}ft)`},variant_2:{name:c.name},listings:{new:{sku,price:price.toFixed(2),boost_marketing_commission:+S.comm||0,sale_price:sale,sale_start_date:S.sstart,sale_end_date:S.send,stock:+S.stock||0,group_sku:group}},
        default_image:c.img,additional_images:lines(c.imgs),summary_points:[c.blurb||c.name,`${sz}cm${z.use?' – '+z.use:''}`,...lines(S.bullets)],technical_detail:tech.map(d=>({...d,value:rep(d.value)}))})}}
  return{issues:[...new Map(issues.map(x=>[x.join('|'),x])).values()],variants:variants.length,json:{site_id:2000,products:[{product_name:S.name,category_id:String(S.cat),brand_name:S.brand,description:S.desc,default_image:cols[0]?cols[0].img:'',additional_images:[...lines(S.imgs),...cols.map(c=>c.img).filter(Boolean)],published:S.pub?1:0,variant_1:{name:'Size'},variant_2:{name:'Colour'},variants}]}}}
async function createView(){
  const cat=await api('/api/catalog').catch(()=>[]),today=new Date().toISOString().slice(0,10)+' 00:00:00';
  const S=Object.assign({store:'',brand:'',prod:'',name:'',cat:'',desc:'',pub:false,stock:100,comm:40,sstart:today,send:'2039-01-31 23:59:59',ratio:50,bc:'',img:'',imgs:'',group:'',bullets:DEF_BUL,tech:DEF_TECH,
    sizes:[{w:'',l:'',price:'',sale:'',weight:'',use:'',label:''}],colours:[{name:'',img:'',imgs:'',blurb:''}]},store('lst')||{});
  const out=h('div'),sizeBox=h('div'),colBox=h('div');
  const refresh=()=>{store('lst',S);const r=buildListing(S),err=r.issues.filter(x=>x[0]==='err').length,txt=JSON.stringify(r.json,null,2);
    out.replaceChildren(h('div',{class:'card'},h('div',{class:'row'},h('h2',{class:'grow',style:'margin:0'},r.variants+' variation'+(r.variants===1?'':'s')+' ready'),
      h('button',{class:'btn ghost',disabled:err>0,onclick:async()=>{try{await navigator.clipboard.writeText(txt);toast('JSON copied')}catch{toast('Copy was blocked by the browser','err')}}},'Copy JSON'),
      h('button',{class:'btn',disabled:err>0,onclick:()=>{const a=h('a',{href:URL.createObjectURL(new Blob([txt],{type:'application/json'})),download:(S.prod||'listing')+'-'+(S.store||'store')+'.json'});document.body.append(a);a.click();a.remove()}},'Download .json')),
      r.issues.length?h('div',{style:'margin:12px 0'},...r.issues.slice(0,12).map(([k,m])=>h('div',{class:k==='err'?'err':'mute',style:'padding:2px 0'},(k==='err'?'✕ ':'! ')+m))):h('p',{style:'color:var(--green);margin:10px 0'},'✓ No problems found'),
      r.variants?h('pre',{class:'mono',style:'max-height:320px;overflow:auto;background:var(--blue2);padding:14px;border-radius:12px;font-size:12px'},txt.length>9000?txt.slice(0,9000)+'\n… (the downloaded file has all '+r.variants+' variations)':txt):null))};
  const bind=(el,o,k,num)=>{el.value=o[k]??'';el.oninput=()=>{o[k]=el.value;refresh()};return el};
  const F=(label,el,w)=>h('label',{class:'fld',style:w?'flex:'+w:'flex:1;min-width:160px'},h('span',{},label),el),inp=(o,k,ph,t='text')=>bind(h('input',{type:t,placeholder:ph||'',style:'width:100%'}),o,k);
  const drawRows=()=>{sizeBox.replaceChildren(...S.sizes.map((z,i)=>h('div',{class:'row',style:'gap:8px;margin-bottom:8px;align-items:flex-end'},
      ...[['w','Width cm'],['l','Length cm'],['price','Price £'],['sale','Sale £ (auto)'],['weight','Weight kg'],['use','Good for…']].map(([k,p])=>h('div',{style:'width:'+(k==='use'?'220px':'96px')},inp(z,k,p,k==='use'?'text':'number'))),
      h('button',{class:'btn ghost',title:'Remove this size',onclick:()=>{S.sizes.splice(i,1);if(!S.sizes.length)S.sizes.push({w:'',l:'',price:'',sale:'',weight:'',use:'',label:''});drawRows();refresh()}},'✕'))));
    colBox.replaceChildren(...S.colours.map((c,i)=>h('div',{class:'row',style:'gap:8px;margin-bottom:8px;align-items:flex-start'},h('div',{style:'width:170px'},inp(c,'name','Colour name')),h('div',{style:'flex:1;min-width:200px'},inp(c,'img','Main picture link (https://…)')),
      h('div',{style:'flex:1;min-width:200px'},bind(h('textarea',{rows:1,placeholder:'More picture links, one per line',style:'width:100%'}),c,'imgs')),h('div',{style:'flex:1;min-width:200px'},inp(c,'blurb','First bullet point about this colour')),
      h('button',{class:'btn ghost',title:'Remove this colour',onclick:()=>{S.colours.splice(i,1);if(!S.colours.length)S.colours.push({name:'',img:'',imgs:'',blurb:''});drawRows();refresh()}},'✕'))))};
  const file=h('input',{type:'file',accept:'.json,application/json',hidden:true});
  file.onchange=async()=>{try{const j=JSON.parse(await file.files[0].text()),p=j.products[0],v=p.variants||[],l0=(v[0]||{}).listings?.new||{},m=String(l0.sku||'').match(/^SF_ON_([A-Z0-9]+)_([A-Z0-9]+)_/),td=(x,id)=>((x.technical_detail||[]).find(d=>d.detail_id===id)||{}).value||'';
      const sz={},cl={};v.forEach(x=>{const s=x.variant_1.name;if(!sz[s]){const n=s.match(/(\d+)x(\d+)/)||[];sz[s]={w:td(x,1)||n[1]||'',l:td(x,2)||n[2]||'',price:(x.listings.new||{}).price||'',sale:(x.listings.new||{}).sale_price||'',weight:td(x,145),use:(String((x.summary_points||[])[1]||'').split('–')[1]||'').trim(),label:s}}
        const c=x.variant_2.name;if(!cl[c])cl[c]={name:c,img:x.default_image||'',imgs:(x.additional_images||[]).join('\n'),blurb:(x.summary_points||[])[0]||''}});
      Object.assign(S,{name:p.product_name||'',cat:p.category_id||'',brand:p.brand_name||'',desc:p.description||'',pub:!!p.published,store:m?m[1]:S.store,prod:m?m[2]:S.prod,group:l0.group_sku||'',stock:l0.stock??S.stock,comm:l0.boost_marketing_commission??S.comm,sstart:l0.sale_start_date||S.sstart,send:l0.sale_end_date||S.send,
        bc:String(((v[0]||{}).product_codes||[''])[0]),imgs:(p.additional_images||[]).join('\n'),sizes:Object.values(sz),colours:Object.values(cl)});store('lst',S);toast('Loaded '+v.length+' variations. Check the details below.');go('create')}catch(e){toast('That file is not a listing JSON','err')}};
  const dl=h('datalist',{id:'dl-codes'},...cat.map(c=>h('option',{value:c.code},c.name)));
  drawRows();refresh();
  return h('div',{},h('div',{class:'top'},h('div',{},h('h1',{},'Create listing'),h('div',{class:'mute'},'Fill in the sizes and colours once. The SKUs, barcodes, sale prices and bullet points are made for you')),
    h('div',{class:'row'},h('button',{class:'btn ghost',onclick:()=>file.click()},'Load an existing JSON'),file,h('button',{class:'btn ghost',onclick:async()=>{if(await confirmBox({title:'Start again?',body:'This clears the form.',ok:'Clear',danger:true})){store('lst',null);go('create')}}},'Start again'))),
    h('div',{class:'card'},h('h2',{},'1. The listing'),dl,h('div',{class:'row',style:'align-items:flex-start'},F('Store code (as in your SKUs)',inp(S,'store','e.g. MLT')),F('Product code',(()=>{const e=inp(S,'prod','e.g. CAMR');e.setAttribute('list','dl-codes');return e})()),F('Brand',inp(S,'brand','e.g. Moonlight Bedding Limited')),F('Category ID',inp(S,'cat','e.g. 5041'))),
      F('Product name',inp(S,'name','The title shoppers will see'),1),F('Description (HTML is fine)',bind(h('textarea',{rows:5,style:'width:100%'}),S,'desc'),1),
      h('div',{class:'row',style:'align-items:flex-start'},F('Stock each',inp(S,'stock','',"number")),F('Commission %',inp(S,'comm','','number')),F('Sale price = % of price',inp(S,'ratio','','number')),F('Sale starts',inp(S,'sstart')),F('Sale ends',inp(S,'send')),F('Group SKU (blank = automatic)',inp(S,'group','automatic'))),
      h('label',{class:'switch',style:'margin-top:6px'},(()=>{const c=h('input',{type:'checkbox',checked:S.pub});c.onchange=()=>{S.pub=c.checked;refresh()};return c})(),h('i'),'Publish straight away (off = save as a draft)')),
    h('div',{class:'card'},h('h2',{},'2. Sizes'),h('p',{class:'mute'},'The label, such as “40x60cm (1.3ft x 2ft)”, and the sale price are worked out for you. Type a sale price to override.'),sizeBox,h('button',{class:'btn ghost',onclick:()=>{S.sizes.push({w:'',l:'',price:'',sale:'',weight:'',use:'',label:''});drawRows()}},'+ Add size')),
    h('div',{class:'card'},h('h2',{},'3. Colours'),colBox,h('button',{class:'btn ghost',onclick:()=>{S.colours.push({name:'',img:'',imgs:'',blurb:''});drawRows()}},'+ Add colour')),
    h('div',{class:'card'},h('h2',{},'4. Shared details'),h('div',{class:'row',style:'align-items:flex-start'},F('Starting barcode (13 digits)',inp(S,'bc','e.g. 5059060426140')),F('Shared extra pictures (one per line)',bind(h('textarea',{rows:3,style:'width:100%'}),S,'imgs'),2)),
      F('Bullet points for every variation (one per line)',bind(h('textarea',{rows:4,style:'width:100%'}),S,'bullets'),1),
      F('Technical details (use {colour} {width} {length} {weight} {size} to fill in each variation)',bind(h('textarea',{rows:6,class:'mono',style:'width:100%;font-size:12px'}),S,'tech'),1)),out)}
boot();
</script></html>
'''
