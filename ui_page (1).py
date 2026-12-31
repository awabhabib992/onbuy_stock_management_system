PAGE = r'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>OnCommerce Manager</title>
<link rel="icon" href="/studio-assets/mark.svg"><style>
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
.who::after{content:"© OnCommerce Manager. All rights reserved.";display:block;margin-top:10px;font-size:12px;color:var(--mute)}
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
@font-face{font-family:Inter;src:url(/studio-assets/inter.woff2) format('woff2');font-display:swap}
:root[data-theme=light],:root:not([data-theme]){--bg:#f6f7fb;--line:#e4e6ef;--ink:#191b32;--mute:#697188;--blue:#6844e9;--blue2:#f1edff;--green:#10815d;--red:#c13c50}
body{font:14px/1.55 Inter,system-ui,sans-serif;letter-spacing:-.015em}
.shell{grid-template-columns:236px minmax(0,1fr)}
.shell>aside{padding:28px 16px 20px;overflow:auto}
.brand{line-height:1.2;letter-spacing:-.04em;font-size:18px;gap:10px}
.brand span{margin-top:3px;font-size:12px;letter-spacing:.12em;text-transform:uppercase;font-weight:620;color:var(--blue)}
.navLabel{margin:19px 12px 13px;color:var(--mute);font-size:11px;font-weight:660;letter-spacing:.12em;text-transform:uppercase}
nav a{font-weight:530;padding:12px;transition:.2s;margin-bottom:5px}
nav a[data-k=create]{background:#6844e9;color:white;margin:18px 0;box-shadow:0 4px 10px #6844e925}
nav a:hover{transform:translateX(2px)}
main{padding:34px 3.1%;max-width:1530px;margin:auto;margin-top:0;min-width:0}
main>*{animation:up .25s both}h1{background:none;color:var(--ink);letter-spacing:-.045em;font-weight:710;line-height:1.35;margin-bottom:5px}h2{letter-spacing:-.03em;font-weight:660}
.mute,small,.hintLine{font-size:13px;color:var(--mute)}
.card,.pc,.kpi{border-radius:16px;border:1px solid var(--line);box-shadow:0 2px 6px #1c185006;background:var(--card);min-width:0}
.card{padding:22px;margin-bottom:20px}
.btn,select,input,.chip{border-radius:9px;font-size:14px;max-width:100%;min-width:0}
.btn{transition:.18s;font-weight:570}.btn:hover{filter:brightness(.95);transform:translateY(-1px)}
.btn.ghost{background:var(--card);border:1px solid var(--line);color:var(--ink)}
.btn.ghost:hover{color:var(--blue);border-color:var(--blue)}
.btn:focus-visible,input:focus,select:focus{outline:3px solid var(--blue2);border-color:var(--blue)}
.seg{background:var(--bg);padding:3px;gap:3px}.seg button{border-radius:7px;font-size:13px;font-weight:570}
.seg button.on{background:var(--card);box-shadow:0 1px 5px #18103819;color:var(--blue)}
th{font-weight:600;font-size:11px;white-space:nowrap}td{font-size:13px;padding:14px 9px}tr:last-child td{border:0}
.clickRow{cursor:pointer}.clickRow:hover{background:var(--blue2)}
.metrics,.graphs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.metric{padding:18px}.metric .row{font-size:13px;font-weight:560;gap:9px}
.metricIcon{display:grid;place-items:center;width:34px;height:34px;color:var(--accent);border-radius:10px;background:color-mix(in srgb,var(--accent) 10%,transparent)}
.metric strong,.wheel strong{display:block;font-size:clamp(21px,2vw,32px);letter-spacing:-.055em;margin:12px 0 2px;overflow-wrap:anywhere}
.metric small,.hintLine{font-size:12px}
.graphs{grid-template-columns:minmax(0,2fr) minmax(265px,1fr)}
.graphs .chart{margin:25px 0 10px;max-width:none}.graphs .row h2{margin:0;min-width:120px}
.wheel{display:grid;place-items:center;width:143px;height:143px;margin:15px auto;border-radius:50%;background:conic-gradient(#714aeb var(--pct),var(--line) 0)}
.wheel>div{display:grid;align-content:center;text-align:center;background:var(--card);border-radius:50%;width:118px;height:118px}
.wheel strong{margin:0}.lineStat{display:flex;justify-content:space-between;gap:10px;font-size:13px;padding:4px 0}
.mono{overflow-wrap:anywhere}.grow{min-width:min(180px,100%)}
.entry{min-height:100dvh;padding:22px;display:grid;grid-template-columns:1fr 1.12fr;background:var(--card)}
.formPanel{display:flex;flex-direction:column;padding:26px 9%;align-items:center;justify-content:space-between;gap:32px}
.formPanel>.brand{align-self:flex-start;padding:0}
.formPanel .card{padding:0;width:min(390px,100%);background:none;border:0;box-shadow:none}
.formPanel .card>.brand{display:none}.formPanel h2{font-size:34px;letter-spacing:-.055em;margin:0}
.formPanel p{margin:4px 0 26px;font-size:14px}
.formPanel label{display:block;font-weight:570;margin:18px 0 0}
.formPanel input{width:100%;padding:14px;border:1px solid var(--line);margin:7px 0;background:var(--bg)}
.formPanel .pw{display:block;margin:0}.formPanel .pw input{padding-right:45px}
.formPanel .btn{padding:14px;box-shadow:0 5px 14px #6944e923}.formPanel a{color:var(--blue);font-weight:560;text-decoration:none}
.formPanel .btn+p{text-align:center;margin-top:12px}.credit{color:var(--mute);font-size:13px;letter-spacing:.01em}
.scene{isolation:isolate;border-radius:28px;background:radial-gradient(circle at 45% 34%,#ae93ff 0,#8361f3 36%,#5931cf 72%,#3d2299);color:white;display:flex;flex-direction:column;justify-content:center;align-items:center;position:relative;overflow:hidden;text-align:center;padding:42px 20px}
.scene:before{content:'';position:absolute;inset:0;background-image:radial-gradient(#ffffff50 1px, transparent 1.3px);background-size:24px 24px;mask-image:linear-gradient(black,transparent 85%);z-index:-1}
.scene img{width:100%;max-width:690px;filter:drop-shadow(0 22px 30px #37178f66);animation:drift 6s ease-in-out infinite}
.orbit{position:absolute;width:74%;aspect-ratio:1;top:39%;transform:translateY(-50%);border:1px solid #fff3;border-radius:50%;box-shadow:0 0 0 65px #ffffff0a,0 0 0 137px #ffffff09;z-index:-1}
.scene h1{font-size:clamp(38px,4.1vw,70px);line-height:1.08;color:white;margin:12px 0}
.scene p{color:#e6dfff;font-size:16px}
.tile{position:absolute;padding:12px 16px;background:#ffffffed;color:#422698;border-radius:14px;box-shadow:0 10px 35px #331c9029;font-weight:600;display:flex;align-items:center;gap:9px}
.t1{top:23%;left:9%;transform:rotate(-8deg)}.t2{right:10%;top:19%;transform:rotate(9deg)}.t3{right:6%;top:52%;transform:rotate(-5deg)}
@keyframes drift{50%{transform:translateY(-7px)}}
@media(max-width:1170px){.metrics{grid-template-columns:repeat(2,minmax(0,1fr));margin-bottom:18px}.metric{margin:0}.graphs{grid-template-columns:minmax(0,1.6fr) minmax(220px,1fr)}}
@media(max-width:900px){.shell{display:block}.shell>aside{height:auto;position:static;display:grid;grid-template-columns:1fr auto;padding:16px;border:0;border-bottom:1px solid var(--line);overflow:visible}.shell .brand{padding:0}.who{margin:0;padding:0;border:0;display:flex;gap:10px;align-items:center}.who .grow,.navLabel{display:none}nav{grid-column:1/-1;grid-row:2;display:flex;overflow:auto;margin-top:15px;gap:6px}nav a,nav a[data-k=create]{flex:none;margin:0;padding:9px 12px;gap:7px;font-size:13px}main{padding:20px 16px}.scene{display:none}.entry{display:block;padding:0}.formPanel{min-height:100dvh;padding:32px 7%;background:radial-gradient(ellipse at top right,var(--blue2),transparent 55%)}}
@media(max-width:680px){.graphs,.kpis,.pgrid{display:block}.pc,.kpi{margin-bottom:12px}.card{padding:16px}.metric{padding:12px}.metric .row{gap:5px;font-size:12px}.metricIcon{width:26px;height:26px}.metricIcon svg.i{width:15px}.metrics{gap:10px}.metric small{font-size:11px}.graphs .chart{margin-top:18px}.top{align-items:start}.bulk{position:static}.row input.grow{width:100%;flex-basis:100%}.store-card .item{flex-wrap:wrap}input,select{font-size:16px}.scroll{max-width:100%}.card .seg{max-width:100%;overflow:auto}.card .grow{min-width:min(140px,100%)}.drw{max-width:100vw}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
.who .grow{min-width:80px}.who a{white-space:nowrap;text-decoration:none;color:var(--blue)}
@media(max-width:900px){.who::after{display:none}.shell>aside{grid-template-columns:minmax(0,1fr) auto}.shell nav{flex-wrap:wrap}.shell nav a,.shell nav a[data-k=create]{font-size:12px;padding:7px 9px}.shell nav svg.i{width:15px;height:15px}.shell .brand{font-size:16px}.shell .brand img{width:34px}.who{font-size:12px}}
@media(max-width:600px){.top>.row select{font-size:13px;padding:9px 6px}.top>.row{gap:6px}.top>.row .btn{padding:9px;font-size:13px}.graphs .ct{font-size:18px}.graphs .chart{overflow:visible}.shell nav{gap:4px}}
 .inventoryFilters{margin-top:14px}.inventoryFilters select{flex:1;min-width:130px}
.inventoryStats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:0 0 18px}
.inventoryStats>div{padding:16px;background:var(--card);border:1px solid var(--line);border-radius:13px;overflow-wrap:anywhere}
.inventoryStats strong{display:block;font-size:clamp(20px,1.8vw,28px);letter-spacing:-.04em}
.salesStats{margin-top:10px}.salesStats>div{background:var(--bg);border:none}.salesStats>div:nth-child(2){background:var(--blue2);color:var(--blue)}
.inventoryRow{display:grid;grid-template-columns:24px 48px minmax(0,2fr) minmax(0,1fr) auto;gap:12px;align-items:center;cursor:pointer;padding:15px 6px;border-top:1px solid var(--line);overflow-wrap:anywhere}
.inventoryRow small{display:block}.inventoryRow input{accent-color:var(--blue);width:18px;height:18px}
.inventoryRow:has(input:checked){background:var(--blue2)}.inventoryRow .metricIcon{color:var(--blue);background:var(--blue2)}
.inventoryList>.row{margin-bottom:14px}.stockActions{position:sticky;bottom:12px;z-index:3;padding:16px 20px;background:var(--card);border:1px solid var(--line);border-radius:16px;box-shadow:0 9px 35px #24204821}
.stockActions b{flex:1}.stockActions input{width:110px}
@media(max-width:1000px){.inventoryStats{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:640px){.inventoryStats{gap:7px}.inventoryStats>div{padding:10px}.inventoryStats small{font-size:11px}.inventoryRow{grid-template-columns:22px 1fr auto;gap:7px}.inventoryRow>:nth-child(2){display:none}.inventoryRow>:nth-child(4){grid-column:2}.inventoryRow>:last-child{grid-column:3;grid-row:1}.stockActions{padding:10px}.stockActions button{font-size:13px;flex:1;padding:11px 6px}.stockActions b{min-width:45%}}
@media(max-width:640px){
.stockWorkspace .stockActions{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;align-items:center}
.stockActions input,.stockActions button{width:100%;min-width:0}
.inventoryList>.row:first-child{display:grid;grid-template-columns:1fr auto;gap:8px}
.inventoryList>.row:first-child h2{grid-column:1/-1;margin:0}
}
:root[data-theme=ocean]{--bg:#eff7fd;--card:#fff;--side:#fff;--ink:#102e51;--mute:#526f88;--line:#d4e5f3;--blue:#086bb6;--blue2:#e0f1ff}
:root[data-theme=rose]{--bg:#fff5f8;--card:#fff;--side:#fffbfc;--ink:#3e1d31;--mute:#7f576a;--line:#f1dce6;--blue:#b32970;--blue2:#fce5f1}
:root[data-theme=forest]{--bg:#f0f7f2;--card:#fff;--side:#fcfffd;--ink:#123f32;--mute:#577466;--line:#d9e9e1;--blue:#14745d;--blue2:#daf5e9}
:root[data-theme=midnight]{color-scheme:dark;--bg:#0c1222;--card:#151f36;--side:#111a2e;--ink:#f1f5ff;--mute:#adbdd9;--line:#293956;--blue:#8ab4ff;--blue2:#1c345a;--green:#61d5b5;--green2:#164439;--red:#ff9ca7;--red2:#522634}
.sw-ocean{background:#086bb6}.sw-rose{background:#b32970}.sw-forest{background:#14745d}.sw-midnight{background:#172542}
.tmenu{max-height:min(450px,85vh);overflow-y:auto}
:root[data-theme] nav a[data-k=create],:root[data-theme] .btn:not(.ghost):not(.red):not(.green){background:var(--blue);color:var(--card)}
.shell{transition:grid-template-columns .22s ease}
.shell>aside{position:sticky}
.railToggle{position:absolute;top:32px;right:9px;display:grid;place-items:center;width:30px;height:30px;border:1px solid var(--line);border-radius:8px;color:var(--mute);background:var(--card);cursor:pointer}
.railToggle:hover{color:var(--blue);background:var(--blue2)}
.shell>aside>.brand{gap:7px;font-size:16px;padding-left:0}
.shell>aside>.brand img{width:34px}
@media(min-width:901px){
.shell.compact{grid-template-columns:76px minmax(0,1fr)}
.compact>aside{padding:18px 12px;align-items:center}
.compact .brand{padding:0 0 14px}.compact .brand div,.compact .navLabel,.compact .who::after,.compact .who .grow{display:none}
.compact nav{width:100%}.compact nav a{font-size:0;justify-content:center;gap:0;padding:12px 0}
.compact .railToggle{position:static;margin-bottom:10px}.compact .railToggle svg{transform:rotate(180deg)}
.compact .who{padding:12px 0 0;text-align:center;font-size:12px}.compact .who .row{justify-content:center;margin-bottom:8px}
}
@media(max-width:900px){
.shell>aside{position:static}.railToggle{position:static;grid-column:1;grid-row:1}.shell>aside>.brand{margin-left:38px;grid-row:1;grid-column:1}.shell .who{grid-row:1;grid-column:2}.compact nav{display:none}
}
@media(max-width:375px){.shell>aside>.brand img{display:none}}
</style><div id=app></div>
<script>
const $=s=>document.querySelector(s);
const h=(t,a={},...k)=>{const e=document.createElement(t);for(const[x,v]of Object.entries(a)){if(x==='class')e.className=v;else if(x.startsWith('on'))e[x]=v;else if(v!==false&&v!=null)e.setAttribute(x,v===true?'':v)}e.append(...k.flat().filter(x=>x!=null&&x!==false));return e};
const ic=p=>{const s=h('span');s.innerHTML='<svg class=i viewBox="0 0 24 24">'+p+'</svg>';return s.firstChild};
const EYE='<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',EYEOFF='<path d="M3 3l18 18M10.6 6.1A9.6 9.6 0 0112 5c6 0 10 7 10 7a17 17 0 01-3.2 3.9M6.6 6.7C3.7 8.6 2 12 2 12s4 7 10 7a9.7 9.7 0 004.3-1"/><path d="M9.9 9.9a3 3 0 004.2 4.2"/>';
const ICONS={add:'<path d="M12 5v14M5 12h14"/>',ord:'<path d="M6 2h12l2 5H4zM4 7v13h16V7M9 12h6"/>',ana:'<path d="M4 20V10M10 20V4M16 20v-8M22 20H2"/>',prod:'<path d="M4 6h16M4 12h16M4 18h10"/>',dash:'<rect x="3" y="3" width="7" height="9" rx="1"/><rect x="14" y="3" width="7" height="5" rx="1"/><rect x="14" y="12" width="7" height="9" rx="1"/><rect x="3" y="16" width="7" height="5" rx="1"/>',stock:'<path d="M21 8l-9-5-9 5v8l9 5 9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/>',act:'<path d="M3 12h4l3-8 4 16 3-8h4"/>',rep:'<path d="M12 3v12m0 0l-4-4m4 4l4-4M4 21h16"/>',users:'<circle cx="9" cy="8" r="4"/><path d="M2 21c0-4 3-6 7-6s7 2 7 6M17 4a4 4 0 010 8M22 21c0-3-2-5-4-5.5"/>'};
const store=(k,v)=>{try{if(v===undefined)return JSON.parse(localStorage.getItem('ui:'+k));if(v===null)localStorage.removeItem('ui:'+k);else localStorage.setItem('ui:'+k,JSON.stringify(v))}catch{return null}};
let _st;addEventListener('scroll',()=>{clearTimeout(_st);_st=setTimeout(()=>store('scroll:'+(location.hash.slice(1)||'dash'),scrollY),200)});
const THEMES={light:'Light',dark:'Dark',aurora:'Aurora',sunset:'Sunset',emerald:'Emerald',ocean:'Ocean',rose:'Rose',forest:'Forest',midnight:'Midnight'};
let themeUser='';
const themeKey=()=> 'oncommerce:theme:'+themeUser;
const mq=matchMedia('(prefers-color-scheme:dark)'),getMode=()=>{try{return themeUser?localStorage.getItem(themeKey()):null}catch{return null}};   // nothing saved = follow the browser
const applyTheme=()=>{const m=getMode();document.documentElement.dataset.theme=THEMES[m]?m:(mq.matches?'dark':'light')};
mq.addEventListener('change',()=>{if(!getMode())applyTheme()});applyTheme();
const PALETTE='<circle cx="12" cy="12" r="9"/><circle cx="8" cy="10.5" r="1.2"/><circle cx="12" cy="7.5" r="1.2"/><circle cx="16" cy="10.5" r="1.2"/><path d="M12 21a2 2 0 010-4h2a3 3 0 003-3"/>';
function themeBtn(cls=''){const b=h('button',{class:'theme '+cls,title:'Choose a theme','aria-haspopup':'menu'},ic(PALETTE));
  b.onclick=e=>{e.stopPropagation();document.querySelectorAll('.tmenu').forEach(x=>x.remove());const cur=getMode()||'auto';
    const m=h('div',{class:'tmenu',role:'menu'},...[['auto','Auto (your browser)'],...Object.entries(THEMES)].map(([k,l])=>h('button',{class:k===cur?'on':'',onclick:()=>{try{k==='auto'?localStorage.removeItem(themeKey()):localStorage.setItem(themeKey(),k)}catch{}applyTheme();m.remove()}},h('i',{class:'sw sw-'+k}),l)));
    const r=b.getBoundingClientRect();m.style.top=Math.max(8,Math.min(innerHeight-460,r.bottom+6))+'px';m.style.left=Math.max(8,Math.min(r.left,innerWidth-196))+'px';document.body.append(m);setTimeout(()=>addEventListener('click',()=>m.remove(),{once:true}),0)};return b}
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
  return h('div',{class:'card'},h('div',{class:'row',style:'margin-bottom:12px'},h('h2',{class:'grow',style:'margin:0'},'Inventory breakdown'),sel,seg),body)}
let me=null;
// Browser copy of the last Dashboard and Orders data. Same day only, per user, removed at sign-out. Buyer names are not stored.
const day=()=>new Date().toDateString();
const keep=(u,d)=>{try{const v=JSON.stringify({day:day(),d},(k,x)=>k==='buyer'?'':x);if(me&&v.length<1500000)localStorage.setItem('cache:'+me.user+':'+u,v);else if(me)localStorage.removeItem('cache:'+me.user+':'+u)}catch{}};
const kept=u=>{try{const v=JSON.parse(localStorage.getItem('cache:'+me.user+':'+u));return v&&v.day===day()?v.d:null}catch{return null}};
const forget=()=>{try{Object.keys(localStorage).filter(k=>k.startsWith('cache:')).forEach(k=>localStorage.removeItem(k))}catch{}};
async function api(u,b){const r=await fetch(u,b===undefined?{}:{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b)});const j=await r.json().catch(()=>({}));
  if(r.status===401&&j.error==='login'&&me){me=null;boot();throw Error('Please sign in again')}if(!r.ok)throw Error(j.error||('Error '+r.status));return j}
const fmt=n=>n==null?'-':Number(n).toLocaleString();
const busy=(on,root=document)=>root.querySelectorAll('button').forEach(b=>b.disabled=on);

async function boot(){
  let j;try{j=await api('/api/me')}catch{j={error:'login'}}
  if(j.setup)return loginView(true);if(j.error)return loginView(false);
  me=j;themeUser=j.user;applyTheme();shell();go(location.hash.slice(1)||'dash');
}
let timer;
function loginView(setup){
  forget();themeUser='';applyTheme();document.querySelectorAll('.tmenu').forEach(x=>x.remove());
  clearInterval(timer);
  const box=h('div',{class:'card'}),msg=h('p',{class:'err'});
  const brand=identity();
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
    render(h('h2',{},'Welcome back'),h('p',{class:'mute'},'Sign in to your OnCommerce workspace.'),note?h('p',{style:'color:var(--green)'},note):null,h('label',{},'Username',u),h('label',{},'Password',p),msg,go,h('p',{},link('Forgot password?',forgot)));u.focus()}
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
  $('#app').replaceChildren(h('div',{class:'entry'},h('section',{class:'formPanel'},identity(),box,h('div',{class:'credit'},'Made by Awab')),
  h('section',{class:'scene'},h('div',{class:'orbit'}),h('img',{src:'/studio-assets/package.svg',alt:''}),h('div',{class:'tile t1'},ic(ICONS.ord),'Orders'),h('div',{class:'tile t2'},ic(ICONS.ana),'Sales'),h('div',{class:'tile t3'},ic(ICONS.stock),'Inventory'),h('h1',{},'All your stores.',h('br'),'One workspace.'),h('p',{},'Listings, orders and stock across OnBuy UK.'))));
  setup?first():signin()}
function identity(){return h('div',{class:'brand'},h('img',{src:'/studio-assets/mark.svg',width:40,alt:''}),h('div',{},h('b',{},'OnCommerce'),h('span',{},'Manager')))}
ICONS.tag='<path d="M3 3h9l10 10-9 9L3 12z"/><circle cx="8" cy="8" r="1"/>';
const ADMIN=['stores','users'];
const VIEWS={dash:['Dashboard','dash',dash],analytics:['Analytics','ana',dash],orders:['Orders','ord',ordersView],prod:['Products','prod',prodView],stock:['Stock Manager','stock',stockView],create:['Listing Manager','add',createView],act:['Activity','act',actView],rep:['Reports','rep',repView],stores:['Stores','stock',storesView],users:['Users','users',usersView]};
function shell(){
  const nav=h('nav',{});for(const[k,[t,i]]of Object.entries(VIEWS)){if(!me.pages.includes(k)||k==='analytics'&&me.pages.includes('dash'))continue;nav.append(h('a',{'data-k':k,onclick:()=>go(k)},ic(ICONS[i]),k==='prod'?'Product Manager':k==='analytics'?'Dashboard':t))}
  nav.querySelectorAll('a').forEach(a=>{a.title=a.textContent;a.setAttribute('aria-label',a.title);a.tabIndex=0;a.onkeydown=e=>{if(e.key==='Enter')a.click()}});
  const key='sidebar:'+me.user+':'+(innerWidth<=900?'mobile':'desktop');
  const toggle=h('button',{class:'railToggle'},ic('<rect x="3" y="4" width="18" height="16" rx="3"/><path d="M10 4v16m6-11-3 3 3 3"/>'));
  function fold(on){
    $('.shell').classList.toggle('compact',on);
    toggle.title=on?'Expand sidebar':'Collapse sidebar';toggle.setAttribute('aria-label',toggle.title);toggle.setAttribute('aria-expanded',String(!on));store(key,on)
  }
  toggle.onclick=()=>fold(!$('.shell').classList.contains('compact'));
  $('#app').replaceChildren(h('div',{class:'shell'},h('aside',{},identity(),toggle,h('div',{class:'navLabel'},'Workspace'),nav,
    h('div',{class:'who'},h('div',{class:'row'},h('div',{class:'grow',style:'cursor:pointer',title:'Your profile and page access',onclick:profile},h('b',{},me.user),h('span',{},me.role)),themeBtn()),h('a',{href:'#',onclick:async e=>{e.preventDefault();await api('/api/logout',{});forget();me=null;boot()}},'Sign out'))),h('main',{id:'main'})));fold(!!store(key))}
async function go(k){if(k==='dash'&&!me.pages.includes(k)&&me.pages.includes('analytics'))k='analytics';
  if(k==='prod'&&!me.pages.includes(k)&&me.pages.includes('stock'))k='stock';
  if(!VIEWS[k]||!me.pages.includes(k))k=me.pages.find(x=>x!=='create')||me.pages[0]||'dash';location.hash=k;
  document.querySelectorAll('nav a').forEach(a=>a.classList.toggle('on',a.dataset.k===k||k==='analytics'&&a.dataset.k==='dash'));
  const m=$('#main');m.replaceChildren(h('p',{class:'mute'},'Loading…'));
  try{const view=await VIEWS[k][2]();if(location.hash!=='#'+k)return;m.replaceChildren(view);setTimeout(()=>scrollTo(0,store('scroll:'+k)||0),300)}catch(e){m.replaceChildren(h('p',{class:'err'},e.message))}}

const countUp=(e,v)=>{v=Number(v)||0;const t0=performance.now();const f=t=>{const k=Math.min((t-t0)/900,1);e.textContent=fmt(Math.round(v*(1-Math.pow(1-k,3))));if(k<1)requestAnimationFrame(f)};requestAnimationFrame(f)};
const kpi=(l,v,c)=>{const b=h('b',{},'0');countUp(b,v);return h('div',{class:'kpi',style:'--c:'+c},h('small',{},l),b)};
const actTable=rows=>h('div',{class:'scroll'},h('table',{},h('tr',{},...['Time','User','Store','SKU','Old','New','Action','Status'].map((t,i)=>h('th',{class:i>3&&i<6?'n':''},t))),
  ...rows.map(r=>h('tr',{},h('td',{},r.ts),h('td',{},r.user),h('td',{},r.store),h('td',{class:'mono'},r.sku),h('td',{class:'n'},fmt(r.old_stock)),h('td',{class:'n'},fmt(r.new_stock)),
  h('td',{},h('span',{class:'badge '+r.action},r.action==='delete'?'Delete listing':r.action==='out'?'Stock out':'Stock in')),h('td',{},h('span',{class:'badge '+(r.status==='ok'?'in':'failed'),title:r.note||''},r.status==='ok'?'Done':'Failed')))),
  rows.length?null:h('tr',{},h('td',{colspan:8,class:'mute'},'No activity yet'))));

const pounds=n=>(n/100).toLocaleString('en-GB',{style:'currency',currency:'GBP'});
function trend(days,values,currency){
 const max=Math.max(1,...values),step=Math.ceil(max/4),w=600,H=178,
 x=i=>58+(days.length===1?260:i*514/(days.length-1)),y=v=>H+10-v/(step*4)*H,
 label=n=>currency?'£'+(n/100).toLocaleString('en-GB',{maximumFractionDigits:2}):fmt(n),
 path=values.map((v,i)=>(i?'L':'M')+x(i)+' '+y(v)).join(' ');
 const svg=sv('svg',{viewBox:'0 0 600 226',class:'chart',role:'img','aria-label':currency?'Daily sales':'Daily orders'},
 sv('defs',{},sv('linearGradient',{id:'fade',x1:0,x2:0,y1:0,y2:1},sv('stop',{offset:'0%','stop-color':'#8762ff','stop-opacity':.32}),sv('stop',{offset:'100%','stop-color':'#8762ff','stop-opacity':.02}))),
 ...[0,1,2,3,4].flatMap(i=>[sv('line',{x1:58,x2:572,y1:y(i*step),y2:y(i*step),stroke:'var(--line)','stroke-dasharray':'4 4'}),sv('text',{x:0,y:y(i*step)+4,class:'ct'},label(i*step))]),
 sv('path',{d:path+'L'+x(days.length-1)+' 188L'+x(0)+' 188Z',fill:'url(#fade)'}),
 sv('path',{d:path,stroke:'var(--blue)','stroke-width':3,fill:'none','stroke-linejoin':'round'}));
 const hover=h('div',{class:'hintLine'},'Daily totals · '+days[0]+' – '+days.at(-1));
 days.forEach((day,i)=>{
   const date=new Date(day+'T12:00:00').toLocaleDateString('en-GB',{day:'numeric',month:'short'});
   if(days.length<=7||i%5===0||i===days.length-1)svg.append(sv('text',{x:x(i),y:215,'text-anchor':'middle',class:'ct'},date));
   const dot=sv('circle',{cx:x(i),cy:y(values[i]),r:4,stroke:'var(--blue)','stroke-width':2,fill:'white'});
   const zone=sv('rect',{x:x(i)-Math.min(40,253/(days.length-1)),y:0,width:Math.min(80,510/(days.length-1)),height:195,fill:'transparent',tabindex:0,'aria-label':date+' '+label(values[i])});
   zone.onfocus=zone.onpointerenter=zone.onclick=()=>{hover.textContent=date+' · '+label(values[i]);dot.setAttribute('r',6)};
   zone.onpointerleave=()=>dot.setAttribute('r',4);
   svg.append(dot,zone)
 });
 return h('div',{},svg,hover)
}
async function dash(){
 const range=h('select',{'aria-label':'Period'},...[[7,'Last 7 days'],[30,'Last 30 days'],[1,'Today']].map(([v,t])=>h('option',{value:v},t)));
 const filter=h('select',{'aria-label':'Dashboard store'},h('option',{value:''},'All stores'),...me.stores.map(n=>h('option',{value:n},n)));
 const body=h('div'),refresh=h('button',{class:'btn ghost'},'Refresh');
 let latest=0,currency=true;
 async function load(force){
  const id=++latest;
  const quick=h('div',{class:'card mute'},'Loading saved inventory…'),sales=h('div',{class:'card mute'},'Updating sales from OnBuy…'),history=h('div');
  if(!body.childElementCount)body.replaceChildren(quick,sales,history);
  const url='/api/performance?days='+range.value;
  let s=kept('/api/stats?quick=1'),data=kept(url),a=[],cat=[],updating=true,draw=()=>{};
  const stat=api('/api/stats?quick=1').then(s=>{
    keep('/api/stats?quick=1',s);
    const total=k=>s.stores.reduce((n,r)=>n+r[k],0);
    quick.replaceChildren(h('h2',{},'Saved inventory'),fmt(total('total'))+' variations · '+fmt(total('out_now'))+' out of stock · '+s.stores.length+' stores');
    return s;
  }).catch(e=>{quick.textContent=e.message;return null});
  const activity=api('/api/activity?days=1&limit=15').then(rows=>{
    history.replaceChildren(h('div',{class:'card'},h('h2',{},'Recent stock changes today'),actTable(rows)));return rows
  }).catch(()=>[]);
  const categories=api('/api/category-stats').then(rows=>rows.map(r=>({...r,out:Number(r.out_count)}))).catch(()=>[]);
  refresh.disabled=true;refresh.textContent='Refreshing…';
  try{
    const fresh=api(url+(force?'&refresh=1':''));fresh.catch(()=>{});
    draw=()=>{
      const rows=s.stores.filter(r=>!filter.value||filter.value===r.store).map(r=>{
        const d=data.stores.find(x=>x.store===r.store);
        const sum=k=>Object.values(d.daily||{}).reduce((n,v)=>n+v[k],0);
        return {...r,...d,at:undefined,sales:sum('sales'),orders:sum('orders'),waiting:sum('waiting')}
      });
      const total=k=>rows.reduce((n,r)=>n+r[k],0),orders=total('orders'),sales=total('sales'),n=total('total'),out=total('out_now'),pct=n?Math.round((n-out)*100/n):0;
      const card=(key,title,value,sub,color)=>h('div',{class:'card metric',style:'--accent:'+color},h('div',{class:'row'},h('span',{class:'metricIcon'},ic(ICONS[key])),title),h('strong',{},value),h('small',{},sub));
      const top=h('div',{class:'metrics'},card('ana','Gross sales',pounds(sales),'Excludes cancelled and fully refunded','#6945ea'),card('ord','Total orders',fmt(orders),fmt(total('waiting'))+' awaiting dispatch','#2982dd'),card('tag','Average order',orders?pounds(Math.round(sales/orders)):'—','Gross sales per order','#0b9879'),card('stock','Out of stock',fmt(out),'Across '+fmt(n)+' variations','#ea8050'));
      const series=data.days.map(day=>rows.reduce((v,r)=>v+(r.daily?.[day]?.[currency?'sales':'orders']||0),0));
      const mode=h('div',{class:'seg'},...['Sales','Orders'].map((t,i)=>h('button',{class:currency===!i?'on':'',onclick:()=>{currency=!i;draw()}},t)));
      const charts=h('div',{class:'graphs'},h('div',{class:'card'},h('div',{class:'row'},h('h2',{class:'grow'},'Performance'),mode),trend(data.days,series,currency)),
       h('div',{class:'card'},h('h2',{},'Stock health'),h('div',{class:'wheel',style:'--pct:'+pct+'%'},h('div',{},h('strong',{},n?pct+'%':'—'),h('small',{},'In stock'))),
       ...[['In stock',n-out],['Out of stock',out],['Stocked in today',total('in_today')],['Stocked out today',total('out_today')]].map(([t,v])=>h('div',{class:'lineStat'},t,h('b',{},fmt(v))))));
      const stores=h('div',{class:'card scroll'},h('h2',{},'Store performance'),h('table',{},h('tr',{},...['Store','Orders','Sales','Awaiting','Variations','Out','Last sync'].map(t=>h('th',{},t))),rows.map(r=>h('tr',{class:'clickRow',onclick:()=>storeSheet(r.store)},h('td',{},h('b',{},r.store)),...[r.error||r.pending?'—':fmt(r.orders),r.error||r.pending?'—':pounds(r.sales),r.error||r.pending?'—':fmt(r.waiting),fmt(r.total),fmt(r.out_now),r.loaded_at||'Not synced'].map(t=>h('td',{},t))))));
      const waitingFor=rows.filter(r=>r.pending).map(r=>r.store);
      body.replaceChildren(h('p',{class:'mute','aria-live':'polite'},(data.at?'Orders as of '+data.at:'')+(updating?' · Updating from OnBuy…':'')+(waitingFor.length?' · Not in totals yet: '+waitingFor.join(', '):'')),...rows.filter(r=>r.error).map(r=>h('p',{class:'err'},r.store+' excluded from order totals · '+r.error)),salesCards(data,rows),top,charts,stores,...(!filter.value?[chartCard(s,cat)]:[]),h('div',{class:'card'},h('h2',{},'Recent stock changes today'),actTable(a.filter(r=>!filter.value||r.store===filter.value))));
    };
    const show=d=>{data=d;filter.onchange=draw;draw()};
    if(s&&data)show(data);   // browser copy: no waiting at all
    s=await stat||s;
    if(id!==latest||!s)return;
    if(data)draw();
    Promise.all([activity,categories]).then(x=>{[a,cat]=x;if(id===latest&&data)draw()});
    if(!force){
      const old=await api(url+'&saved=1').catch(()=>null);
      if(id!==latest)return;
      if(old&&old.stores.some(x=>!x.pending&&!x.error)){keep(url,old);show(old)}
    }
    try{const d=await fresh;if(id!==latest)return;updating=false;if(d.stores.every(x=>!x.error&&!x.dispatchError))keep(url,d);show(d)}
    catch(e){if(data){updating=false;draw()}throw e}
  }catch(e){if(id===latest){if(sales.isConnected)sales.textContent=e.message;else toast(e.message,'err')}}
  finally{if(id===latest){refresh.disabled=false;refresh.textContent='Refresh'}}
 }
 range.onchange=()=>load(false);refresh.onclick=()=>load(true);load(false);
 return h('div',{},h('div',{class:'top'},h('div',{},h('h1',{},'Dashboard'),h('div',{class:'mute'},'Orders and sales for the selected period · Latest saved stock')),h('div',{class:'row'},filter,range,refresh)),body)
}
function stockView(){
 const input=h('input',{placeholder:'Search by SKU, group code or product name',class:'grow','aria-label':'Search listings'});
 const select=(title)=>h('select',{'aria-label':title},h('option',{value:''},title));
 const shop=select('All stores'),size=select('All sizes'),colour=select('All colours'),availability=select('All stock levels');
 me.stores.forEach(n=>shop.add(new Option(n,n)));
 availability.add(new Option('Out of stock','out'));availability.add(new Option('In stock','in'));
 const out=h('div'),summary=h('div'),count=h('b'),notice=h('div'),qty=h('input',{type:'number',min:0,max:100000,placeholder:'Units','aria-label':'New stock level'});
 const btn=(t,f,c='ghost')=>h('button',{class:'btn '+c,onclick:f},t);
 const submit=btn('Apply quantity',()=>update(qty.valueAsNumber),'primary'),zero=btn('Set to zero',()=>update(0),'red');
 let rows=[],visible=[],picked=new Set(),page=0,query='',locked=false;
 function status(){
   count.textContent=fmt(picked.size)+' selected';
   submit.disabled=zero.disabled=locked||!picked.size||query!==input.value.trim();
 }
 function draw(){
   visible=rows.filter(r=>(!shop.value||r.store===shop.value)&&(!size.value||size.value===r.size)&&(!colour.value||colour.value===r.colour)&&(!availability.value||(availability.value==='in'?r.stock>0:r.stock===0)));
   const slice=visible.slice(page*50,page*50+50);
   const metric=(label,value)=>h('div',{},h('small',{},label),h('strong',{},fmt(value)));
   summary.replaceChildren(h('div',{class:'inventoryStats'},metric('Matching listings',visible.length),metric('Stores',new Set(visible.map(r=>r.store)).size),metric('Available units',visible.reduce((n,r)=>n+(r.stock||0),0)),metric('Out of stock',visible.filter(r=>r.stock===0).length)));
   const grid=h('div',{class:'card inventoryList'});
   const next=btn('Next',()=>{page++;draw()}),prev=btn('Previous',()=>{page--;draw()});
   next.disabled=(page+1)*50>=visible.length;prev.disabled=!page;
   grid.append(h('div',{class:'row'},h('h2',{class:'grow'},'Inventory'),btn('Select all matches',()=>{picked=new Set(visible);draw()}),btn('Clear',()=>{picked.clear();draw()})));
   for(const r of slice){
    const cb=h('input',{type:'checkbox',checked:picked.has(r),onchange:()=>{if(cb.checked)picked.add(r);else picked.delete(r);status()}});
    grid.append(h('label',{class:'inventoryRow'},cb,r.image?h('img',{class:'thumb',loading:'lazy',src:r.image,alt:''}):h('span',{class:'metricIcon'},ic(ICONS.stock)),
      h('div',{},h('b',{},r.sku),h('small',{},r.name||'Untitled listing'),h('small',{},[r.size,r.colour,r.extra?'Combined pack':''].filter(Boolean).join(' · '))),
      h('div',{},r.store,h('small',{},r.loaded)),h('span',{class:'badge '+(r.stock===0?'out':'in')},r.stock==null?'Unknown':r.stock===0?'Out':fmt(r.stock)+' units')));
   }
   if(!slice.length)grid.append(h('p',{class:'mute'},query?'No listings match these filters. Check the saved store lists.':'Search to find listings across your stores.'));
   if(visible.length>50)grid.append(h('div',{class:'row'},prev,'Page '+(page+1)+' of '+Math.ceil(visible.length/50),next));
   out.replaceChildren(grid);status();
 }
 for(const f of [shop,size,colour,availability])f.onchange=()=>{page=0;picked.clear();draw()};
 async function search(){
   if(locked||!input.value.trim())return;
   locked=true;query=input.value.trim();page=0;picked.clear();rows=[];status();out.replaceChildren(h('p',{},'Searching…'));
   try{
    const data=await api('/api/search',{sku:query});
    rows=data.stores.flatMap(s=>s.items.map(i=>({...i,store:s.store,loaded:s.loaded})));
    for(const [f,k] of [[size,'size'],[colour,'colour']]){
      f.length=1;for(const v of [...new Set(rows.map(r=>r[k]).filter(Boolean))].sort())f.add(new Option(v,v));
    }
    draw()
   }catch(e){out.replaceChildren(h('p',{class:'err'},e.message))}
   finally{locked=false;status()}
 }
 async function update(stock){
  if(locked||!picked.size||query!==input.value.trim())return;
  if(!Number.isInteger(stock)||stock<0||stock>100000)return toast('Enter a whole number from 0 to 100,000.','err');
  const snapshot=[...picked],group=Object.create(null);
  for(const r of snapshot)(group[r.store]??=[]).push(r.sku);
  if(!await confirmBox({title:'Set stock to '+stock+'?',body:snapshot.length+' listings across '+Object.keys(group).join(', ')+'. This replaces the current quantity on each listing.',ok:'Confirm update',danger:stock===0}))return;
  locked=true;status();
  try{
    const results=await api('/api/update',{stock,picked:group});
    notice.replaceChildren(...results.map(r=>h('p',{class:r.failed?'err':'mute'},r.store+' · '+r.sent+' confirmed · '+r.failed+' failed '+r.note)));
    picked.clear();locked=false;await search()
  }catch(e){toast(e.message+' Check activity before retrying.','err')}finally{locked=false;status()}
 }
 input.onkeydown=e=>{if(e.key==='Enter')search()};input.oninput=status;
 draw();
 if(window.pendingQ){input.value=window.pendingQ;window.pendingQ='';search()}
 return h('div',{class:'stockWorkspace'},h('div',{class:'top'},h('div',{},h('h1',{},'Stock Manager'),h('div',{class:'mute'},'Search saved inventory and update quantities across stores.')),me.role==='admin'?btn('Sync stores',()=>go('stores')):null),
 h('div',{class:'card'},h('div',{class:'row'},input,btn('Search',search,'primary')),h('div',{class:'row inventoryFilters'},shop,size,colour,availability)),summary,notice,out,
 h('div',{class:'stockActions row'},count,qty,submit,zero))
}
function salesCards(data,rows){
 const ok=rows.filter(x=>!x.error&&!x.pending),dispatch=ok.filter(x=>!x.dispatchError);
 const val=(key,money=true,items=ok)=>items.length?(money?pounds:fmt)(items.reduce((n,r)=>n+r[key],0)):'—';
 const metric=(label,value,desc)=>h('div',{},h('small',{},label),h('strong',{},value),desc?h('small',{},desc):null);
 return h('div',{class:'card'},h('div',{class:'row'},h('h2',{class:'grow'},'Sales & dispatch'),h('small',{},data.zone+' · GBP')),
  h('div',{class:'inventoryStats salesStats'},metric('Today',val('today')),metric('Yesterday',val('yesterday')),metric('Last 7 days',val('week')),metric('Last 30 days',val('month')),
  metric('Undispatched',val('awaiting',false,dispatch),val('awaitingValue',true,dispatch)),
  metric('Yesterday priority',val('ypriority',false,dispatch),val('priorityValue',true,dispatch)),
  metric('Waiting over 24h',val('priority',false,dispatch)),metric('Last 24 hours',val('revenue24'),val('last24',false)+' orders')),
  h('small',{},'7 and 30 days include today. Yesterday priority is already included in undispatched. Sales exclude cancellations and full refunds.'),
  ...rows.filter(r=>r.error||r.dispatchError).map(r=>h('p',{class:'err'},r.store+' · '+(r.error?'Sales and dispatch unavailable':'Dispatch unavailable')+' · '+(r.error||r.dispatchError))))
}
async function actView(){
  const st=h('select',{},h('option',{value:''},'All stores'),...me.stores.map(s=>h('option',{},s))),dy=h('select',{},...[[1,'Today'],[7,'Last 7 days'],[30,'Last 30 days'],[0,'All time']].map(([v,t])=>h('option',{value:v},t))),out=h('div');
  const mode=h('select',{'aria-label':'Activity type'},h('option',{value:'all'},'All activity'),h('option',{value:'listings'},'Listings'),h('option',{value:'stock'},'Stock changes'));
  dy.value=7;
  let token=0;
  async function load(){
    const id=++token,params='?days='+dy.value+'&store='+encodeURIComponent(st.value);
    try{
      const [changes,jobs]=await Promise.all([mode.value==='listings'?null:api('/api/activity'+params),mode.value==='stock'?null:api('/api/listing-activity'+params)]);
      if(token!==id)return;
      out.replaceChildren();
      if(jobs)out.append(h('h2',{},'Listing submissions'),h('div',{class:'scroll'},h('table',{},h('tr',{},...['Submitted','User','Store','Product','Variations','Status','Queue ID'].map(t=>h('th',{},t))),
        jobs.map(r=>h('tr',{},...[r.placed,r.owner,r.store,r.title,r.variants??'Unknown',r.state,r.queue_id||'—'].map(x=>h('td',{},String(x))))))),
        jobs.length?h('p',{class:'mute'},jobs.length+' submissions'):h('p',{class:'mute'},'No submissions in this period.'));
      if(changes)out.append(h('h2',{style:'margin-top:24px'},'Stock changes'),actTable(changes))
    }catch(e){out.replaceChildren(h('p',{class:'err'},e.message))}
  }
  st.onchange=dy.onchange=mode.onchange=load;await load();
  return h('div',{},h('div',{class:'top'},h('h1',{},'Activity')),h('div',{class:'card'},h('div',{class:'row',style:'margin-bottom:20px'},mode,st,dy),out))
}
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
function manageListings(){
 const shop=h('select',{'aria-label':'Listing store'},h('option',{value:''},'Choose store'),h('option',{value:'*'},'Select all stores'),me.stores.map(n=>h('option',{value:n},n)));
 const term=h('input',{class:'grow',placeholder:'OPC, SKU or title keyword','aria-label':'Listing search'});
 const live=h('input',{type:'checkbox'}),results=h('div'),message=h('div',{'aria-live':'polite'}),footer=h('div',{class:'row'});
 const download=()=>h('a',{class:'btn ghost',href:'/api/products/deleted.csv',download:'deleted-skus.csv'},'Download deleted SKUs (CSV)');
 const content=h('div',{},h('div',{class:'row'},shop,term,h('button',{class:'btn',onclick:search},'Search')),
 h('p',{},h('label',{class:'row'},live,'Look up exact OPC on OnBuy')),h('p',{class:'mute'},'Keyword search uses saved listings. Review checks each SKU on OnBuy. The CSV includes successful deletions across all stores.'),download(),message,footer,results);
 const dialog=sheet({title:'Delete listings',sub:'Remove selected listings from OnBuy UK',wide:true,content});
 const restart=label=>h('button',{class:'btn ghost',onclick:()=>{dialog.close();manageListings()}},label);
 let token=0;
 function clear(){token++;results.replaceChildren();footer.replaceChildren();message.replaceChildren()}
 shop.onchange=live.onchange=term.oninput=clear;
 term.onkeydown=e=>{if(e.key==='Enter')search()};
 async function search(){
   clear();
   const names=shop.selectedIndex===1?me.stores:[shop.value],id=token,query=term.value.trim(),online=live.checked;
   if(!shop.value||!query){message.textContent='Choose a store and enter your search.';return}
   const groups=[],errors=[];
   for(const store of names){
     const seen=new Map();
     try{
       for(;;){
         message.textContent='Searching '+store+' · '+seen.size+' found…';
         const d=await api('/api/products/find',{store,term:query,live:online,offset:seen.size});
         if(id!==token||!content.isConnected)return;
         for(const r of d.rows){
           if(!r.sku||seen.has(r.sku))throw Error('Results changed or repeated. Refine your search.');
           seen.set(r.sku,r);
         }
         if(!d.more||!d.rows.length)break;
       }
       if(seen.size)groups.push({store,rows:[...seen.values()]});
     }catch(e){if(id!==token)return;errors.push(h('p',{class:'err'},store+' excluded · '+e.message))}
   }
   const rows=groups.flatMap(g=>g.rows);
   message.replaceChildren(h('p',{},rows.length+' matches across '+groups.length+' of '+names.length+' stores'),...errors);
   if(!rows.length)return;
   const del=h('button',{class:'btn red',disabled:true},'Review deletion'),count=h('b',{class:'grow'});
   function toggle(list,label){
     const box=h('input',{type:'checkbox',onchange:()=>{list.forEach(r=>r.box.checked=box.checked);update()}});
     return {box,label:h('label',{class:'row'},box,label)};
   }
   const all=toggle(rows,'Select all ('+rows.length+')');
   footer.append(all.label,count,del);
   for(const g of groups){
     g.toggle=toggle(g.rows,g.store+' · '+g.rows.length);
     results.append(h('h3',{},g.toggle.label));
     for(const r of g.rows){
       r.box=h('input',{type:'checkbox',onchange:update});
       results.append(h('label',{class:'item'},r.box,h('div',{class:'grow'},h('b',{},r.name||r.sku),h('div',{class:'mono'},r.sku+' · '+(r.opc||'Check OPC at review'))),h('small',{},'Stock '+fmt(r.stock))));
     }
   }
   function update(){
     function sync(box,list){
       const n=list.filter(r=>r.box.checked).length;
       box.checked=n===list.length;box.indeterminate=n>0&&n<list.length;return n;
     }
     const n=sync(all.box,rows);
     groups.forEach(g=>sync(g.toggle.box,g.rows));
     count.textContent=n+' selected';del.disabled=!n;
   }
   update();
   del.onclick=()=>review(groups.map(g=>({store:g.store,items:g.rows.filter(r=>r.box.checked).map(({sku,opc})=>({sku,opc}))})).filter(g=>g.items.length));
 }
 function* batches(groups){
   for(const {store,items} of groups)
     for(let i=0;i<items.length;i+=20)yield {store,items:items.slice(i,i+20).map(({sku,opc})=>({sku,opc}))};
 }
 async function review(groups){
   const ready=new Map(),skipped=[],total=groups.reduce((n,g)=>n+g.items.length,0);
   let checked=0;
   content.replaceChildren(message,restart('Cancel'));
   for(const batch of batches(groups)){
     if(!content.isConnected)return;
     const name=batch.store;
     message.textContent='Checking '+name+' · '+checked+' of '+total+' reviewed';
     try{
       const d=await api('/api/products/review',batch);
       if(d.items.length){
         if(!ready.has(name))ready.set(name,[]);
         ready.get(name).push(...d.items);
       }
       for(const [sku,why] of Object.entries(d.blocked))skipped.push(h('p',{class:'err'},name+' · '+sku+' · '+why));
     }catch(e){skipped.push(h('p',{class:'err'},name+' · '+batch.items.length+' skipped · '+e.message))}
     checked+=batch.items.length;
   }
   const approved=Array.from(ready,([store,items])=>({store,items})),n=approved.reduce((a,g)=>a+g.items.length,0);
   content.replaceChildren(h('h2',{},n+' of '+total+' ready for deletion'),...skipped);
   if(!n){content.append(restart('Search again'));return}
   content.append(h('p',{class:'err'},'Only the listings below will be deleted from OnBuy. This cannot be undone here.'));
   for(const g of approved){
     const detail=h('details',{open:n<=20},h('summary',{},g.store+' · '+g.items.length+' listings'));
     for(const r of g.items)detail.append(h('p',{class:'mono'},r.sku+' · '+r.opc+' · '+r.name));
     content.append(detail);
   }
   const phrase=approved.length===1?'DELETE '+approved[0].store:'DELETE '+n+' FROM '+approved.length+' STORES';
   const typed=h('input',{placeholder:phrase,'aria-label':'Confirm deletion',autocomplete:'off',style:'width:100%'});
   const commit=h('button',{class:'btn red',disabled:true},'Delete from OnBuy');
   typed.oninput=()=>commit.disabled=typed.value.trim()!==phrase;
   content.append(h('p',{},'Type ',h('b',{},phrase),' to confirm.'),typed,h('p',{class:'row'},restart('Cancel'),commit));
   commit.onclick=async()=>{
     if(typed.value.trim()!==phrase||commit.disabled)return;
     commit.disabled=typed.disabled=true;
     let stopped=false,processed=0,deleted=0;
     const report=h('div'),stop=h('button',{class:'btn ghost',onclick:()=>{stopped=true;stop.disabled=true;stop.textContent='Stopping…'}},'Stop after current batch');
     content.replaceChildren(message,h('p',{},'Keep this window open. Closing stops future batches.'),stop,report);
     for(const batch of batches(approved)){
       if(stopped||!content.isConnected||content.closest('.ov.out'))break;
       const name=batch.store;
       message.textContent='Deleting from '+name+' · '+processed+' of '+n+' processed';
       try{
         const r=await api('/api/products/delete',{...batch,confirm:'DELETE '+name});
         deleted+=r.deleted.length;
         report.append(h('h3',{},name+' · '+r.deleted.length+' removed in this batch'));
         for(const sku of r.deleted)report.append(h('div',{class:'mono'},sku+' · Deleted'));
         for(const [sku,e] of Object.entries(r.failed))report.append(h('p',{class:'err'},sku+' · '+e));
       }catch(e){
         report.append(h('p',{class:'err'},name+' · '+e.message+' Check Activity and OnBuy before retrying.'));
         stopped=true;
       }
       processed+=batch.items.length;
     }
     message.textContent=deleted+' verified deleted · '+(processed-deleted)+' unresolved · '+(n-processed)+' not attempted';
     stop.replaceWith(h('p',{class:'row'},download(),restart('Search again')));
     if(deleted&&location.hash==='#prod')go('prod');
   };
 }
}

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
    panel.replaceChildren(h('div',{class:'card'},h('div',{class:'row'},h('h2',{class:'grow',style:'margin:0'},(r.name||r.code)+' · sizes and colours'),h('button',{class:'btn',onclick:()=>{window.pendingQ=r.code;go('stock')}},'Update stock'),h('button',{class:'btn ghost',onclick:()=>{store('prod',null);panel.replaceChildren()}},'Close')),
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
  return h('div',{},h('div',{class:'top'},h('div',{},h('h1',{},'Product Manager'),h('div',{class:'mute'},'Browse by category, see stock health, then open a size and colour')),admin?h('div',{class:'row'},add,imp,file,skuBtn,skuFile,h('button',{class:'btn red',onclick:manageListings},'Delete listings')):null),panel,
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
const PAGENAMES={create:'Listing Manager',dash:'Dashboard',analytics:'Analytics',orders:'Orders',prod:'Products',stock:'Stock Manager',act:'Activity',rep:'Reports',stores:'Stores',users:'Users'},ALLP=Object.entries(PAGENAMES).filter(([k])=>k!=='stores'&&k!=='users');
const shrink=file=>new Promise((ok,no)=>{const img=new Image(),u=URL.createObjectURL(file);img.onload=()=>{const s=Math.min(1,900/Math.max(img.width,img.height)),c=document.createElement('canvas');c.width=Math.round(img.width*s);c.height=Math.round(img.height*s);c.getContext('2d').drawImage(img,0,0,c.width,c.height);URL.revokeObjectURL(u);ok(c.toDataURL('image/jpeg',.72))};img.onerror=no;img.src=u});
function sheet({title,sub,content,wide}){const ov=h('div',{class:'ov'}),pn=h('aside',{class:'drw'+(wide?' wide':''),role:'dialog','aria-label':title}),body=h('div',{class:'drw-b'},content);
  const esc=e=>{if(e.key==='Escape')close()},close=()=>{pn.classList.add('out');ov.classList.add('out');setTimeout(()=>ov.remove(),260);removeEventListener('keydown',esc)};addEventListener('keydown',esc);
  pn.append(h('div',{class:'drw-h'},h('div',{},h('h2',{},title),sub?h('p',{class:'mute',style:'margin:4px 0 0'},sub):null),h('button',{class:'theme','aria-label':'Close',onclick:close},'✕')),body);
  ov.onclick=e=>{if(e.target===ov)close()};ov.append(pn);document.body.append(ov);return{close,body}}
function profile(){sheet({title:me.user,sub:me.email+' · '+me.role,content:h('div',{},h('h2',{style:'font-size:16px'},'Pages you can open'),
  ...Object.entries(PAGENAMES).map(([k,l])=>h('div',{class:'row',style:'padding:10px 0;border-top:1px solid var(--line)'},h('span',{class:'grow'},l),me.pages.includes(k)?h('span',{class:'badge in'},'Allowed'):h('span',{class:'badge out'},'No access'))),
  h('p',{class:'mute',style:'margin-top:14px'},'Need another page? Ask an admin.'))})}
const fmtDate=s=>{if(/^\d{4}-\d{2}-\d{2}T/.test(s))return s.slice(0,16).replace("T"," ");const d=new Date(s);return isNaN(d)?s:d.toLocaleString(undefined,{day:'numeric',month:'short',hour:'2-digit',minute:'2-digit'})};
const stBadge=s=>h('span',{class:'badge '+(/dispatched|complete/.test(s)&&!/partially/.test(s)?'in':/cancel/.test(s)?'out':'')},String(s).replace(/_/g,' '));
function orderSheet(o){sheet({title:'Order '+o.id,sub:o.store+' · '+fmtDate(o.created),content:h('div',{},h('div',{class:'row'},stBadge(o.status),o.total?h('b',{},o.total):null,o.buyer?h('span',{class:'mute'},o.buyer):null),
  h('h2',{style:'font-size:16px;margin-top:18px'},'Items'),...o.items.map(i=>h('div',{style:'padding:10px 0;border-top:1px solid var(--line)'},h('div',{class:'mono'},i.sku+'  ×'+i.qty),h('div',{class:'mute'},i.name))),o.items.length?null:h('p',{class:'mute'},'OnBuy did not send item details for this order.'))})}
async function ordersView(){
  const TABS=[['awaiting','Undispatched'],['ypriority','Yesterday priority'],['priority','Over 24h'],['today','Today'],['yesterday','Yesterday'],['partial','Partly dispatched'],['dispatched','Dispatched'],['complete','Complete'],['cancelled','Cancelled'],['last24','Last 24 hours']];
  let tab=store('ord:tab')||'awaiting',rows=[];const stSel=h('select',{'aria-label':'Store'},h('option',{value:''},'All stores'),...me.stores.map(s=>h('option',{value:s},s))),tabs=h('div',{class:'chips'}),sum=h('div'),list=h('div'),qb=h('input',{placeholder:'Filter these orders: number, SKU, buyer…',class:'grow'});
  stSel.value=window.pendingOrders||store('ord:store')||'';window.pendingOrders='';
  const show=()=>{const w=qb.value.toLowerCase().split(/\s+/).filter(Boolean),f=rows.filter(o=>w.every(x=>(o.id+' '+o.store+' '+o.buyer+' '+o.items.map(i=>i.sku+' '+i.name).join(' ')).toLowerCase().includes(x)));
    list.querySelector('.olist')&&list.querySelector('.olist').remove();
    list.append(h('div',{class:'card scroll olist'},f.length?h('table',{},h('tr',{},...['Order','Store','Placed','Status','Items','Total'].map(t=>h('th',{},t))),...f.map(o=>h('tr',{style:'cursor:pointer',onclick:()=>orderSheet(o)},h('td',{},h('b',{class:'mono'},o.id)),h('td',{},o.store),h('td',{class:'mute'},fmtDate(o.created)),h('td',{},stBadge(o.status)),
      h('td',{class:'mono'},o.items.slice(0,2).map(i=>i.sku+' ×'+i.qty).join(', ')+(o.items.length>2?' +'+(o.items.length-2):'')),h('td',{},o.total)))):h('p',{class:'mute'},'No orders in this view.')))};
  const drawTabs=()=>tabs.replaceChildren(...TABS.map(([k,l])=>h('button',{class:'chip'+(k===tab?' on':''),title:k==='priority'?'Undispatched for more than 24 hours':'',onclick:()=>{tab=k;store('ord:tab',k);drawTabs();load()}},l)));
  let orderToken=0;
  async function load(refresh){const token=++orderToken;store('ord:store',stSel.value);rows=[];list.replaceChildren(h('p',{class:'mute'},'Loading orders…'));
    const url='/api/orders?tab='+tab+'&store='+encodeURIComponent(stSel.value);
    const draw=(d,updating)=>{list.replaceChildren(h('p',{class:'mute','aria-live':'polite'},(d.at?'As of '+d.at:'')+(updating?' · Updating from OnBuy…':'')));const e=Object.entries(d.errors||{});
      if(e.length)list.append(h('div',{class:'card'},h('b',{class:'err'},'Some stores could not be read'),...e.map(([s,m])=>h('div',{class:'mute',style:'font-size:13px'},s+': '+m))));show()};
    let old=kept(url);
    if(old){rows=old.orders;draw(old,true)}
    if(!refresh){const saved=await api(url+'&saved=1').catch(()=>null);if(token!==orderToken)return;
      if(saved&&!saved.pending.length&&!Object.keys(saved.errors).length){old=saved;keep(url,saved);rows=saved.orders;draw(saved,true)}
      else if(!old&&saved&&saved.orders.length){old=saved;rows=saved.orders;draw(saved,true)}}
    try{const d=await api(url+(refresh?'&refresh=1':''));if(token!==orderToken)return;
      const failed=Object.keys(d.errors||{});if(!failed.length)keep(url,d);rows=d.orders.concat((old?old.orders:[]).filter(o=>failed.includes(o.store)));draw(d,false)}
    catch(e){if(token!==orderToken)return;if(rows.length){draw(old,false);toast(e.message,'err')}else list.replaceChildren(h('p',{class:'err'},e.message))}}
  let summary,version=0;
  function paint(){
    if(!summary)return;
    const rows=summary.stores.filter(x=>!stSel.value||x.store===stSel.value),no=r=>r.error||r.pending;
    sum.replaceChildren(h('p',{class:'mute'},(summary.at?'Totals as of '+summary.at:'')+(summary.updating?' · Updating from OnBuy…':'')),salesCards(summary,rows),h('div',{class:'card scroll'},h('table',{},h('tr',{},...['Store','Undispatched','Yesterday priority','Today','Yesterday','7 days','30 days'].map(t=>h('th',{},t))),
    rows.map(r=>h('tr',{class:'clickRow',onclick:()=>{stSel.value=r.store;stSel.onchange()}},h('td',{},r.store),...[r.awaiting,r.ypriority,...['today','yesterday','week','month'].map(k=>no(r)?'—':pounds(r[k]))].map(v=>h('td',{},String(v??'—'))))))))
  }
  const sumUrl='/api/orders/summary',good=d=>d.stores.every(x=>!x.pending&&!x.error&&!x.dispatchError);
  async function savedSum(){
    const local=kept(sumUrl);if(local){summary={...local,updating:true};paint()}
    try{const d=await api(sumUrl+'?saved=1');if(version)return;if(good(d))keep(sumUrl,d);if(good(d)||(!summary&&d.stores.some(x=>!x.pending&&!x.error))){summary={...d,updating:true};paint()}}catch{}
  }
  async function loadSum(refresh){
    const id=++version;
    if(summary){summary.updating=true;paint()}else sum.replaceChildren(h('p',{class:'mute'},'Loading sales and dispatch…'));
    try{const data=await api('/api/orders/summary'+(refresh?'?refresh=1':''));if(id!==version)return;if(good(data))keep(sumUrl,data);summary=data;paint()}
    catch(e){if(id!==version)return;if(summary){summary.updating=false;paint();toast(e.message,'err')}else sum.replaceChildren(h('p',{class:'err'},e.message))}
  }
  stSel.onchange=()=>{paint();load()};qb.oninput=show;drawTabs();
  async function refreshAll(force){
    if(force){await loadSum(true);load(['partial','dispatched','complete','cancelled'].includes(tab));return}
    savedSum();
    await load();   // the order list first; the totals then reuse its download
    loadSum();
  }
  refreshAll(false);
  return h('div',{},h('div',{class:'top'},h('div',{},h('h1',{},'Orders'),h('div',{class:'mute'},'Every store’s orders from OnBuy, in one place')),h('button',{class:'btn ghost',onclick:()=>{refreshAll(true)}},'Refresh from OnBuy')),sum,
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
function createView(){location.assign('/listing');return h('p',{},'Opening Listing Studio…')}
boot();
</script></html>
'''


STUDIO_HTML = r'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Create listing · OnCommerce Manager</title>
<link rel="stylesheet" href="/studio-assets/studio.css">
<link rel="icon" href="/studio-assets/mark.svg">
</head>
<body>
<header><div class="wrap bar">
  <a class="identity" style="color:inherit;text-decoration:none" href="/#{{back}}" title="OnCommerce Manager"><img src="/studio-assets/mark.svg" width="35" height="35" alt="">Listing Manager</a>
  <div class="market"><svg viewBox="0 0 60 36" width="20" aria-hidden="true"><rect width="60" height="36" fill="#214587"/><path d="M0 0L60 36M60 0L0 36" stroke="white" stroke-width="8"/><path d="M0 0L60 36M60 0L0 36" stroke="#dc2344" stroke-width="3"/><path d="M30 0V36M0 18H60" stroke="white" stroke-width="13"/><path d="M30 0V36M0 18H60" stroke="#dc2344" stroke-width="7"/></svg> OnBuy UK</div>
  <span class="spacer"></span>
  <span id="saved" role="status"></span>
  {% if user %}<button id="jobs">Submissions</button>{% endif %}
  <button id="account" aria-label="Workspace menu">{{user[:2]|upper if user else 'UK'}}</button>
</div></header>
<main class="wrap">
 <div class="bar heading"><h1>Create listing</h1><span class="draft">Draft</span><span class="spacer"></span>
 <div class="tools"><button id="import">Import JSON</button><button id="reset">New listing</button></div></div>
 <input type="file" hidden id="source" accept=".json,.txt,application/json">
 <nav id="steps" aria-label="Listing steps"></nav>
 <div id="layout"><section id="editor" class="panel"></section><aside id="preview" class="panel"></aside></div>
</main>
<dialog id="modal"></dialog><div role="status" id="message" hidden></div>
<script>const config={{dict(admin=admin,user=user,stores=stores,back=back)|tojson}};</script>
<script src="/studio-assets/app.js"></script>
</body></html>
'''


STUDIO_JS = r''''use strict';
const $ = (s) => document.querySelector(s);
const paths = {
  cloud: 'M7 18a5 5 0 0 1-1-10 7 7 0 0 1 13 1 4.5 4.5 0 0 1-1 9M9 15l2 2 5-6',
  upload: 'M12 16V3m-5 5 5-5 5 5M4 14v5q0 2 2 2h12q2 0 2-2v-5',
  download: 'M12 3v13m-5-5 5 5 5-5M4 15v4q0 2 2 2h12q2 0 2-2v-4',
  plus: 'M12 5v14M5 12h14',
  close: 'M6 6l12 12M6 18 18 6',
  check: 'M5 12l4 4L19 6',
  box: 'M3 7l9-5 9 5v10l-9 5-9-5z M3 7l9 5 9-5 M12 12v10 M8 4.5l9 5',
  tag: 'M3 3h9l10 10-9 9L3 12z M8 7a1 1 0 1 1 0 2 1 1 0 1 1 0-2',
  grid: 'M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z',
  images: 'M3 4h18v16H3zM3 17l6-6 5 5 3-3 4 4M15 8h1',
  sku: 'M3 5v14M7 5v14M10 5v14M15 5v14M17 5v14M21 5v14',
  edit: 'M4 20l1-5L17 3l4 4L9 19zM14 6l4 4',
  list: 'M7 6h14M7 12h14M7 18h14M3 6h.2M3 12h.2M3 18h.2',
  next: 'M4 12h16m-7-7 7 7-7 7',
  back: 'M20 12H4m7-7-7 7 7 7',
  eye: 'M2 12s3-7 10-7 10 7 10 7-3 7-10 7S2 12 2 12 M15 12a3 3 0 1 1-6 0 3 3 0 1 1 6 0',
  store: 'M3 10l2-7h14l2 7a3 3 0 0 1-6 0 3 3 0 0 1-6 0 3 3 0 0 1-6 0M5 13v8h14v-8M10 21v-5h4v5',
  dot: 'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0M12 11v5M12 7.5v.2',
  review: 'M20 12v8H4V4h11M9 11l3 3 9-10',
};
function icon(key) {
  const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  const p = document.createElementNS(svg.namespaceURI, 'path');
  svg.setAttribute('viewBox', '0 0 24 24');
  svg.setAttribute('class', 'i');
  svg.setAttribute('aria-hidden', 'true');
  p.setAttribute('d', paths[key]);
  svg.append(p);
  return svg;
}
function el(tag, cls, ...kids) {
  const node = document.createElement(tag);
  if (cls) node.className = cls;
  node.append(...kids.flat().filter((x) => x !== null && x !== false && x !== undefined));
  return node;
}
const div = (cls, ...kids) => el('div', cls, ...kids),
  stack = (...kids) => div('stack', ...kids),
  grid = (...kids) => div('grid', ...kids),
  row = (...kids) => div('row', ...kids),
  space = () => el('span', 'spacer'),
  hint = (t) => el('p', '', t),
  hr = () => el('hr'),
  note = (t, cls = '') => div('note ' + cls, t);
function button(label, fn, cls = '', symbol) {
  const n = el('button', cls, symbol && icon(symbol), label);
  n.type = 'button';
  n.onclick = async () => {
    n.disabled = true;
    try {
      await fn();
    } catch (err) {
      alertUser(err.message);
    } finally {
      n.disabled = false;
    }
  };
  return n;
}
function select(items, value, fn) {
  const n = el('select');
  for (const [k, t] of items) n.add(new Option(t, k, false, k === value));
  n.onchange = () => fn(n.value);
  return n;
}
function field(label, node, required = false) {
  return el('label', '', div('fieldTop', label, required && el('span', 'required', '*')), node);
}
function input(o, k, placeholder = '', opts = {}) {
  const n = el(opts.rows ? 'textarea' : 'input');
  Object.assign(n, { value: o[k] ?? '', placeholder, ...opts });
  n.oninput = () => {
    o[k] = n.value;
    changed();
  };
  return n;
}
const box = (title, o, k, ph, req = false, opts = {}) => field(title, input(o, k, ph, opts), req);
function choices(o, k, items) {
  return div(
    'radio',
    items.map(([v, t]) => {
      const b = button(
        t,
        () => {
          o[k] = v;
          render();
        },
        o[k] === v ? 'selected' : '',
        o[k] === v ? 'check' : null,
      );
      b.setAttribute('aria-pressed', o[k] === v);
      return b;
    }),
  );
}
const modal = $('#modal');
function popup(title, ...content) {
  const close = button('', () => modal.close(), 'link', 'close');
  close.ariaLabel = 'Close';
  modal.replaceChildren(div('bar', el('h2', '', title), space(), close), stack(...content));
  if (!modal.open) modal.showModal();
}
function confirmAction(title, body, ok, fn) {
  popup(
    title,
    hint(body),
    row(
      space(),
      button('Cancel', () => modal.close()),
      button(
        ok,
        () => {
          modal.close();
          return fn();
        },
        'primary',
      ),
    ),
  );
}
let messageTimer;
function alertUser(msg) {
  if (modal.open) {
    modal.querySelector('.error')?.remove();
    modal.append(note(msg, 'error'));
    return;
  }
  const n = $('#message');
  n.textContent = msg;
  n.hidden = false;
  clearTimeout(messageTimer);
  messageTimer = setTimeout(() => (n.hidden = true), 4800);
}
async function api(path, data) {
  const response = await fetch(
    '/api/create/' + path,
    data === undefined
      ? {}
      : {
          method: 'POST',
          ...(data instanceof FormData
            ? { body: data }
            : { headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) }),
        },
  );
  if (response.status === 413) throw Error('The file or listing exceeds the 4 MB request limit.');
  if (response.status === 401) throw Error('Please sign in again. Your draft stays in this browser.');
  const json = await response.json();
  if (!response.ok) throw Error(json.error || 'Request failed. Try again.');
  return json;
}
function download(filename, data, type = 'application/json') {
  const link = el('a');
  link.href = URL.createObjectURL(new Blob([data], { type }));
  link.download = filename;
  link.click();
  setTimeout(() => URL.revokeObjectURL(link.href), 1000);
}
const trim = (x) => String(x ?? '').trim(),
  lines = (x) => trim(x).split(/\r?\n/).map(trim).filter(Boolean);
const values = (x) =>
  trim(x)
    .split(/[\n,;\t]+/)
    .map(trim)
    .filter(Boolean);
const unique = (xs) => new Set(xs).size === xs.length;
const money = (n) => Number(n) > 0 && /^\d+(\.\d{1,2})?$/.test(trim(n));
const decimal = { inputMode: 'decimal' },
  numeric = { inputMode: 'numeric' };
const price = (n) => Number(n).toLocaleString('en-GB', { style: 'currency', currency: 'GBP' });
const uid = () => crypto.randomUUID?.() || Array.from(crypto.getRandomValues(new Uint32Array(4))).join('_');
const option = (name = '') => ({ id: uid(), name });
const blank = () => ({
  step: 0,
  brand: '',
  category: '',
  title: '',
  axis1: 'Size',
  axis2: 'Colour',
  a: [option()],
  b: [option()],
  items: {},
  imageMode: 'shared',
  galleryMode: 'shared',
  pointMode: 'shared',
  points: ['', '', '', '', ''],
  description: '',
  stock: '',
  material: '',
  group: '',
});
const storageKey = 'listing-studio-v1:' + (config.user || 'local');
let state = blank(),
  step = 0,
  review = null,
  selected = 0,
  imported = [];
try {
  const stored = JSON.parse(localStorage.getItem(storageKey));
  if (stored) {
    state = stored;
    if (!state.imageVersion && state.imageMode === 'shared') state.galleryMode = 'shared';
    step = state.step;
  }
} catch {}
function save() {
  state.imageVersion = 2;
  state.step = step;
  try {
    localStorage.setItem(storageKey, JSON.stringify(state));
    $('#saved').replaceChildren(icon('cloud'), 'Saved on this device');
  } catch {
    $('#saved').textContent = 'Draft not saved · storage full';
  }
}
function changed() {
  review = null;
  save();
  preview();
}
function combinations() {
  if (state.a.length * state.b.length > 1000) return [];
  return state.b.flatMap((b) =>
    state.a.map((a) => {
      const key = a.id + '-' + b.id;
      const v = (state.items[key] ??= {});
      return { a, b, v, label: trim(a.name) + ' / ' + trim(b.name) };
    }),
  );
}
function images({ a, b, v }) {
  const sources = { shared: state, first: a, group: b, each: v };
  return [sources[state.imageMode].main, sources[state.galleryMode].extra];
}
function points(v) {
  return state.pointMode === 'shared' ? state.points : (v.points ??= [...state.points]);
}
function technicalColour({ a, b, v }) {
  return trim(
    v.colour ||
      b.colour ||
      (/^colou?r$/i.test(trim(state.axis2)) ? b.name : /^colou?r$/i.test(trim(state.axis1)) ? a.name : ''),
  );
}
function effective({ a, v }, key) {
  return trim(v[key]) || trim(a[key]);
}
function makePayload() {
  const s = state;
  const variants = combinations().map((pair) => {
    const { a, b, v } = pair;
    const [main, extra] = images(pair);
    const stock = trim(v.stock) || trim(s.stock);
    const amount = effective(pair, 'price'),
      sale = effective(pair, 'sale');
    const offer = {
      sku: trim(v.sku),
      price: money(amount) ? Number(amount).toFixed(2) : amount,
      stock: /^\d+$/.test(stock) ? Number(stock) : null,
      group_sku: trim(s.group),
    };
    if (trim(s.boost)) offer.boost_marketing_commission = Number(s.boost);
    if (sale)
      Object.assign(offer, {
        sale_price: money(sale) ? Number(sale) : sale,
        sale_start_date: (s.start || '') + ' 00:00:00',
        sale_end_date: (s.end || '') + ' 23:59:59',
      });
    const details = [];
    function detail(id, value, unit) {
      if (trim(value)) details.push({ detail_id: id, value: trim(value), ...(unit ? { unit } : {}) });
    }
    detail(274, technicalColour(pair));
    detail(11, s.material);
    detail(1, a.width, 'cm');
    detail(2, a.length, 'cm');
    detail(145, effective(pair, 'weight'), 'kg');
    detail(3, s.depth, 'mm');
    return {
      product_codes: [trim(v.ean)],
      variant_1: { name: trim(a.name) },
      variant_2: { name: trim(b.name) },
      listings: { new: offer },
      default_image: trim(main),
      additional_images: lines(extra),
      summary_points: points(v).map(trim),
      technical_detail: details,
    };
  });
  return {
    site_id: 2000,
    products: [
      {
        product_name: trim(s.title),
        category_id: trim(s.category),
        brand_name: trim(s.brand),
        description: s.description,
        default_image: trim(s.main),
        additional_images: lines(s.extra),
        published: 1,
        variant_1: { name: trim(s.axis1) },
        variant_2: { name: trim(s.axis2) },
        variants,
      },
    ],
  };
}
const steps = [
  ['Basics', 'Product details', 'Start with the essentials for your OnBuy listing.', 'box'],
  ['Variations', 'Variation options', 'Set prices and weights once for each first option.', 'grid'],
  [
    'Images',
    'Product images',
    'Use public HTTPS image links. Put each additional link on a new line.',
    'images',
  ],
  [
    'SKUs & EANs',
    'SKUs & product codes',
    'Match your SKU file, then assign a unique EAN-13 to each row.',
    'sku',
  ],
  ['Content', 'Listing content', 'Write five selling points and a formatted description.', 'edit'],
  ['Pricing', 'Pricing & stock', 'Review the price for each variation and add the final details.', 'tag'],
  ['Review', 'Review listing', 'Check the exact product request before selecting a store.', 'review'],
];
function preview() {
  const pairs = combinations().filter((p) => trim(p.a.name) && trim(p.b.name));
  const amounts = pairs
    .map((p) => effective(p, 'price'))
    .filter(money)
    .map(Number);
  const low = Math.min(...amounts),
    high = Math.max(...amounts);
  const title = trim(state.title),
    brand = trim(state.brand);
  const priceText = !amounts.length ? '£—' : price(low) + (high === low ? '' : ' – ' + price(high));
  const stat = (key, label, value) => div('stat', icon(key), label, el('b', '', value));
  const photo = div('photo'),
    img = el('img');
  img.alt = '';
  const src = trim(state.main);
  img.onerror = () => {
    img.onerror = null;
    img.src = '/studio-assets/package.svg';
    photo.append(el('span', 'unavailable', 'Image preview unavailable'));
  };
  img.src = /^https:\/\//i.test(src) ? src : '/studio-assets/package.svg';
  photo.append(img);
  const head = div(
    'bar',
    icon('eye'),
    el('h3', '', 'Listing preview'),
    space(),
    el('span', 'live', 'Live preview'),
  );
  const name = el('h3', '', title || 'Your product title');
  name.id = 'ptitle';
  const brandEl = div('', brand || 'Brand name');
  brandEl.id = 'pbrand';
  const amount = div('', priceText);
  amount.id = 'pprice';
  $('#preview').replaceChildren(
    head,
    photo,
    brandEl,
    name,
    amount,
    hr(),
    stat('grid', 'Variations', String(pairs.length)),
    stat('sku', 'SKUs assigned', pairs.filter((x) => trim(x.v.sku)).length + ' / ' + pairs.length),
    stat('store', 'Store', el('em', '', 'Select at publish')),
  );
  const count = $('#counter');
  if (count) count.textContent = state.title.length + ' / 100';
  const formula = $('#formula');
  if (formula)
    formula.textContent =
      state.a.filter((x) => trim(x.name)).length +
      ' × ' +
      state.b.filter((x) => trim(x.name)).length +
      ' = ' +
      pairs.length +
      ' variations';
}
function go(n) {
  step = n;
  selected = 0;
  render();
  window.scrollTo({ top: 0, behavior: 'instant' });
}
function categoryField(s) {
  const id = input(s, 'category', 'e.g. 5041', numeric),
    info = hint(s.categoryName || '');
  id.addEventListener('input', () => {
    info.textContent = s.categoryName = '';
    save();
  });
  const find = button(
    'Find category',
    () => {
      const search = el('input'),
        out = div('stack');
      search.placeholder = 'Search by name or ID';
      let sequence = 0;
      async function run() {
        const token = ++sequence,
          q = search.value.trim();
        if (!q) return;
        out.replaceChildren(hint('Searching OnBuy UK…'));
        try {
          const rows = config.stores.length
            ? await api('categories?q=' + encodeURIComponent(q))
            : ['rug', 'rugs', '5041'].includes(q.toLowerCase())
              ? [{ id: '5041', name: 'Rugs', tree: 'Sample category' }]
              : [];
          if (token !== sequence) return;
          out.replaceChildren(
            ...rows.map((r) => {
              const b = button(r.name + ' · ' + r.id, () => {
                s.category = id.value = r.id;
                info.textContent = s.categoryName = r.name;
                modal.close();
                changed();
              });
              return stack(b, hint(r.tree));
            }),
          );
          if (!rows.length)
            out.append(
              hint(
                config.stores.length
                  ? 'No listable categories found. Try a shorter name.'
                  : 'Connect a store for API search. Only the Rugs example is available.',
              ),
            );
        } catch (e) {
          out.replaceChildren(note(e.message, 'error'));
        }
      }
      search.onkeydown = (e) => {
        if (e.key === 'Enter') run();
      };
      popup('Find a category', search, button('Search OnBuy', run, 'primary'), out);
      search.focus();
    },
    'link',
  );
  return div('', div('bar', field('Category ID', id, true), find), info);
}
function basics() {
  const s = state;
  const title = input(s, 'title', 'Enter your product title', {
    id: 'productTitle',
    rows: 2,
    maxLength: 100,
  });
  const count = el('span', 'counter');
  count.id = 'counter';
  const titleBox = div('', title, count);
  titleBox.style.position = 'relative';
  const list = el('datalist');
  list.id = 'options';
  for (const t of [
    'Size',
    'Colour',
    'Material',
    'Capacity',
    'Style',
    'Pack Quantity',
    'Length',
    'Width',
    'Type',
    'Pattern',
    'Quantity',
  ])
    list.append(new Option(t, t));
  const axis = (i) => {
    const n = input(s, 'axis' + i, i === 1 ? 'e.g. Size' : 'e.g. Colour');
    n.setAttribute('list', 'options');
    return field('Variation ' + i + ' name', n, true);
  };
  return stack(
    grid(box('Brand name', s, 'brand', 'e.g. Aspire Homeware', true), categoryField(s)),
    field('Product title', titleBox, true),
    hr(),
    div(
      'intro',
      el('h3', '', 'Variation names'),
      hint('Choose two attributes to combine. You’ll enter their values next.'),
    ),
    div('pair', axis(1), icon('close'), axis(2)),
    list,
  );
}
function table(headers, rows) {
  return div(
    'scroll',
    el(
      'table',
      '',
      el(
        'thead',
        '',
        el(
          'tr',
          '',
          headers.map((x) => el('th', '', x)),
        ),
      ),
      el(
        'tbody',
        '',
        rows.map((cols) =>
          el(
            'tr',
            '',
            cols.map((x, i) => {
              if (x?.tagName === 'INPUT') x.ariaLabel = headers[i];
              return el('td', '', x);
            }),
          ),
        ),
      ),
    ),
  );
}
function dimensions(a) {
  const m = trim(a.name).match(/^(\d+(?:\.\d+)?)\s*[x×]\s*(\d+(?:\.\d+)?)\s*(?:cm\b|$)/i);
  if (m) {
    a.width = m[1];
    a.length = m[2];
  }
}
function variations() {
  const s = state;
  const formula = el('span', 'pill');
  formula.id = 'formula';
  function group(isA) {
    const options = isA ? s.a : s.b,
      name = trim(isA ? s.axis1 : s.axis2) || 'Option';
    function add(names) {
      if (options.length === 1 && !trim(options[0].name) && names.length) options.splice(0);
      for (const value of names) {
        const o = option(value);
        if (isA) dimensions(o);
        options.push(o);
      }
      render();
    }
    const paste = () => {
      const area = el('textarea');
      area.rows = 5;
      area.placeholder = 'One per line or comma-separated';
      popup(
        'Add ' + name + ' values',
        area,
        button(
          'Add values',
          () => {
            const vs = values(area.value);
            if (!vs.length) return;
            modal.close();
            add(vs);
          },
          'primary',
        ),
      );
    };
    const rows = options.map((o, i) => {
      const n = input(o, 'name', isA ? 'e.g. 40x60cm' : 'e.g. Beige');
      n.onpaste = (e) => {
        const vs = values(e.clipboardData.getData('text'));
        if (vs.length > 1) {
          e.preventDefault();
          add(vs);
        }
      };
      const remove = button(
        '',
        () => {
          const erase = () => {
            options.splice(i, 1);
            if (!options.length) options.push(option());
            render();
          };
          if (trim(o.name))
            confirmAction(
              'Remove ' + o.name + '?',
              'This removes the associated variations and mappings.',
              'Remove',
              erase,
            );
          else erase();
        },
        'link danger',
        'close',
      );
      remove.ariaLabel = 'Remove ' + name;
      const cols = [n];
      if (isA) {
        const w = input(o, 'width', '—', decimal),
          l = input(o, 'length', '—', decimal);
        n.onchange = () => {
          dimensions(o);
          w.value = o.width || '';
          l.value = o.length || '';
          changed();
        };
        cols.push(input(o, 'price', '0.00', decimal), input(o, 'weight', 'kg', decimal), w, l);
      } else cols.push(input(o, 'colour', /^colou?r$/i.test(name) ? 'Same as ' + name : 'Optional'));
      return [...cols, remove];
    });
    return stack(
      row(el('h3', '', name + ' values'), space(), button('Paste list', paste, 'link')),
      table(
        [
          name,
          isA ? 'Price (£)' : 'Technical colour',
          ...(isA ? ['Weight (kg)', 'Width (cm)', 'Length (cm)'] : []),
          '',
        ],
        rows,
      ),
      row(button('Add ' + name, () => add(['']), '', 'plus')),
    );
  }
  return stack(row(formula, hint('Width and length are optional.')), group(true), hr(), group(false));
}
function pictures() {
  const s = state,
    all = combinations();
  const thumb = (o, k) => {
    const wrap = div('thumb');
    for (const url of lines(o[k])
      .filter((x) => /^https:\/\//.test(x))
      .slice(0, 12)) {
      const img = el('img');
      img.src = url;
      img.alt = 'Image';
      img.loading = 'lazy';
      img.title = url;
      img.onerror = () => {
        const failed = el('span', 'missing', 'Check link');
        failed.title = url;
        img.replaceWith(failed);
      };
      wrap.append(img);
    }
    return wrap;
  };
  function imageFields(o, main, extra) {
    const out = [];
    for (const [key, label, show] of [
      ['main', 'Default image URL', main],
      ['extra', 'Additional image URLs', extra],
    ]) {
      if (!show) continue;
      const n = input(o, key, 'https://…', key === 'extra' ? { rows: 3 } : {}),
        tiles = thumb(o, key);
      tiles.hidden = !tiles.childElementCount;
      n.addEventListener('input', () => {
        tiles.replaceChildren(...Array.from(thumb(o, key).children));
        tiles.hidden = !tiles.childElementCount;
      });
      out.push(field(label, n, key === 'main'), tiles);
    }
    return stack(...out);
  }
  const plural = (x) => (/s$/i.test(x) ? x : x + 's');
  const modes = [
    ['shared', 'Same for all'],
    ['first', 'Same for all ' + plural(s.axis2).toLowerCase()],
    ['group', 'Same for all ' + plural(s.axis1).toLowerCase()],
    ['each', 'Per variation'],
  ];
  const sections = [];
  for (const [key, axis, arr] of [
    ['first', s.axis1, s.a],
    ['group', s.axis2, s.b],
    ['each', 'variation', all],
  ]) {
    const main = s.imageMode === key,
      extra = s.galleryMode === key;
    if (!main && !extra) continue;
    sections.push(
      el('h3', '', 'One set per ' + axis),
      div(
        '',
        arr.map((o, i) => {
          const panel = el(
            'details',
            '',
            el('summary', '', o.label || o.name),
            imageFields(o.v || o, main, extra),
          );
          panel.open = i === 0;
          return panel;
        }),
      ),
    );
  }
  return stack(
    el('h3', '', 'Default images'),
    choices(s, 'imageMode', modes),
    el('h3', '', 'Additional images'),
    choices(s, 'galleryMode', modes),
    hr(),
    el('h3', '', 'Main product'),
    hint('The parent listing uses these images. Shared images also apply to every variation.'),
    imageFields(s, true, true),
    ...sections,
  );
}
function codes() {
  const s = state,
    pairs = combinations(),
    area = el('textarea'),
    file = el('input');
  area.rows = 4;
  area.placeholder = 'Paste ' + pairs.length + ' EANs, one per line';
  file.type = 'file';
  file.accept = '.csv,.xlsx,.tsv';
  file.hidden = true;
  const template = () => {
    const cell = (x) => '"' + (/^[=+@-]/.test(x) ? "'" : '') + String(x).replaceAll('"', '""') + '"';
    const rows = [
      [s.axis1, s.axis2, 'SKU', 'EAN'],
      ...pairs.map(({ a, b, v }) => [a.name, b.name, v.sku || '', v.ean || '']),
    ];
    download('sku-template.csv', rows.map((r) => r.map(cell).join(',')).join('\r\n'), 'text/csv');
  };
  file.onchange = async () => {
    if (!file.files.length) return;
    const data = new FormData();
    data.append('file', file.files[0]);
    data.append(
      'axes',
      JSON.stringify(
        [s.a, s.b].map((arr, i) => ({ name: s['axis' + (i + 1)], values: arr.map((o) => o.name) })),
      ),
    );
    try {
      const found = await api('sku', data);
      if (!file.isConnected) return;
      imported = found;
      const matches = new Map(),
        seen = new Set(),
        duplicates = new Set();
      for (const r of found) {
        const k = r.sku.toLowerCase();
        if (seen.has(k)) duplicates.add(k);
        seen.add(k);
        if (r.a === null || r.b === null) continue;
        const i = r.b * s.a.length + r.a;
        matches.set(i, matches.has(i) ? null : r);
      }
      let count = 0;
      for (const [i, r] of matches) {
        if (!r || duplicates.has(r.sku.toLowerCase())) continue;
        const v = pairs[i].v;
        if ((v.sku && trim(v.sku) !== r.sku) || (v.ean && r.ean && trim(v.ean) !== r.ean)) continue;
        v.sku = r.sku;
        if (r.ean) v.ean = r.ean;
        count++;
      }
      render();
      alertUser(
        count +
          ' of ' +
          pairs.length +
          ' variations matched. ' +
          (found.length - count) +
          ' file rows left for review.',
      );
    } catch (e) {
      alertUser(e.message);
    } finally {
      file.value = '';
    }
  };
  const apply = (k) => {
    const list = values(area.value);
    if (list.length !== pairs.length)
      throw Error('Expected ' + pairs.length + ' values. Received ' + list.length + '.');
    if (!unique(list.map((x) => x.toLowerCase()))) throw Error('Remove duplicate values first.');
    const assign = () => {
      pairs.forEach(({ v }, i) => (v[k] = list[i]));
      render();
      alertUser('Assigned ' + list.length + ' values in table order.');
    };
    if (pairs.some(({ v }) => v[k]))
      confirmAction(
        'Replace existing ' + (k === 'ean' ? 'EANs' : 'SKUs') + '?',
        'Values will be assigned in the displayed order.',
        'Replace',
        assign,
      );
    else assign();
  };
  const assigned = new Set(pairs.map((p) => p.v.sku));
  const left = imported.filter((r) => !assigned.has(r.sku));
  const list = el('datalist');
  list.id = 'skus';
  for (const r of left) list.append(new Option(r.ean, r.sku));
  const rows = pairs.map(({ v, label }, i) => {
    const sku = input(v, 'sku', 'Enter SKU', { className: 'code' }),
      ean = input(v, 'ean', '13 digits', { className: 'code', ...numeric });
    sku.setAttribute('list', 'skus');
    sku.onchange = () => {
      const found = imported.filter((r) => r.sku === sku.value);
      if (found.length === 1 && found[0].ean) {
        v.ean = ean.value = found[0].ean;
        changed();
      }
    };
    return [i + 1 + '. ' + label, sku, ean];
  });
  return stack(
    row(
      button('Upload SKU file', () => file.click(), '', 'upload'),
      file,
      button('CSV template', template, 'link', 'download'),
    ),
    hint(
      'CSV or XLSX with SKU, ' +
        s.axis1 +
        ' and ' +
        s.axis2 +
        ' columns. EAN is optional. Ambiguous matches are left for you to assign.',
    ),
    imported.length > 0 &&
      el(
        'details',
        '',
        el('summary', '', left.length + ' unused file rows · select from the SKU fields below'),
        el('pre', '', left.map((r) => r.sku + '  ' + r.ean).join('\n')),
      ),
    field('Bulk assignment', area),
    row(
      button('Assign EANs', () => apply('ean')),
      button('Assign SKUs', () => apply('sku')),
    ),
    note('Follow the table order. All ' + s.axis1 + ' values for each ' + s.axis2 + ' appear together.'),
    list,
    table(['Variation', 'SKU', 'EAN-13'], rows),
  );
}
// Rebuild markup using a small allowlist, including when opening a saved draft.
function safeHTML(source) {
  const sourceNode = el('template');
  sourceNode.innerHTML = source;
  const dest = div('');
  function copy(parent, n) {
    if (n.nodeType === Node.TEXT_NODE) {
      parent.append(n.textContent);
      return;
    }
    if (
      n.nodeType !== Node.ELEMENT_NODE ||
      /^(SCRIPT|STYLE|NOSCRIPT|IFRAME|OBJECT|SVG|MATH|TEMPLATE)$/.test(n.tagName)
    )
      return;
    let target = parent;
    if (/^(P|DIV|BR|STRONG|B|EM|I|U|S|UL|OL|LI|H2|H3|BLOCKQUOTE)$/.test(n.tagName)) {
      target = el({ B: 'strong', I: 'em' }[n.tagName] || n.tagName.toLowerCase());
      parent.append(target);
    }
    for (const child of n.childNodes) copy(target, child);
  }
  for (const n of sourceNode.content.childNodes) copy(dest, n);
  return dest.innerHTML;
}
function content() {
  const s = state,
    pairs = combinations();
  selected = Math.min(selected, pairs.length - 1);
  const separate = s.pointMode === 'each',
    bullets = points(pairs[selected].v);
  const picker = select(
    pairs.map((p, i) => [String(i), i + 1 + '. ' + p.label]),
    String(selected),
    (n) => {
      selected = Number(n);
      render();
    },
  );
  const rich = div('rich');
  rich.contentEditable = 'true';
  rich.role = 'textbox';
  rich.ariaLabel = 'Product description';
  rich.dataset.placeholder = 'Write the description shoppers will see…';
  rich.innerHTML = safeHTML(s.description);
  const body = div('description'),
    source = el('pre'),
    tabs = div('row format');
  function update() {
    s.description = safeHTML(rich.innerHTML);
    source.textContent = s.description;
    body.innerHTML = s.description;
    changed();
  }
  rich.oninput = update;
  rich.onpaste = (e) => {
    e.preventDefault();
    const html = e.clipboardData.getData('text/html');
    if (html) document.execCommand('insertHTML', false, safeHTML(html));
    else document.execCommand('insertText', false, e.clipboardData.getData('text/plain'));
  };
  rich.ondrop = (e) => e.preventDefault();
  const tools = div('row format');
  for (const [title, label, cmd, value] of [
    ['Bold', 'B', 'bold'],
    ['Italic', 'I', 'italic'],
    ['Underline', 'U', 'underline'],
    ['Heading', 'H2', 'formatBlock', 'h2'],
    ['Paragraph', '¶', 'formatBlock', 'p'],
    ['Bullets', '• List', 'insertUnorderedList'],
    ['Numbered list', '1. List', 'insertOrderedList'],
    ['Undo', '↶', 'undo'],
    ['Redo', '↷', 'redo'],
    ['Clear formatting', 'Clear', 'removeFormat'],
  ]) {
    const b = button(label, () => {
      rich.focus();
      document.execCommand(cmd, false, value);
      update();
    });
    b.onmousedown = (e) => e.preventDefault();
    b.title = title;
    b.ariaLabel = title;
    if (cmd === 'bold') b.style.fontWeight = 800;
    if (cmd === 'italic') b.style.fontStyle = 'italic';
    if (cmd === 'underline') b.style.textDecoration = 'underline';
    tools.append(b);
  }
  const views = [rich, body, source];
  body.innerHTML = safeHTML(s.description);
  source.textContent = body.innerHTML;
  function view(i) {
    views.forEach((v, j) => (v.hidden = i !== j));
    tools.hidden = i !== 0;
    tabs.replaceChildren(
      ...['Write', 'Preview', 'HTML'].map((label, j) =>
        button(label, () => view(j), i === j ? 'primary' : ''),
      ),
    );
  }
  view(0);
  return stack(
    el('h3', '', 'Summary points'),
    choices(s, 'pointMode', [
      ['shared', 'Same for all'],
      ['each', 'Different for each'],
    ]),
    separate && field('Editing variation', picker),
    ...Array.from({ length: 5 }, (_, i) =>
      field('Point ' + (i + 1), input(bullets, i, 'Enter a selling point', { rows: 2 }), true),
    ),
    separate &&
      row(
        button('Next variation', () => {
          selected = (selected + 1) % pairs.length;
          render();
        }),
        hint(pairs.filter((p) => points(p.v).every(trim)).length + ' / ' + pairs.length + ' complete'),
      ),
    hr(),
    row(el('h3', '', 'Product description'), space(), tabs),
    tools,
    ...views,
  );
}
function pricing() {
  const s = state,
    all = combinations();
  const offerRows = s.a.map((a) => [
    a.name,
    input(a, 'price', '0.00', decimal),
    input(a, 'weight', 'kg', decimal),
    input(a, 'sale', 'Optional', decimal),
  ]);
  const overrides = all.map((p) => [
    p.label,
    input(p.v, 'price', p.a.price, decimal),
    input(p.v, 'weight', p.a.weight, decimal),
    input(p.v, 'stock', s.stock, numeric),
    input(p.v, 'sale', p.a.sale || '—', decimal),
  ]);
  const stock = input(s, 'stock', 'e.g. 100', numeric);
  function refreshPlaceholders() {
    all.forEach(({ a }, i) => {
      [a.price, a.weight, s.stock, a.sale].forEach(
        (value, j) => (overrides[i][j + 1].placeholder = value || '—'),
      );
    });
  }
  for (const node of [stock, ...offerRows.flat().filter((n) => n instanceof HTMLInputElement)])
    node.addEventListener('input', refreshPlaceholders);
  refreshPlaceholders();
  return stack(
    grid(
      box('Material', s, 'material', 'e.g. 100% Polyester', true),
      box('Group SKU', s, 'group', 'e.g. CAMR_MLT-NEW_1', true),
    ),
    grid(
      field('Stock per variation', stock, true),
      box('Height / depth (mm)', s, 'depth', 'Optional', false, decimal),
    ),
    table([s.axis1, 'Price (£)', 'Weight (kg)', 'Sale (£)'], offerRows),
    el(
      'details',
      '',
      el('summary', '', 'Sale dates & marketing commission'),
      stack(
        grid(
          box('Sale starts', s, 'start', '', false, { type: 'date' }),
          box('Sale ends', s, 'end', '', false, { type: 'date' }),
        ),
        box('Boost commission (%)', s, 'boost', 'Optional', false, decimal),
        hint('Dates apply to all sale prices. A boost commission can incur extra charges.'),
      ),
    ),
    el(
      'details',
      '',
      el('summary', '', 'Individual overrides · ' + all.length + ' variations'),
      stack(
        hint('Blank fields inherit the shared values.'),
        table(['Variation', 'Price (£)', 'Weight (kg)', 'Stock', 'Sale (£)'], overrides),
      ),
    ),
  );
}
function basicsError() {
  const s = state;
  if (!trim(s.brand)) return 'Enter your brand name.';
  if (!/^[1-9]\d*$/.test(trim(s.category))) return 'Enter a numeric OnBuy category ID.';
  if (!trim(s.title) || s.title.length > 100) return 'Enter a product title of up to 100 characters.';
  if (!trim(s.axis1) || !trim(s.axis2) || trim(s.axis1).toLowerCase() === trim(s.axis2).toLowerCase())
    return 'Enter two different variation names.';
}
function axesError() {
  const s = state;
  for (const [arr, name] of [
    [s.a, s.axis1],
    [s.b, s.axis2],
  ]) {
    const names = arr.map((x) => trim(x.name).toLowerCase());
    if (!names.every(Boolean) || !unique(names))
      return 'Add unique ' + name + ' values and remove empty rows.';
  }
  if (s.a.length * s.b.length > 1000) return 'Use up to 1,000 combinations per listing.';
}
function showError(msg) {
  const n = $('.messages');
  n.replaceChildren(note(msg, 'error'));
  n.scrollIntoView({ block: 'nearest' });
}
function advance() {
  if (step === 6) {
    if (review && !review.issues.length) chooseStore();
    return;
  }
  const err = step === 0 ? basicsError() : step === 1 ? axesError() : null;
  if (err) return showError(err);
  go(step + 1);
}
function jump(n) {
  if (n > 0 && basicsError()) {
    go(0);
    showError(basicsError());
    return;
  }
  if (n > 1 && axesError()) {
    go(1);
    showError(axesError());
    return;
  }
  go(n);
}
function render() {
  save();
  review = null;
  const [name, title, caption, symbol] = steps[step];
  const nav = $('#steps');
  nav.replaceChildren(
    ...steps.flatMap(([label], i) => {
      const b = button(label, () => jump(i), i === step ? 'active' : i < step ? 'done' : '');
      b.prepend(el('span', '', i < step ? icon('check') : String(i + 1)));
      if (i === step) b.setAttribute('aria-current', 'step');
      return i ? [el('i'), b] : [b];
    }),
  );
  const current = nav.querySelector('.active');
  nav.scrollLeft = current.offsetLeft - nav.offsetLeft - (nav.clientWidth - current.clientWidth) / 2;
  const head = div('titleRow', div('titleIcon', icon(symbol)), div('', el('h2', '', title), hint(caption)));
  const next = button(
    step === 6 ? 'Choose store' : 'Continue to ' + steps[step + 1][0].toLowerCase(),
    advance,
    'primary',
  );
  next.append(icon('next'));
  next.disabled = step === 6;
  const screen = [basics, variations, pictures, codes, content, pricing, reviewPage][step]();
  $('#editor').replaceChildren(
    div('screen', head, screen),
    div('messages'),
    div(
      'action',
      step ? button('Back', () => go(step - 1), '', 'back') : el('small', '', icon('dot'), 'Step 1 of 7'),
      space(),
      next,
    ),
  );
  preview();
  if (step === 6) validateReview(screen, next);
}
function reviewPage() {
  return stack(hint('Checking your listing…'));
}
async function validateReview(node, next) {
  try {
    const result = await api('preview', makePayload());
    if (!node.isConnected) return;
    review = result;
    const { payload, issues, warnings } = result,
      variants = payload.products[0].variants;
    const json = JSON.stringify(payload, null, 2);
    const messages = [];
    for (let i = 0; i < 7; i++) {
      const list = issues.filter((x) => x[0] === i);
      if (!list.length) continue;
      messages.push(
        div(
          'note error',
          row(
            el('b', '', steps[i][0] + ' · ' + list.length + ' issues'),
            space(),
            button('Edit', () => go(i), 'link', 'edit'),
          ),
          list.slice(0, 4).map((x) => div('', x[1])),
          list.length > 4 && el('small', '', list.length - 4 + ' more'),
        ),
      );
    }
    next.disabled = issues.length > 0;
    const actions = row(
      button('Download JSON', () => download('listing.json', json), '', 'download'),
      button('Copy JSON', async () => {
        await navigator.clipboard.writeText(json);
        alertUser('JSON copied');
      }),
    );
    node.replaceChildren(
      issues.length
        ? note('Fix the highlighted issues before choosing a store.', 'warn')
        : note(
            variants.length +
              ' variations passed the local checks. OnBuy will also validate the category and images.',
            'good',
          ),
      ...messages,
      ...warnings.map((w) => note(w, 'warn')),
      table(
        ['SKU', 'EAN', 'Price', 'Stock'],
        variants.map((v) => {
          const o = v.listings.new;
          return [o.sku, v.product_codes[0], money(o.price) ? price(o.price) : '—', String(o.stock ?? '—')];
        }),
      ),
      row(el('h3', '', 'OnBuy JSON'), space(), actions),
      hint('This is the live request. No data is sent to OnBuy until you confirm.'),
      el('pre', '', json),
    );
  } catch (e) {
    node.replaceChildren(note(e.message, 'error'), button('Check again', render));
  }
}
function chooseStore() {
  if (!review || review.issues.length) return;
  const payload = review.payload,
    p = payload.products[0];
  const keep = button('Keep as draft', () => {
    save();
    modal.close();
    alertUser('Saved on this device. Nothing sent to OnBuy.');
  });
  const stores = select([['', 'Choose a store'], ...config.stores.map((n) => [n, n])], '', () => {
    live.disabled = !stores.value;
  });
  const live = button(
    'Make live',
    () => {
      const name = stores.value;
      const total = p.variants.reduce((n, v) => n + v.listings.new.stock, 0);
      popup(
        'Publish to ' + name + '?',
        el('h3', '', p.product_name),
        note(p.variants.length + ' variations · ' + total + ' units · ' + $('#pprice').textContent),
        hint(
          'This sends the product to OnBuy UK using the selected store’s keys. Once created, the app will send the approved prices and stock. Zero-stock items remain unavailable.',
        ),
        row(
          button('Cancel', chooseStore),
          space(),
          button(
            'Confirm & publish',
            async () => {
              popup('Submitting to ' + name, hint('Checking SKUs and requesting creation…'));
              try {
                const job = await api('publish', { store: name, confirm: name, live: true, payload });
                showJob(job);
              } catch (e) {
                popup(
                  'Submission not confirmed',
                  note(e.message, 'error'),
                  button('Check submissions', historyView),
                );
              }
            },
            'primary',
          ),
        ),
      );
    },
    'primary',
  );
  live.disabled = true;
  popup(
    'Choose a store',
    hint('Select the destination for this listing or keep the draft on this device.'),
    field('OnBuy UK store', stores),
    !config.stores.length &&
      note(
        'No stores are connected. Add store keys in the server settings to enable live submission.',
        'warn',
      ),
    row(keep, space(), live),
  );
}
function removeJob(id) {
  confirmAction(
    id === 'all' ? 'Clear submission history?' : 'Remove submission?',
    'This removes history only. Active jobs and OnBuy listings stay in place.',
    'Confirm',
    async () => {
      await api('remove', { id });
      await historyView();
    },
  );
}
async function viewJob(job) {
  const detail = await api('jobs/' + job.id),
    p = detail.payload?.products[0];
  const link = el('a', 'button', 'View on OnBuy');
  link.href = detail.url || '';
  link.target = '_blank';
  link.rel = 'noopener';
  const offers = p ? p.variants.map((v) => v.listings.new) : detail.offers;
  popup(
    job.title,
    hint(job.store + ' · ' + job.state),
    detail.url && link,
    p
      ? hint(p.brand_name + ' · Category ' + p.category_id)
      : hint('Older submission. Only retained details are available.'),
    table(
      ['SKU', 'Price', 'Stock'],
      offers.map((o) => [o.sku, price(o.price), String(o.stock)]),
    ),
    p &&
      el(
        'details',
        '',
        el('summary', '', 'Submitted JSON'),
        el('pre', '', JSON.stringify(detail.payload, null, 2)),
      ),
    button('Back to submissions', historyView),
  );
}
function jobBlock(job) {
  const n = stack(
    row(el('b', '', job.store), el('span', 'pill', job.state)),
    el('h3', '', job.title),
    hint(new Date(job.created * 1000).toLocaleString() + (job.queue_id ? ' · Queue ' + job.queue_id : '')),
    note(job.note, job.state === 'accepted' ? 'good' : job.state === 'queued' ? '' : 'warn'),
  );
  n.append(
    row(
      button('View listing', () => viewJob(job)),
      config.admin &&
        !['sending', 'checking', 'queued', 'activating'].includes(job.state) &&
        button('Remove', () => removeJob(job.id), 'danger'),
    ),
  );
  if (job.state === 'queued')
    n.append(
      hint('Queue checks run while the studio is open and at the scheduled sync.'),
      button('Check status', async () => showJob(await api('jobs/' + job.id, {}))),
    );
  if (job.state === 'partial')
    n.append(
      button('Retry unconfirmed SKUs', () =>
        confirmAction(
          'Retry for ' + job.store + '?',
          'This reapplies the original prices and stock to unconfirmed SKUs. Check for recent sales first.',
          'Retry',
          async () => showJob(await api('jobs/' + job.id, { retry: job.store })),
        ),
      ),
    );
  return n;
}
function showJob(job) {
  popup('Submission status', jobBlock(job), button('View submissions', historyView));
}
async function historyView() {
  const jobs = await api('jobs');
  popup(
    'Submissions',
    config.admin && jobs.length > 0 && button('Clear all submissions', () => removeJob('all'), 'danger'),
    ...(jobs.length ? jobs.map((j) => div('group', jobBlock(j))) : [hint('No submissions yet.')]),
  );
}
async function poll() {
  if (!config.user) return;
  try {
    const jobs = await api('jobs'),
      waiting = jobs.filter((j) => j.state === 'queued');
    $('#jobs').textContent = 'Submissions' + (waiting.length ? ' (' + waiting.length + ')' : '');
    for (const job of waiting.filter((j) => j.next_check * 1000 <= Date.now()).slice(0, 3)) {
      const current = await api('jobs/' + job.id, {});
      if (modal.open && modal.textContent.includes(job.queue_id)) await historyView();
      else if (current.state !== 'queued') alertUser(job.title + ' · ' + current.state);
    }
  } catch {}
}
function fromJSON(data) {
  if (data.site_id !== 2000 || data.products?.length !== 1) throw Error('Import one UK product at a time.');
  const p = data.products[0],
    rows = p.variants;
  if (!rows?.length || rows.length > 1000 || !p.variant_1?.name || !p.variant_2?.name)
    throw Error('Use a two-variation product with up to 1,000 combinations.');
  const first = rows[0].listings.new;
  const s = Object.assign(blank(), {
    brand: trim(p.brand_name),
    category: trim(p.category_id),
    title: trim(p.product_name),
    axis1: trim(p.variant_1.name),
    axis2: trim(p.variant_2.name),
    description: safeHTML(p.description || ''),
    main: trim(p.default_image),
    extra: (p.additional_images || []).join('\n'),
    group: trim(first.group_sku),
    stock: trim(first.stock),
    boost: trim(first.boost_marketing_commission),
    start: trim(first.sale_start_date).slice(0, 10),
    end: trim(first.sale_end_date).slice(0, 10),
    a: [],
    b: [],
    imageMode: 'group',
    galleryMode: 'group',
  });
  const get = (arr, label) => {
    let obj = arr.find((o) => o.name === label);
    if (!obj) {
      obj = option(label);
      arr.push(obj);
    }
    return obj;
  };
  const detail = (r, id) => trim(r.technical_detail?.find((d) => d.detail_id === id)?.value);
  s.material = detail(rows[0], 11);
  s.depth = detail(rows[0], 3);
  let shared = true;
  for (const r of rows) {
    const a = get(s.a, trim(r.variant_1.name)),
      b = get(s.b, trim(r.variant_2.name)),
      offer = r.listings.new;
    const key = a.id + '-' + b.id;
    if (s.items[key]) throw Error('Repeated variation combination in this file.');
    const v = (s.items[key] = {
      sku: trim(offer.sku),
      ean: trim(r.product_codes?.[0]),
      main: trim(r.default_image),
      extra: (r.additional_images || []).join('\n'),
      points: Array.from({ length: 5 }, (_, i) => trim(r.summary_points?.[i])),
    });
    if (r === rows[0]) s.points = [...v.points];
    if (JSON.stringify(v.points) !== JSON.stringify(s.points)) s.pointMode = 'each';
    if (v.main !== s.main || v.extra !== s.extra) shared = false;
    b.main ??= v.main;
    b.extra ??= v.extra;
    if (v.main !== b.main) s.imageMode = 'each';
    if (v.extra !== b.extra) s.galleryMode = 'each';
    b.colour ??= detail(r, 274);
    if (b.colour !== detail(r, 274)) v.colour = detail(r, 274);
    a.width ??= detail(r, 1);
    a.length ??= detail(r, 2);
    for (const [k, value] of [
      ['price', trim(offer.price)],
      ['weight', detail(r, 145)],
      ['sale', trim(offer.sale_price)],
    ]) {
      a[k] ??= value;
      if (a[k] !== value) v[k] = value;
    }
    if (trim(offer.stock) !== s.stock) v.stock = trim(offer.stock);
  }
  for (const [mode, key] of [
    ['imageMode', 'main'],
    ['galleryMode', 'extra'],
  ]) {
    const same = (axis) =>
      axis.every((o) => {
        const subset = rows.filter((r) => trim(r[axis === s.a ? 'variant_1' : 'variant_2'].name) === o.name);
        const vals = subset.map((r) =>
          key === 'main' ? trim(r.default_image) : (r.additional_images || []).join('\n'),
        );
        o[key] = vals[0];
        return vals.every((v) => v === vals[0]);
      });
    const first = same(s.a),
      group = same(s.b);
    s[mode] = Object.values(s.items).every((v) => v[key] === s[key])
      ? 'shared'
      : group
        ? 'group'
        : first
          ? 'first'
          : 'each';
  }
  if (s.a.length * s.b.length !== rows.length)
    throw Error('This product does not contain a complete variation grid.');
  return s;
}
function replaceDraft(s) {
  state = s;
  imported = [];
  go(0);
}
$('#source').onchange = async (e) => {
  const file = e.target.files[0];
  if (!file) return;
  try {
    const importedState = fromJSON(JSON.parse(await file.text()));
    confirmAction(
      'Import ' + Object.keys(importedState.items).length + ' variations?',
      'This replaces your current draft with supported fields. Check shared material, dimensions, sale dates and commission before publishing.',
      'Import listing',
      () => replaceDraft(importedState),
    );
  } catch (e) {
    alertUser('Import failed. ' + e.message);
  } finally {
    $('#source').value = '';
  }
};
$('#import').prepend(icon('upload'));
$('#import').onclick = () => $('#source').click();
$('#reset').prepend(icon('plus'));
$('#reset').onclick = () =>
  confirmAction(
    'Start a new listing?',
    'Your current draft on this device will be replaced. Download its JSON first if you need a copy.',
    'New listing',
    () => replaceDraft(blank()),
  );
$('#account').onclick = () => {
  if (!config.user)
    return popup(
      'Listing Studio',
      note('Local draft mode · OnBuy UK'),
      hint(
        'You can prepare listings and export JSON. Live publishing is disabled until store credentials and an administrator are configured.',
      ),
    );
  popup(
    config.user,
    hint(config.stores.length + ' stores configured'),
    config.back &&
      button('Back to OnCommerce Manager', () => location.assign('/#' + config.back), '', 'back'),
    button('Sign out', async () => {
      await fetch('/api/logout', { method: 'POST' });
      location.assign('/');
    }),
  );
};
if (config.user) {
  $('#jobs').onclick = historyView;
  poll();
  setInterval(poll, 45000);
}
document.addEventListener('keydown', (e) => {
  if (
    e.key === 'Enter' &&
    step === 6 &&
    !modal.open &&
    (e.target === document.body || e.target === document.querySelector('nav .active'))
  ) {
    e.preventDefault();
    advance();
  }
});
if (step > 0 && basicsError()) step = 0;
if (step > 1 && axesError()) step = 1;
render();

if (config.user && location.hash === '#submissions') historyView().catch((e) => alertUser(e.message));
'''


STUDIO_CSS = r'''@font-face {
  font-family: Inter;
  src: url(inter.woff2) format('woff2');
  font-weight: 100 900;
  font-display: swap;
}
:root {
  --ink: #191b32;
  --sub: #697188;
  --line: #e3e5ee;
  --purple: #6844e9;
  --tint: #f1edff;
  --green: #127e5a;
  --red: #c0394d;
}
* {
  box-sizing: border-box;
}
body {
  margin: 0;
  background: #f6f7fb;
  color: var(--ink);
  font:
    14px/1.5 Inter,
    system-ui,
    sans-serif;
  letter-spacing: -0.015em;
}
button,
input,
select,
textarea {
  font: inherit;
  color: inherit;
  letter-spacing: inherit;
}
[hidden] {
  display: none !important;
}
button,
.button {
  display: inline-flex;
  gap: 8px;
  align-items: center;
  justify-content: center;
  font-weight: 570;
  border-radius: 9px;
  border: 1px solid #dcdfea;
  background: white;
  padding: 9px 15px;
  cursor: pointer;
  box-shadow: 0 1px 2px #191b3207;
  transition: 0.18s;
  text-decoration: none;
  white-space: nowrap;
}
button:hover,
.button:hover {
  background: #faf9ff;
  border-color: #c0acf9;
  color: #5931cf;
}
button:active {
  transform: translateY(1px);
}
button:disabled {
  opacity: 0.52;
  cursor: default;
}
button:focus-visible,
.button:focus-visible {
  outline: 3px solid #b9a6ff;
}
.primary {
  background: var(--purple);
  border-color: #5a37db;
  color: white;
  padding: 11px 19px;
  box-shadow:
    0 3px 5px #6335e81c,
    inset 0 1px #ffffff2b;
}
.primary:hover {
  background: #5530d1;
  color: white;
  border-color: #5431ca;
}
.link {
  color: var(--purple);
  padding: 5px 0;
  border: 0;
  background: transparent;
  box-shadow: none;
}
.danger {
  color: var(--red);
}
.i {
  width: 18px;
  height: 18px;
  stroke: currentColor;
  fill: none;
  stroke-width: 1.8;
  stroke-linecap: round;
  stroke-linejoin: round;
  flex: none;
}
.wrap {
  width: min(1180px, 92%);
  margin: auto;
}
.bar,
.tools,
.identity,
.market,
.action,
.titleRow,
.radio,
.stat,
.fieldTop,
.pair,
.row {
  display: flex;
  align-items: center;
  gap: 12px;
}
.spacer {
  flex: 1;
}
header {
  background: #fff;
  border-bottom: 1px solid var(--line);
}
header .bar {
  height: 74px;
  gap: 21px;
}
.identity {
  font-weight: 730;
  font-size: 20px;
  letter-spacing: -0.045em;
  gap: 10px;
}
.market {
  border-left: 1px solid var(--line);
  padding-left: 20px;
  font-weight: 550;
  color: #51586f;
  gap: 9px;
}
.market svg {
  border-radius: 2px;
}
#saved {
  color: var(--sub);
  font-size: 13px;
  display: flex;
  align-items: center;
  gap: 7px;
}
#saved svg {
  color: var(--green);
  width: 19px;
  height: 19px;
}
#account {
  background: #eee9ff;
  color: #6141d9;
  border: 1px solid #e3dcff;
  border-radius: 50%;
  width: 36px;
  height: 36px;
  padding: 0;
  font-size: 13px;
  font-weight: 680;
}
.heading {
  margin: 32px 0 24px;
  gap: 14px;
}
h1,
h2,
h3,
p {
  margin: 0;
}
h1 {
  font-size: 30px;
  font-weight: 715;
  letter-spacing: -0.045em;
}
h2 {
  font-size: 20px;
  font-weight: 675;
  letter-spacing: -0.036em;
}
h3 {
  font-size: 16px;
  font-weight: 640;
  letter-spacing: -0.028em;
}
.draft,
.pill {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  background: #eceef5;
  border: 1px solid #e0e3ed;
  border-radius: 24px;
  padding: 3px 10px;
  color: #596075;
  font-size: 12px;
  font-weight: 560;
}
.draft:before {
  content: '';
  width: 6px;
  height: 6px;
  background: #858da3;
  border-radius: 50%;
}
.pill {
  color: var(--purple);
  background: var(--tint);
  border: 0;
}
.tools {
  gap: 10px;
}
.panel,
nav,
dialog {
  background: #fff;
  border: 1px solid var(--line);
  border-radius: 16px;
  box-shadow:
    0 3px 7px #1f174204,
    0 1px 2px #191b3204;
}
nav {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  padding: 20px 24px;
  margin-bottom: 24px;
  overflow: auto;
  scrollbar-width: thin;
}
nav button {
  padding: 0;
  border: 0;
  background: none;
  color: var(--sub);
  box-shadow: none;
  font-size: 13px;
  gap: 9px;
}
nav button span {
  display: grid;
  place-items: center;
  border-radius: 50%;
  width: 29px;
  height: 29px;
  border: 1px solid #dce0ec;
  background: #f8f9fc;
  font-weight: 600;
  font-size: 13px;
}
nav button.active {
  color: var(--purple);
  font-weight: 680;
}
.active span {
  background: var(--purple);
  color: white;
  border-color: var(--purple);
  box-shadow: 0 0 0 4px var(--tint);
}
.done span {
  color: white;
  background: #229974;
  border-color: #229974;
}
nav i {
  height: 1px;
  flex: 1;
  background: #dfe2ec;
  min-width: 12px;
  max-width: 56px;
}
#layout {
  display: grid;
  grid-template-columns: minmax(0, 2.14fr) minmax(295px, 1fr);
  align-items: start;
  gap: 24px;
  margin-bottom: 56px;
}
#editor,
#preview {
  min-width: 0;
}
.screen {
  padding: 28px 30px;
  animation: enter 0.28s both;
}
@keyframes enter {
  from {
    opacity: 0.3;
    transform: translateY(5px);
  }
}
.titleRow {
  gap: 13px;
  margin-bottom: 26px;
}
.titleIcon {
  display: grid;
  place-items: center;
  background: var(--tint);
  color: var(--purple);
  width: 44px;
  height: 44px;
  border-radius: 12px;
  flex: none;
}
.titleIcon svg {
  width: 23px;
  height: 23px;
}
.muted,
p,
small {
  color: var(--sub);
  font-size: 13px;
  font-weight: 420;
}
.titleRow p {
  margin-top: 2px;
  font-size: 14px;
}
.grid,
.stack {
  display: grid;
  gap: 20px;
  align-items: start;
}
.grid {
  grid-template-columns: repeat(2, minmax(0, 1fr));
}
.stack {
  grid-template-columns: minmax(0, 1fr);
}
label,
.field {
  display: block;
  font-size: 14px;
  font-weight: 570;
  min-width: 0;
}
.fieldTop {
  margin-bottom: 8px;
  gap: 4px;
}
.required {
  color: #e15367;
}
input,
select,
textarea,
.rich {
  background: white;
  border: 1px solid #d9ddea;
  box-shadow: 0 1px 3px #21175505;
  outline: none;
  border-radius: 9px;
  padding: 12px 14px;
  width: 100%;
  display: block;
  font-weight: 420;
  transition: 0.18s;
  min-width: 0;
}
input:focus,
select:focus,
textarea:focus,
.rich:focus {
  border-color: #8c6cff;
  box-shadow: 0 0 0 3px #eee9ff;
}
textarea {
  resize: vertical;
  line-height: 1.6;
}
input::placeholder,
textarea::placeholder,
.rich:empty:before {
  color: #9299ae;
  opacity: 1;
}
.counter {
  position: absolute;
  right: 14px;
  bottom: 10px;
  color: var(--sub);
  font-size: 12px;
  font-weight: 450;
}
#productTitle {
  height: 93px;
  resize: none;
  padding-bottom: 27px;
}
hr {
  margin: 4px 0;
  border: 0;
  border-top: 1px solid var(--line);
}
.intro p {
  margin-top: 4px;
}
.pair {
  position: relative;
  gap: 40px;
}
.pair > label {
  flex: 1;
}
.pair > .i {
  position: absolute;
  left: calc(50% - 9px);
  bottom: 14px;
  color: #9299ae;
}
.action {
  padding: 20px 30px;
  border-top: 1px solid #ececf3;
  flex-wrap: wrap;
}
.action small {
  display: flex;
  gap: 7px;
  align-items: center;
}
#preview {
  padding: 22px;
  position: sticky;
  top: 18px;
}
#preview .bar {
  gap: 9px;
  margin-bottom: 18px;
}
#preview .bar > .i {
  color: var(--purple);
  width: 20px;
  height: 20px;
}
.live {
  color: #148060;
  display: flex;
  gap: 6px;
  align-items: center;
  font-weight: 550;
  font-size: 12px;
}
.live:before {
  content: '';
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: #24ba87;
  box-shadow: 0 0 0 3px #e3f9f0;
}
.photo {
  width: 100%;
  aspect-ratio: 1.79;
  display: grid;
  place-items: center;
  background: linear-gradient(125deg, #f6f4ff, #f0ebff);
  border-radius: 11px;
  overflow: hidden;
  margin-bottom: 18px;
  position: relative;
}
.photo img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  position: absolute;
}
#preview h3,
#preview p,
.note,
.row b,
summary,
dialog {
  overflow-wrap: anywhere;
}
#preview h3 {
  margin: 4px 0;
}
#preview .bar h3 {
  margin: 0;
}
#preview hr {
  margin: 19px 0;
}
#pbrand {
  font-size: 13px;
  color: var(--purple);
  font-weight: 560;
}
#ptitle {
  font-size: 17px;
}
#pprice {
  font-size: 21px;
  font-weight: 690;
  letter-spacing: -0.04em;
  margin-top: 10px;
}
.stat {
  font-size: 13px;
  gap: 9px;
  margin-top: 12px;
  color: var(--sub);
}
.stat svg {
  width: 16px;
}
.stat b {
  font-weight: 600;
  color: var(--ink);
  margin-left: auto;
}
.stat em {
  font-style: normal;
  color: var(--sub);
  font-weight: 460;
}
.row {
  flex-wrap: wrap;
  gap: 10px;
}
.note {
  font-size: 13px;
  padding: 13px 15px;
  border-radius: 10px;
  background: #f5f3ff;
  color: #58459c;
}
.warn {
  background: #fff5df;
  color: #85500c;
}
.error {
  background: #fff0f2;
  color: #98293b;
}
.good {
  background: #e7f9f2;
  color: var(--green);
}
.radio {
  flex-wrap: wrap;
  gap: 8px;
}
.radio button {
  font-size: 13px;
}
.radio .selected {
  background: var(--tint);
  border-color: #ac99fd;
  color: #5733cb;
}
.group,
details {
  border: 1px solid var(--line);
  border-radius: 12px;
  padding: 16px;
}
summary {
  cursor: pointer;
  font-weight: 600;
}
details[open] > summary {
  margin-bottom: 16px;
}
details + details {
  margin-top: 10px;
}
.scroll {
  overflow: auto;
  max-height: 520px;
}
table {
  border-collapse: collapse;
  width: 100%;
  font-size: 13px;
}
th,
td {
  text-align: left;
  border-bottom: 1px solid var(--line);
  padding: 9px 5px;
}
th {
  font-weight: 600;
  color: #60677e;
  position: sticky;
  top: 0;
  background: white;
  z-index: 1;
}
td:first-child {
  min-width: 112px;
  overflow-wrap: anywhere;
}
td input {
  min-width: 92px;
  padding: 9px 10px;
}
td button {
  padding: 6px;
}
td .code {
  min-width: 160px;
}
.rich {
  min-height: 240px;
  overflow: auto;
  max-height: 540px;
}
.rich:empty:before {
  content: attr(data-placeholder);
}
.rich p,
.description p {
  color: inherit;
  font-size: inherit;
  margin: 0.65em 0;
}
.format button {
  padding: 6px 10px;
  min-width: 32px;
}
pre {
  white-space: pre-wrap;
  overflow-wrap: anywhere;
  max-height: 460px;
  overflow: auto;
  margin: 0;
  background: #20223b;
  color: #e6e5ff;
  padding: 17px;
  border-radius: 10px;
  font-size: 12px;
}
dialog {
  width: min(560px, 94%);
  padding: 26px;
  color: var(--ink);
  box-shadow: 0 20px 80px #191b3244;
  max-height: 88vh;
}
dialog[open] {
  animation: enter 0.25s;
}
dialog::backdrop {
  background: #170e3855;
  backdrop-filter: blur(4px);
}
dialog .bar {
  margin-bottom: 18px;
}
#message {
  position: fixed;
  bottom: 20px;
  left: 50%;
  transform: translateX(-50%);
  padding: 14px 20px;
  max-width: 92%;
  background: #212139;
  color: white;
  box-shadow: 0 4px 16px #2222;
  border-radius: 10px;
  z-index: 5;
}
#message[hidden] {
  display: none;
}
.messages:empty {
  display: none;
}
.messages {
  margin: 0 30px 20px;
}
.thumb {
  display: flex;
  gap: 6px;
  flex-wrap: wrap;
}
.thumb img {
  border-radius: 8px;
  object-fit: cover;
  width: 66px;
  height: 66px;
  border: 1px solid var(--line);
}
@media (min-width: 1460px) {
  .heading {
    margin: 42px 0 28px;
  }
  .screen {
    padding: 32px;
  }
  .stack {
    gap: 23px;
  }
}
@media (max-width: 1080px) {
  nav {
    gap: 8px;
    padding: 17px;
  }
  .wrap {
    width: 94%;
  }
  nav button {
    font-size: 12px;
    gap: 6px;
  }
  #layout {
    gap: 16px;
  }
  .screen {
    padding: 22px;
  }
  .grid {
    gap: 14px;
  }
  .action {
    padding: 18px 22px;
  }
}
@media (max-width: 880px) {
  #layout {
    grid-template-columns: 100%;
  }
  #preview {
    position: static;
  }
  .photo {
    max-height: 225px;
  }
  .market {
    display: none;
  }
  header .bar {
    height: 62px;
    gap: 12px;
  }
  .heading {
    margin: 22px 0 16px;
  }
  nav {
    margin-bottom: 16px;
  }
  nav i {
    min-width: 20px;
  }
  #saved {
    font-size: 0;
    gap: 0;
  }
}
@media (max-width: 600px) {
  .wrap {
    width: 92%;
  }
  .identity {
    font-size: 17px;
    gap: 7px;
  }
  .identity img {
    width: 30px;
    height: 30px;
  }
  #jobs {
    font-size: 12px;
    padding: 6px;
  }
  h1 {
    font-size: 24px;
  }
  .heading {
    flex-wrap: wrap;
    gap: 9px;
  }
  .tools {
    width: 100%;
    margin-top: 4px;
  }
  .tools button {
    font-size: 13px;
    padding: 8px 12px;
  }
  .screen,
  #preview {
    padding: 18px;
  }
  .grid,
  .pair {
    display: grid;
    grid-template-columns: 100%;
    gap: 15px;
  }
  .pair > .i {
    display: none;
  }
  .titleRow {
    margin-bottom: 20px;
  }
  h2 {
    font-size: 18px;
  }
  .titleRow p {
    font-size: 13px;
  }
  input,
  textarea,
  select {
    font-size: 16px;
  }
  .action {
    padding: 15px;
    gap: 6px;
  }
  .action small {
    display: none;
  }
  .action button {
    font-size: 13px;
    padding: 10px;
  }
  .messages {
    margin: 0 16px 16px;
  }
  .counter {
    bottom: 5px;
  }
  #productTitle {
    height: 115px;
  }
  dialog {
    padding: 18px;
  }
}
@media (prefers-reduced-motion: reduce) {
  * {
    transition: none !important;
    animation: none !important;
  }
}
.unavailable {
  position: absolute;
  bottom: 4px;
  padding: 3px 9px;
  background: #fff9;
  border-radius: 6px;
  color: #833b20;
  font-size: 11px;
}
.missing {
  background: #fff4ef;
  color: #903e20;
  display: grid;
  place-items: center;
  border-radius: 8px;
  width: 66px;
  height: 66px;
  font-size: 11px;
}
@media (min-width: 881px) and (max-height: 870px) {
  header .bar {
    height: 62px;
  }
  .heading {
    margin: 19px 0 16px;
  }
  nav {
    padding: 15px 22px;
    margin-bottom: 18px;
  }
  .screen {
    padding: 21px 26px;
  }
  .screen > .stack {
    gap: 15px;
  }
  .titleRow {
    margin-bottom: 18px;
  }
  .action {
    padding: 14px 26px;
  }
  #productTitle {
    height: 83px;
  }
  .fieldTop {
    margin-bottom: 6px;
  }
  #preview {
    padding: 19px;
  }
  #preview hr {
    margin: 14px 0;
  }
  .stat {
    margin-top: 10px;
  }
}
@media (min-width: 881px) and (max-height: 780px) {
  .screen > .stack {
    gap: 12px;
  }
  .screen {
    padding: 18px 24px;
  }
  .heading {
    margin: 14px 0;
  }
  .titleRow {
    margin-bottom: 15px;
  }
  .action {
    padding: 12px 24px;
  }
  #productTitle {
    height: 76px;
  }
  .pair input,
  .grid input {
    padding: 10px 12px;
  }
  .pair > .i {
    bottom: 12px;
  }
}
.grid>div>.bar{align-items:flex-end;gap:8px}.grid>div>.bar label{flex:1}.grid>div>.bar button{font-size:12px;padding-bottom:13px}
dialog button{white-space:normal}
@media(max-width:600px){header .identity{font-size:14px}header .bar{gap:6px}#saved{display:none}}
'''


INTER_LICENSE = r'''Google Inc.

This Font Software is licensed under the SIL Open Font License, Version 1.1.
This license is copied below, and is also available with a FAQ at:
http://scripts.sil.org/OFL


-----------------------------------------------------------
SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
-----------------------------------------------------------

PREAMBLE
The goals of the Open Font License (OFL) are to stimulate worldwide
development of collaborative font projects, to support the font creation
efforts of academic and linguistic communities, and to provide a free and
open framework in which fonts may be shared and improved in partnership
with others.

The OFL allows the licensed fonts to be used, studied, modified and
redistributed freely as long as they are not sold by themselves. The
fonts, including any derivative works, can be bundled, embedded,
redistributed and/or sold with any software provided that any reserved
names are not used by derivative works. The fonts and derivatives,
however, cannot be released under any other type of license. The
requirement for fonts to remain under this license does not apply
to any document created using the fonts or their derivatives.

DEFINITIONS
"Font Software" refers to the set of files released by the Copyright
Holder(s) under this license and clearly marked as such. This may
include source files, build scripts and documentation.

"Reserved Font Name" refers to any names specified as such after the
copyright statement(s).

"Original Version" refers to the collection of Font Software components as
distributed by the Copyright Holder(s).

"Modified Version" refers to any derivative made by adding to, deleting,
or substituting -- in part or in whole -- any of the components of the
Original Version, by changing formats or by porting the Font Software to a
new environment.

"Author" refers to any designer, engineer, programmer, technical
writer or other person who contributed to the Font Software.

PERMISSION & CONDITIONS
Permission is hereby granted, free of charge, to any person obtaining
a copy of the Font Software, to use, study, copy, merge, embed, modify,
redistribute, and sell modified and unmodified copies of the Font
Software, subject to the following conditions:

1) Neither the Font Software nor any of its individual components,
in Original or Modified Versions, may be sold by itself.

2) Original or Modified Versions of the Font Software may be bundled,
redistributed and/or sold with any software, provided that each copy
contains the above copyright notice and this license. These can be
included either as stand-alone text files, human-readable headers or
in the appropriate machine-readable metadata fields within text or
binary files as long as those fields can be easily viewed by the user.

3) No Modified Version of the Font Software may use the Reserved Font
Name(s) unless explicit written permission is granted by the corresponding
Copyright Holder. This restriction only applies to the primary font name as
presented to the users.

4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
Software shall not be used to promote, endorse or advertise any
Modified Version, except to acknowledge the contribution(s) of the
Copyright Holder(s) and the Author(s) or with their explicit written
permission.

5) The Font Software, modified or unmodified, in part or in whole,
must be distributed entirely under this license, and must not be
distributed under any other license. The requirement for fonts to
remain under this license does not apply to any document created
using the Font Software.

TERMINATION
This license becomes null and void if any of the above conditions are
not met.

DISCLAIMER
THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
OTHER DEALINGS IN THE FONT SOFTWARE.
'''


MARK = r'''<svg viewBox="0 0 40 40" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="a" x2="1" y2="1"><stop stop-color="#8962ff"/><stop offset="1" stop-color="#5234dc"/></linearGradient></defs><rect width="40" height="40" rx="11" fill="url(#a)"/><path d="M8 24l12 6 12-6M8 19l12 6 12-6" stroke="white" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M8.4 13.5l11-5.6q.6-.3 1.2 0l11 5.6q1.2.7 0 1.4l-11 5.6q-.6.3-1.2 0l-11-5.6q-1.2-.7 0-1.4" fill="white"/></svg>
'''


PACKAGE = r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 208" fill="none">
<defs>
 <linearGradient id="face" x2=".65" y2="1"><stop stop-color="#bfaaff"/><stop offset="1" stop-color="#9169f6"/></linearGradient>
 <linearGradient id="side" x2=".9" y2=".4"><stop stop-color="#7046e5"/><stop offset="1" stop-color="#9866fa"/></linearGradient>
 <linearGradient id="lid" x2=".4" y2="1"><stop stop-color="#e7dcff"/><stop offset="1" stop-color="#c9b7ff"/></linearGradient>
 <linearGradient id="tag" x2=".2" y2="1"><stop stop-color="#ffda9a"/><stop offset="1" stop-color="#ff9e54"/></linearGradient>
 <filter id="blur" x="-70%" y="-200%" width="240%" height="500%"><feGaussianBlur stdDeviation="8"/></filter>
 <pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#c5b4fc" opacity=".35"/></pattern>
</defs>
<rect width="360" height="208" fill="url(#dots)"/>
<ellipse cx="181" cy="171" rx="65" ry="8" fill="#8d61f6" opacity=".26" filter="url(#blur)"/>
<path d="M59 146C-6 45 296 14 310 83S101 194 59 146Z" stroke="#cbbbf9" stroke-width="1.4" stroke-dasharray="4 5" transform="rotate(-9 180 110)"/>
<path d="M113 75L179 108V178L116 146Q113 145 113 141Z" fill="url(#face)"/>
<path d="M179 108L245 75V141Q245 145 242 146L179 178Z" fill="url(#side)"/>
<path d="M113 75L176 44Q179 42 182 44L245 75L179 108Z" fill="url(#lid)"/>
<path d="M113 75L179 108L245 75M179 108V177" stroke="#f3eaff" stroke-width="1.5" opacity=".65"/>
<path d="M138 62.7L154 54.8L220 87.5L204 95.5Z" fill="#fff" opacity=".84"/>
<path d="M204 95.5L220 87.5V112L217 111L213 115L209 114L204 119Z" fill="#e6daff"/>
<path d="M127 119L152 131V150L127 138Z" fill="#fff" opacity=".94"/>
<path d="M131 126L147 134M131 131L141 136" stroke="#a58aeb" stroke-width="2" stroke-linecap="round"/>
<path d="M212 91C265 30 285 114 252 115C240 115 239 102 254 102" stroke="#5631bd" stroke-width="2.4" stroke-linecap="round"/>
<g transform="rotate(26 250 126)"><path d="M235 112L247 101Q250 99 253 101L265 112V148Q265 151 262 151H238Q235 151 235 148Z" fill="#ea813a"/><path d="M233 110L245 99Q248 97 251 99L263 110V146Q263 149 260 149H236Q233 149 233 146Z" fill="url(#tag)"/><circle cx="248" cy="108" r="3.5" fill="#773999"/><path d="M241 138H255M241 133H250" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/></g>
<path d="M256 86Q269 91 256 109" stroke="#5731bb" stroke-width="2.4" stroke-linecap="round"/>
<path d="M94 46Q95 57 105 58Q95 59 94 70Q93 59 83 58Q93 57 94 46M273 36Q274 44 281 45Q274 46 273 54Q272 46 265 45Q272 44 273 36" fill="#865cf8"/>
<path d="M82 116Q83 124 90 125Q83 126 82 134Q81 126 74 125Q81 124 82 116M228 31Q229 39 236 40Q229 41 228 49Q227 41 220 40Q227 39 228 31" fill="#ffae54"/>
<circle cx="121" cy="37" r="3" fill="#c2a5ff"/><circle cx="292" cy="127" r="4" fill="#b59aff"/><circle cx="55" cy="89" r="3" fill="#aa84ff"/>
</svg>
'''


INTER_FONT = (
    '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'
)
