PAGE = r'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Stock Control</title>
<style>
:root{--bg:#f4f7fb;--card:#fff;--side:#fbfcfe;--ink:#14232e;--mute:#667a89;--line:#e3eaf1;--blue:#0b63c9;--blue2:#e6f0fc;--green:#12805c;--green2:#e3f6ee;--red:#c43d2e;--red2:#fdeceb;--amber:#b7791f}
:root[data-theme=dark]{color-scheme:dark;--bg:#0e161d;--card:#16222c;--side:#121c25;--ink:#e8eef3;--mute:#8da0ae;--line:#25343f;--blue:#5aa2f0;--blue2:#16304a;--green:#4fc79b;--green2:#133528;--red:#f0897d;--red2:#3a1d1a;--amber:#e0b050}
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
h1{margin:0;font-size:30px;background:linear-gradient(90deg,#12805c,#0b63c9);-webkit-background-clip:text;background-clip:text;color:transparent}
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
@media(max-width:900px){.split{grid-template-columns:1fr}.hero{display:none}}.login{min-height:100vh;display:grid;place-items:center;padding:20px}.login .card{width:380px;max-width:100%}.login input{width:100%;margin-bottom:12px}
@media(max-width:820px){.shell{grid-template-columns:1fr}aside{position:static;height:auto}main{padding:20px 14px}}
</style><div id=app></div>
<script>
const $=s=>document.querySelector(s);
const h=(t,a={},...k)=>{const e=document.createElement(t);for(const[x,v]of Object.entries(a)){if(x==='class')e.className=v;else if(x.startsWith('on'))e[x]=v;else if(v!==false&&v!=null)e.setAttribute(x,v===true?'':v)}e.append(...k.flat().filter(x=>x!=null&&x!==false));return e};
const ic=p=>{const s=h('span');s.innerHTML='<svg class=i viewBox="0 0 24 24">'+p+'</svg>';return s.firstChild};
const EYE='<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',EYEOFF='<path d="M3 3l18 18M10.6 6.1A9.6 9.6 0 0112 5c6 0 10 7 10 7a17 17 0 01-3.2 3.9M6.6 6.7C3.7 8.6 2 12 2 12s4 7 10 7a9.7 9.7 0 004.3-1"/><path d="M9.9 9.9a3 3 0 004.2 4.2"/>';
const ICONS={prod:'<path d="M4 6h16M4 12h16M4 18h10"/>',dash:'<rect x="3" y="3" width="7" height="9" rx="1"/><rect x="14" y="3" width="7" height="5" rx="1"/><rect x="14" y="12" width="7" height="9" rx="1"/><rect x="3" y="16" width="7" height="5" rx="1"/>',stock:'<path d="M21 8l-9-5-9 5v8l9 5 9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/>',act:'<path d="M3 12h4l3-8 4 16 3-8h4"/>',rep:'<path d="M12 3v12m0 0l-4-4m4 4l4-4M4 21h16"/>',users:'<circle cx="9" cy="8" r="4"/><path d="M2 21c0-4 3-6 7-6s7 2 7 6M17 4a4 4 0 010 8M22 21c0-3-2-5-4-5.5"/>'};
let theme;
const setTheme=t=>{theme=t;document.documentElement.dataset.theme=t;try{localStorage.setItem('theme',t)}catch{}};
setTheme((()=>{try{return localStorage.getItem('theme')}catch{}})()||(matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light'));
const SUN='<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',MOON='<path d="M21 13A9 9 0 1111 3a7 7 0 0010 10z"/>';
function themeBtn(cls=''){const b=h('button',{class:'theme '+cls,title:'Switch light / dark'});const draw=()=>b.replaceChildren(ic(theme==='dark'?SUN:MOON));draw();b.onclick=()=>{setTheme(theme==='dark'?'light':'dark');draw()};return b}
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
  $('#app').replaceChildren(h('div',{class:'login split'},h('div',{class:'hero'},h('div',{class:'orb',style:'width:340px;height:340px;background:#a5b4fc;top:-80px;right:-60px'}),h('div',{class:'orb',style:'width:300px;height:300px;background:#5eead4;bottom:-90px;left:-40px;animation-delay:-4s'}),
    h('h1',{},'All your OnBuy stores. One calm place.'),h('p',{},'Search any product, change stock in every store at once, and see what is running low before it sells out.'),
    h('ul',{style:'list-style:none;padding:0;margin-top:22px'},h('li',{},'✓  One click stock in and stock out'),h('li',{},'✓  Live stock health by product'),h('li',{},'✓  Every change recorded with who and when'))),h('div',{class:'formside'},box)),themeBtn('tl'));setup?first():signin()}
const ADMIN=['stores','map','users'];
const VIEWS={dash:['Dashboard','dash',dash],prod:['Products','prod',prodView],stock:['Stock update','stock',stockView],act:['Activity','act',actView],rep:['Reports','rep',repView],map:['Mapping','act',mapView],stores:['Stores','stock',storesView],users:['Users','users',usersView]};
function shell(){
  const nav=h('nav',{});for(const[k,[t,i]]of Object.entries(VIEWS)){if(ADMIN.includes(k)&&me.role!=='admin')continue;nav.append(h('a',{'data-k':k,onclick:()=>go(k)},ic(ICONS[i]),t))}
  $('#app').replaceChildren(h('div',{class:'shell'},h('aside',{},h('div',{class:'brand'},h('div',{class:'logo'},ic(ICONS.stock)),h('div',{},h('b',{},'Stock Control'),h('span',{},'OnBuy · '+me.stores.length+' stores'))),nav,
    h('div',{class:'who'},h('div',{class:'row'},h('div',{class:'grow'},h('b',{},me.user),h('span',{},me.role)),themeBtn()),h('a',{href:'#',onclick:async e=>{e.preventDefault();await api('/api/logout',{});me=null;boot()}},'Sign out'))),h('main',{id:'main'})))}
async function go(k){if(!VIEWS[k]||(ADMIN.includes(k)&&me.role!=='admin'))k='dash';location.hash=k;
  document.querySelectorAll('nav a').forEach(a=>a.classList.toggle('on',a.dataset.k===k));
  const m=$('#main');m.replaceChildren(h('p',{class:'mute'},'Loading…'));
  try{m.replaceChildren(await VIEWS[k][2]())}catch(e){m.replaceChildren(h('p',{class:'err'},e.message))}}

const countUp=(e,v)=>{v=Number(v)||0;const t0=performance.now();const f=t=>{const k=Math.min((t-t0)/900,1);e.textContent=fmt(Math.round(v*(1-Math.pow(1-k,3))));if(k<1)requestAnimationFrame(f)};requestAnimationFrame(f)};
const kpi=(l,v,c)=>{const b=h('b',{},'0');countUp(b,v);return h('div',{class:'kpi',style:'--c:'+c},h('small',{},l),b)};
const actTable=rows=>h('div',{class:'scroll'},h('table',{},h('tr',{},...['Time','User','Store','SKU','Old','New','Action','Status'].map((t,i)=>h('th',{class:i>3&&i<6?'n':''},t))),
  ...rows.map(r=>h('tr',{},h('td',{},r.ts),h('td',{},r.user),h('td',{},r.store),h('td',{class:'mono'},r.sku),h('td',{class:'n'},fmt(r.old_stock)),h('td',{class:'n'},fmt(r.new_stock)),
  h('td',{},h('span',{class:'badge '+r.action},r.action==='out'?'Stock out':'Stock in')),h('td',{},h('span',{class:'badge '+(r.status==='ok'?'in':'failed'),title:r.note||''},r.status==='ok'?'Done':'Failed')))),
  rows.length?null:h('tr',{},h('td',{colspan:8,class:'mute'},'No activity yet'))));

async function dash(){
  const[s,a]=await Promise.all([api('/api/stats'),api('/api/activity?days=1&limit=10')]);const t=s.totals;
  const hr=new Date().getHours(),pct=t.total?Math.round((t.total-t.out_now)/t.total*100):0;
  const bar=p=>h('div',{class:'bar'},h('i',{style:'width:'+p+'%'}));
  const rows=s.stores.map(r=>h('tr',{},h('td',{},h('b',{},r.store)),
    r.loaded?[h('td',{class:'n'},fmt(r.total)),h('td',{class:'n'},fmt(r.out_now)),h('td',{class:'n'},fmt(r.out_today)),h('td',{class:'n'},fmt(r.in_today)),h('td',{},bar(r.total?Math.round((r.total-r.out_now)/r.total*100):0))]
      :[h('td',{colspan:5,class:'mute'},'Product list not loaded. An admin can add it on the Stores page.')]));
  return h('div',{},h('div',{class:'top'},h('div',{},h('h1',{},(hr<12?'Good morning, ':hr<18?'Good afternoon, ':'Good evening, ')+me.user),h('div',{class:'mute'},"Here's what's happening with your stock today")),
    h('div',{class:'mute'},new Date().toLocaleDateString(undefined,{weekday:'long',day:'numeric',month:'long'}))),
    h('div',{class:'kpis'},kpi('Total variations',t.total,'#0b63c9'),kpi('Out of stock now',t.out_now,'#c43d2e'),kpi('Stocked out today',t.out_today,'#b7791f'),kpi('Stocked in today',t.in_today,'#12805c')),
    h('div',{class:'card'},h('div',{class:'row'},h('div',{class:'grow'},h('b',{},'Stock health'),h('div',{class:'mute'},fmt(t.total-t.out_now)+' of '+fmt(t.total)+' variations in stock')),h('div',{style:'width:260px'},bar(pct)),h('b',{style:'color:var(--blue);font-size:22px'},pct+'%'))),
    me.role==='admin'&&s.smart.total?h('div',{class:'card'},h('div',{class:'row'},h('div',{class:'grow'},h('b',{},'Smart matching'),h('div',{class:'mute'},fmt(s.smart.ok)+' of '+fmt(s.smart.total)+' SKUs understood · '+fmt(s.smart.total-s.smart.ok)+' need your help')),h('button',{class:'btn ghost',onclick:()=>go('map')},'Open Mapping'))):null,h('div',{class:'card'},h('h2',{},'Stores'),h('div',{class:'scroll'},h('table',{},h('tr',{},h('th',{},'Store'),...['Variations','Out now','Out today','In today'].map(x=>h('th',{class:'n'},x)),h('th',{},'In stock')),rows))),
    h('div',{class:'card'},h('h2',{},'Today’s activity'),actTable(a)),
    h('p',{class:'mute'},'Counts use each store’s saved product list. Sales on OnBuy change stock after the list was saved, so refresh a store on the Stores page now and then.'))}

function stockView(){
  const sku=h('input',{class:'grow',placeholder:'Type a product like PVCC_18x18_Teal, or any part of a SKU'}),qty=h('input',{type:'number',min:'1',value:'10',style:'width:90px'}),
    res=h('div'),box=h('div'),sum=h('div');
  async function run(fresh){busy(true);res.replaceChildren(h('p',{class:'mute'},fresh?'Downloading products from OnBuy… this can take a while.':'Searching…'));
    try{const d=await api('/api/search',{sku:sku.value,fresh});res.replaceChildren(...(d.understood?[h('div',{class:'card',style:'padding:12px 20px'},h('b',{},'Understood as: '),'Product '+d.understood.product+' · '+d.understood.size+' · '+d.understood.colour)]:[]),...d.stores.map(card))}catch(e){res.replaceChildren(h('p',{class:'err'},e.message))}busy(false)}
  function card(s){
    if(s.error)return h('div',{class:'card'},h('h2',{},s.store),h('p',{class:'err'},'Could not load: '+s.error));
    const cbs=[];const rows=s.items.map(i=>{const cb=h('input',{type:'checkbox',checked:!i.extra});cb.dataset.store=s.store;cb.dataset.sku=i.sku;cbs.push(cb);
      return h('label',{class:'item'},cb,i.image?h('img',{class:'thumb',src:i.image,loading:'lazy',alt:''}):h('div',{class:'thumb'},(i.sku||'?')[0]),
        h('div',{class:'grow'},h('div',{class:'mono'},i.sku),h('div',{class:'mute'},i.name)),i.extra?h('span',{class:'badge'},'in a combined pack · not ticked'):null,h('span',{class:'badge '+(i.stock===0?'out':'in')},i.stock===0?'Out':'Stock '+fmt(i.stock)))});
    return h('div',{class:'card'},h('div',{class:'row',style:'margin-bottom:6px'},h('h2',{class:'grow',style:'margin:0'},s.store+' · '+s.items.length+' found'),h('span',{class:'mute'},'of '+fmt(s.total)+' SKUs · list from '+s.loaded),
      s.items.length?h('button',{class:'btn ghost',onclick:()=>{const all=cbs.every(c=>c.checked);cbs.forEach(c=>c.checked=!all)}},'Select / clear'):null),rows.length?rows:h('p',{class:'mute'},'No matching SKU'))}
  async function set(stock){
    const picked={};res.querySelectorAll('input[type=checkbox]:checked').forEach(c=>(picked[c.dataset.store]??=[]).push(c.dataset.sku));
    const n=Object.values(picked).flat().length;if(!n)return alert('Search for a SKU and tick at least one variation.');
    if(!Number.isInteger(stock)||stock<0||!confirm(`Set ${n} listings to stock ${stock}?`))return;
    busy(true);try{const d=await api('/api/update',{stock,picked});
      sum.replaceChildren(h('div',{class:'card'},h('h2',{},'Result'),...d.map(r=>h('p',{class:r.error||r.failed?'err':''},r.store+': '+(r.error?'failed, '+r.error:`${r.sent} updated`+(r.failed?`, ${r.failed} failed (${r.note})`:'')))))); busy(false);await run(false)}
    catch(e){alert('Update failed: '+e.message+'. Search again to check stock.');busy(false)}}
  sku.onkeydown=e=>{if(e.key==='Enter')run(false)};
  if(window.pendingQ){sku.value=window.pendingQ;window.pendingQ='';setTimeout(()=>run(false),50)}
  return h('div',{},h('div',{class:'top'},h('div',{},h('h1',{},'Stock update'),h('div',{class:'mute'},'Search once, tick the variations, then fill or empty them in every store'))),
    h('div',{class:'card bulk'},h('div',{class:'row'},sku,h('button',{class:'btn',onclick:()=>run(false)},'Search all stores'),h('button',{class:'btn ghost',onclick:()=>res.querySelectorAll('input[type=checkbox]').forEach(c=>c.checked=true)},'Select all'),h('button',{class:'btn ghost',onclick:()=>res.querySelectorAll('input[type=checkbox]').forEach(c=>c.checked=false)},'Deselect all')),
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
  const act=async(name,b)=>{try{await api('/api/users/'+encodeURIComponent(name),b);go('users')}catch(e){alert(e.message)}};
  return h('div',{},h('div',{class:'top'},h('div',{},h('h1',{},'Users'),h('div',{class:'mute'},'Each person signs in with their own password'))),
    h('div',{class:'card'},h('h2',{},'Add a user'),h('div',{class:'row'},u,em,p,r,h('button',{class:'btn',onclick:async()=>{try{await api('/api/users',{username:u.value,email:em.value,password:p.value,role:r.value});go('users')}catch(e){alert(e.message)}}},'Add user'))),
    h('div',{class:'card scroll'},h('table',{},h('tr',{},...['User','Email','Role','Status','Created',''].map(t=>h('th',{},t))),...list.map(x=>h('tr',{},h('td',{},h('b',{},x.username)),h('td',{},x.email),h('td',{},x.role),
      h('td',{},h('span',{class:'badge '+(x.active?'in':'out')},x.active?'Active':'Disabled')),h('td',{class:'mute'},x.created),
      h('td',{},h('div',{class:'row'},h('button',{class:'btn ghost',onclick:()=>{const e=prompt('Email for '+x.username,x.email||'');if(e)act(x.username,{email:e})}},'Edit email'),h('button',{class:'btn ghost',onclick:()=>{const pw=prompt('New password for '+x.username+' (8+ characters)');if(pw)act(x.username,{password:pw})}},'Reset password'),
        x.username===me.user?null:h('button',{class:'btn ghost',onclick:()=>act(x.username,{active:!x.active})},x.active?'Disable':'Enable'))))))))}
async function prodView(){
  const rows=await api('/api/catalog'),panel=h('div'),tree={};rows.forEach(r=>((tree[r.main]??={})[r.sub]??=[]).push(r));
  const pct=r=>r.n?Math.round((r.n-r.out)/r.n*100):null,col=p=>p>=70?'var(--green)':p>=40?'var(--amber)':'var(--red)';
  async function open(r){panel.replaceChildren(h('p',{class:'mute'},'Loading…'));
    const g=await api('/api/grid?code='+encodeURIComponent(r.code)),num=(a,b)=>a.localeCompare(b,undefined,{numeric:true}),sizes=[...new Set(g.map(x=>x.size))].sort(num),cols=[...new Set(g.map(x=>x.colour))].sort(),m={};g.forEach(x=>m[x.size+'|'+x.colour]=x);let i=0;
    const cell=(s,c,k)=>{const x=m[s+'|'+c];if(!x)return h('td',{});const p=Math.round((x.n-x.out)/x.n*100);
      return h('td',{},h('div',{class:'hm',style:`--c:${p>=70?'#12805c':p>=40?'#b7791f':'#c43d2e'};animation-delay:${k*18}ms`,title:`${r.name||r.code} · ${s} · ${c}\n${x.out} of ${x.n} out of stock. Click to open.`,onclick:()=>{window.pendingQ=[r.code,s,c].join(' ');go('stock')}},x.out?x.out+'/'+x.n:'✓'))};
    panel.replaceChildren(h('div',{class:'card'},h('div',{class:'row'},h('h2',{class:'grow',style:'margin:0'},(r.name||r.code)+' · size and colour'),h('button',{class:'btn',onclick:()=>{window.pendingQ=r.code;go('stock')}},'Open all in Stock update')),
      h('p',{class:'mute'},'Green: in stock. Red: mostly out. The number is how many variations are out. Click a square to open exactly that size and colour.'),
      g.length?h('div',{class:'scroll'},h('table',{class:'hmt'},h('tr',{},h('th',{},''),...cols.map(c=>h('th',{},c))),...sizes.map(s=>h('tr',{},h('th',{},s),...cols.map(c=>cell(s,c,i++)))))):h('p',{class:'mute'},'No listings found for this product yet.')));
    panel.scrollIntoView({behavior:'smooth',block:'start'})}
  const edit=async r=>{const name=prompt('Product name',r.name||'');if(!name)return;const main=prompt('Main category (e.g. Rugs)',r.main==='Uncategorised'?'':r.main);const sub=prompt('Sub category (e.g. Shaggy Rugs)',r.sub==='Other'?'':r.sub);
    try{await api('/api/catalog',{code:r.code,name,main,sub});go('prod')}catch(e){alert(e.message)}};
  const card=r=>{const p=pct(r);return h('div',{class:'pc',onclick:()=>open(r)},h('div',{class:'row'},h('b',{class:'grow'},r.name||'Unnamed product'),h('span',{class:'badge mono'},r.code)),
    h('div',{class:'bar',style:'margin:12px 0 6px'},h('i',{style:`width:${p||0}%;background:${p==null?'var(--line)':col(p)}`})),
    h('div',{class:'row'},h('span',{style:'font-weight:700;color:'+(p==null?'var(--mute)':col(p))},p==null?'No listings':p+'% in stock'),h('span',{class:'mute grow',style:'text-align:right'},r.n?r.out+' of '+r.n+' out':''),
      me.role==='admin'?h('button',{class:'btn ghost',style:'padding:4px 10px',onclick:e=>{e.stopPropagation();edit(r)}},'Edit'):null))};
  const add=h('button',{class:'btn ghost',onclick:()=>{const code=prompt('Short SKU code (e.g. MD)');if(code)edit({code,name:'',main:'',sub:''})}},'Add product');
  return h('div',{},h('div',{class:'top'},h('div',{},h('h1',{},'Products'),h('div',{class:'mute'},'Browse by category, see stock health, then open a size and colour')),me.role==='admin'?add:null),panel,
    ...Object.entries(tree).map(([main,subs])=>h('div',{class:'card'},h('h2',{},main),...Object.entries(subs).map(([sub,items])=>h('div',{style:'margin-bottom:18px'},h('div',{class:'mute',style:'margin-bottom:10px;font-weight:600'},sub),h('div',{class:'pgrid'},items.map(card)))))))}

async function prodView(){
  const rows=await api('/api/catalog'),panel=h('div'),tree={};rows.forEach(r=>((tree[r.main]??={})[r.sub]??=[]).push(r));
  const pct=r=>r.n?Math.round((r.n-r.out)/r.n*100):null,col=p=>p>=70?'var(--green)':p>=40?'var(--amber)':'var(--red)';
  async function open(r){panel.replaceChildren(h('p',{class:'mute'},'Loading…'));
    const g=await api('/api/grid?code='+encodeURIComponent(r.code)),num=(a,b)=>a.localeCompare(b,undefined,{numeric:true}),sizes=[...new Set(g.map(x=>x.size))].sort(num),cols=[...new Set(g.map(x=>x.colour))].sort(),m={};g.forEach(x=>m[x.size+'|'+x.colour]=x);let i=0;
    const cell=(s,c,k)=>{const x=m[s+'|'+c];if(!x)return h('td',{});const p=Math.round((x.n-x.out)/x.n*100);
      return h('td',{},h('div',{class:'hm',style:`--c:${p>=70?'#12805c':p>=40?'#b7791f':'#c43d2e'};animation-delay:${k*18}ms`,title:`${r.name||r.code} · ${s} · ${c}\n${x.out} of ${x.n} out of stock. Click to open.`,onclick:()=>{window.pendingQ=[r.code,s,c].join(' ');go('stock')}},x.out?x.out+'/'+x.n:'✓'))};
    panel.replaceChildren(h('div',{class:'card'},h('div',{class:'row'},h('h2',{class:'grow',style:'margin:0'},(r.name||r.code)+' · size and colour'),h('button',{class:'btn',onclick:()=>{window.pendingQ=r.code;go('stock')}},'Open all in Stock update')),
      h('p',{class:'mute'},'Green: in stock. Red: mostly out. The number is how many variations are out. Click a square to open exactly that size and colour.'),
      g.length?h('div',{class:'scroll'},h('table',{class:'hmt'},h('tr',{},h('th',{},''),...cols.map(c=>h('th',{},c))),...sizes.map(s=>h('tr',{},h('th',{},s),...cols.map(c=>cell(s,c,i++)))))):h('p',{class:'mute'},'No listings found for this product yet.')));
    panel.scrollIntoView({behavior:'smooth',block:'start'})}
  const edit=async r=>{const name=prompt('Product name',r.name||'');if(!name)return;const main=prompt('Main category (e.g. Rugs)',r.main==='Uncategorised'?'':r.main);const sub=prompt('Sub category (e.g. Shaggy Rugs)',r.sub==='Other'?'':r.sub);
    try{await api('/api/catalog',{code:r.code,name,main,sub});go('prod')}catch(e){alert(e.message)}};
  const card=r=>{const p=pct(r);return h('div',{class:'pc',onclick:()=>open(r)},h('div',{class:'row'},h('b',{class:'grow'},r.name||'Unnamed product'),h('span',{class:'badge mono'},r.code)),
    h('div',{class:'bar',style:'margin:12px 0 6px'},h('i',{style:`width:${p||0}%;background:${p==null?'var(--line)':col(p)}`})),
    h('div',{class:'row'},h('span',{style:'font-weight:700;color:'+(p==null?'var(--mute)':col(p))},p==null?'No listings':p+'% in stock'),h('span',{class:'mute grow',style:'text-align:right'},r.n?r.out+' of '+r.n+' out':''),
      me.role==='admin'?h('button',{class:'btn ghost',style:'padding:4px 10px',onclick:e=>{e.stopPropagation();edit(r)}},'Edit'):null))};
  const add=h('button',{class:'btn ghost',onclick:()=>{const code=prompt('Short SKU code (e.g. MD)');if(code)edit({code,name:'',main:'',sub:''})}},'Add product');
  return h('div',{},h('div',{class:'top'},h('div',{},h('h1',{},'Products'),h('div',{class:'mute'},'Browse by category, see stock health, then open a size and colour')),me.role==='admin'?add:null),panel,
    ...Object.entries(tree).map(([main,subs])=>h('div',{class:'card'},h('h2',{},main),...Object.entries(subs).map(([sub,items])=>h('div',{style:'margin-bottom:18px'},h('div',{class:'mute',style:'margin-bottom:10px;font-weight:600'},sub),h('div',{class:'pgrid'},items.map(card)))))))}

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
async function mapView(){
  const d=await api('/api/mapping');const pct=d.total?Math.round(d.ok/d.total*100):0;
  const say=(t,c)=>h('span',{class:c||'mute'},t);
  const run=async(btn,f)=>{btn.disabled=true;const old=btn.textContent;btn.textContent='Saving…';try{await f();go('map')}catch(e){alert(e.message);btn.disabled=false;btn.textContent=old}};
  const file=h('input',{type:'file',accept:'.csv,text/csv',hidden:true}),msg=h('p',{class:'mute'});
  file.onchange=async()=>{if(!file.files[0])return;msg.textContent='Reading the file…';try{const r=await api('/api/mapping/records',{csv:await file.files[0].text()});msg.textContent=`Linked ${fmt(r.rows)} SKUs and learned ${fmt(r.learned)} new colour codes.`;setTimeout(()=>go('map'),1800)}catch(e){msg.textContent=e.message}};
  const teach=h('div',{class:'card'},h('h2',{},'Teach it from your records file'),
    h('p',{class:'mute'},'Upload the SKU records file from your other system. It has the columns SKU Code and Product SKU. The system links each SKU to its product, size and colour, and learns the colour codes (like TE = Teal).'),
    h('div',{class:'row'},h('button',{class:'btn',onclick:()=>file.click()},'Upload records file (CSV)'),file),msg);
  const colRows=d.unknown.map(u=>{const inp=h('input',{placeholder:'Colour name',style:'width:150px'}),save=h('button',{class:'btn'},'Save'),keep=h('button',{class:'btn ghost',title:'It is already a proper name'},'Keep as it is');
    save.onclick=()=>run(save,()=>api('/api/mapping/word',{kind:'colour',alias:u.tok,name:inp.value}));
    keep.onclick=()=>run(keep,()=>api('/api/mapping/word',{kind:'colour',alias:u.tok,name:u.tok[0].toUpperCase()+u.tok.slice(1)}));
    return h('tr',{},h('td',{},h('b',{class:'mono'},u.tok.toUpperCase())),h('td',{class:'n'},fmt(u.n)),h('td',{class:'mono mute'},u.sample),
      h('td',{},h('div',{class:'row'},inp,...u.ideas.map(i=>h('button',{class:'btn ghost',onclick:()=>inp.value=i},i)),save,keep)))});
  const colours=h('div',{class:'card scroll'},h('h2',{},'Colour codes to confirm ('+d.unknown.length+')'),
    d.unknown.length?[h('p',{class:'mute'},'Type what each code means once. Every SKU that uses it is understood from then on. Words that are already real names, like Milo, can be kept as they are.'),
      h('table',{},h('tr',{},h('th',{},'Code'),h('th',{class:'n'},'SKUs'),h('th',{},'Example'),h('th',{},'Means')),colRows)]:h('p',{class:'mute'},'Nothing to confirm.'));
  const irr=d.irregular.map(s=>{const f=n=>h('input',{placeholder:n,style:'width:110px'}),p=f('Product code'),z=f('Size e.g. 18x18'),c=f('Colour'),b=h('button',{class:'btn'},'Save');
    b.onclick=()=>run(b,()=>api('/api/mapping/sku',{sku:s,prod:p.value,size:z.value,colour:c.value}));
    return h('tr',{},h('td',{class:'mono'},s),h('td',{},h('div',{class:'row'},p,z,c,b)))});
  const odd=d.irregular.length?h('div',{class:'card scroll'},h('h2',{},'SKUs it could not read ('+d.irregular.length+')'),h('p',{class:'mute'},'Tell it what each one is. Only the product code is needed.'),h('table',{},irr)):null;
  const pRows=d.products.map(p=>{const n=h('input',{value:p.name,placeholder:'Product name',style:'width:230px'}),b=h('button',{class:'btn ghost'},'Save name');
    b.onclick=()=>run(b,()=>api('/api/mapping/word',{kind:'product',alias:p.code,name:n.value}));
    return h('tr',{},h('td',{},h('b',{class:'mono'},p.code)),h('td',{class:'n'},fmt(p.n)),h('td',{class:'mono mute'},p.sample),h('td',{},h('div',{class:'row'},n,b)))});
  const nc=h('input',{placeholder:'Short code, e.g. MD',style:'width:140px'}),nn=h('input',{placeholder:'Name, e.g. Microfiber Duvet',style:'width:240px'}),nb=h('button',{class:'btn'},'Add product');
  nb.onclick=()=>run(nb,()=>api('/api/mapping/word',{kind:'product',alias:nc.value,name:nn.value}));
  const prods=h('div',{class:'card scroll'},h('h2',{},'Products'),h('p',{class:'mute'},'Give each short code a name, so people can search for it in words (for example “velvet cushion cover teal 18x18”). A brand-new product? Add its short code and name below, then describe any odd SKUs above.'),
    h('div',{class:'row',style:'margin-bottom:14px'},nc,nn,nb),h('table',{},h('tr',{},h('th',{},'Code'),h('th',{class:'n'},'SKUs'),h('th',{},'Example'),h('th',{},'Name')),pRows));
  const wRows=d.words.map(w=>h('tr',{},h('td',{},w.kind),h('td',{class:'mono'},w.alias),h('td',{},w.canon),h('td',{class:'mute'},w.src),h('td',{},h('button',{class:'btn ghost',onclick:e=>run(e.target,()=>api('/api/mapping/word/delete',{kind:w.kind,alias:w.alias}))},'Remove'))));
  const ig=h('input',{placeholder:'Word to ignore, e.g. a store code',style:'width:240px'}),ib=h('button',{class:'btn ghost'},'Ignore this word');
  ib.onclick=()=>run(ib,()=>api('/api/mapping/word',{kind:'ignore',alias:ig.value}));
  const dict=h('div',{class:'card scroll'},h('h2',{},'What it has learned ('+d.words.length+')'),h('div',{class:'row',style:'margin-bottom:12px'},ig,ib),
    d.words.length?h('table',{},h('tr',{},...['Type','Code','Means','Learned from',''].map(t=>h('th',{},t))),wRows):h('p',{class:'mute'},'Nothing yet.'));
  return h('div',{},h('div',{class:'top'},h('div',{},h('h1',{},'Mapping'),h('div',{class:'mute'},'Teach the system what your SKUs mean'))),
    h('div',{class:'card'},h('div',{class:'row'},h('div',{class:'grow'},h('b',{},'Understood automatically'),h('div',{class:'mute'},fmt(d.ok)+' of '+fmt(d.total)+' SKUs have a product, size and colour')),h('div',{style:'width:260px'},h('div',{class:'bar'},h('i',{style:'width:'+pct+'%'}))),h('b',{style:'color:var(--blue);font-size:22px'},pct+'%'),(()=>{const r=h('button',{class:'btn ghost',title:'Read every SKU again with the latest rules'},'Re-check all SKUs');r.onclick=()=>run(r,()=>api('/api/mapping/reparse',{}));return r})())),
    teach,colours,odd,prods,dict)}
boot();
</script></html>
'''
