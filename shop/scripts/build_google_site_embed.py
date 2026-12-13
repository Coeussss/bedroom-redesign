import json
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CATALOG_PATH = BASE_DIR / "data" / "catalog.json"
OUT_EMBED = BASE_DIR / "google-sites-embed.html"

TEMPLATE = r"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1.0,viewport-fit=cover"/>
<title>2700K Room Edit — Bedroom Redesign Shop</title>
<style>
:root{--bg:#12100e;--bg2:#1a1714;--card:#1f1b18;--hover:#26211d;--bdr:#332c25;--bdr2:#4a3f34;--txt:#f5efe6;--mut:#b0a394;--soft:#84786b;--amb:#ffb454;--ambs:rgba(255,180,84,.14);--grn:#63c78d;--grns:rgba(99,199,141,.14);--rst:#e07a5f;--rsts:rgba(224,122,95,.15);--stu:#f6f3ee;--shd:0 10px 28px rgba(0,0,0,.34);--r:15px}
[data-theme="light"]{--bg:#f6f2eb;--bg2:#fdfbf7;--card:#fff;--hover:#fcfaf6;--bdr:#e5ddd1;--bdr2:#cfc2b1;--txt:#221c16;--mut:#685c4f;--soft:#978a7c;--amb:#c47418;--ambs:rgba(196,116,24,.11);--grn:#228751;--grns:rgba(34,135,81,.11);--rst:#c2553a;--rsts:rgba(194,85,58,.11);--stu:#f4f0e8;--shd:0 8px 24px rgba(42,31,18,.08)}
*{box-sizing:border-box}
html,body{margin:0;padding:0;min-height:100%;overflow-x:hidden;background:var(--bg);color:var(--txt);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Inter,Roboto,Helvetica,Arial,sans-serif;font-size:14px;line-height:1.45;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
button,input,select{font:inherit;color:inherit}
.top{position:sticky;top:0;z-index:40;background:color-mix(in srgb,var(--bg) 90%,transparent);backdrop-filter:blur(12px);border-bottom:1px solid var(--bdr)}
.top-in{max-width:1400px;margin:0 auto;padding:10px 16px;display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:10px;min-width:0}
.dot{width:32px;height:32px;flex:0 0 32px;border-radius:9px;background:radial-gradient(circle at 35% 35%,#ffe0a8,var(--amb) 60%,#9b5a14);box-shadow:0 0 18px rgba(255,180,84,.32);display:grid;place-items:center;color:#1c140c;font-weight:800;font-size:12px}
.brand h1{margin:0;font-size:15px;font-weight:700;letter-spacing:.03em;text-transform:uppercase}
.brand p{margin:0;font-size:11.5px;color:var(--mut)}
.acts{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.seg{display:inline-flex;background:var(--bg2);border:1px solid var(--bdr);border-radius:999px;padding:3px;gap:2px}
.seg button{border:none;background:transparent;padding:5px 10px;border-radius:999px;font-size:12px;font-weight:600;color:var(--mut);cursor:pointer;white-space:nowrap}
.seg button.active{background:var(--amb);color:#19120b}
.ibtn{border:1px solid var(--bdr);background:var(--bg2);color:var(--txt);padding:6px 11px;border-radius:999px;font-size:12px;font-weight:600;cursor:pointer;display:inline-flex;align-items:center;gap:5px;white-space:nowrap}
.ibtn:hover{border-color:var(--amb)}
.bagbtn{border:none;background:var(--amb);color:#19120b;padding:7px 14px;border-radius:999px;font-size:12.5px;font-weight:700;cursor:pointer;display:inline-flex;align-items:center;gap:7px;box-shadow:0 4px 14px rgba(255,180,84,.25);white-space:nowrap}
.bagcnt{background:rgba(25,18,11,.16);padding:2px 7px;border-radius:999px;font-size:11px;font-variant-numeric:tabular-nums}
.wrap{max-width:1400px;margin:0 auto;padding:18px 16px 64px}
.hero{display:grid;grid-template-columns:1.55fr 1fr;gap:14px;margin-bottom:18px}
.panel{background:var(--card);border:1px solid var(--bdr);border-radius:var(--r);padding:16px 18px}
.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-bottom:14px}
.kpi{background:var(--bg2);border:1px solid var(--bdr);border-radius:11px;padding:11px 12px}
.klbl{font-size:10.5px;text-transform:uppercase;letter-spacing:.06em;color:var(--mut);margin-bottom:3px}
.kval{font-size:21px;font-weight:800;font-variant-numeric:tabular-nums;letter-spacing:-.02em}
.kval.amb{color:var(--amb)}.kval.grn{color:var(--grn)}
.ksub{font-size:11px;color:var(--mut);margin-top:2px}
.bhead{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:7px;font-size:12px;gap:8px;flex-wrap:wrap}
.bbar{height:10px;border-radius:999px;background:var(--bg2);border:1px solid var(--bdr);overflow:hidden;display:flex}
.bseg{height:100%;transition:width .25s ease}
.leg{display:flex;flex-wrap:wrap;gap:8px 14px;margin-top:10px;font-size:11.5px;color:var(--mut)}
.leg-i{display:inline-flex;align-items:center;gap:5px;cursor:pointer}
.sw{width:9px;height:9px;border-radius:3px}
.rlist{display:grid;grid-template-columns:repeat(2,1fr);gap:8px;margin-top:10px}
.rrow{display:flex;align-items:center;justify-content:space-between;padding:8px 10px;border-radius:10px;background:var(--bg2);border:1px solid var(--bdr);cursor:pointer;font-size:12px}
.rrow:hover,.rrow.active{border-color:var(--amb)}
.rrow .rn{font-weight:600}.rrow .rc{color:var(--soft);font-size:11px;margin-left:3px}.rrow .rp{font-weight:700;font-variant-numeric:tabular-nums;color:var(--amb)}
.tb{display:flex;flex-direction:column;gap:10px;margin-bottom:16px}
.pills{display:flex;gap:7px;overflow-x:auto;padding-bottom:4px;-webkit-overflow-scrolling:touch}
.pill{white-space:nowrap;border:1px solid var(--bdr);background:var(--card);color:var(--mut);padding:7px 12px;border-radius:999px;font-size:12px;font-weight:600;cursor:pointer;display:inline-flex;align-items:center;gap:6px}
.pill.active{background:var(--ambs);border-color:var(--amb);color:var(--amb)}
.crow{display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:space-between}
.cl,.cr{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.cl{flex:1;min-width:220px}
.sbox{position:relative;flex:1;min-width:180px}
.sbox input{width:100%;background:var(--card);border:1px solid var(--bdr);border-radius:10px;padding:8px 10px 8px 30px;font-size:13px;outline:none}
.sbox input:focus,select.ctrl:focus{border-color:var(--amb)}
.sico{position:absolute;left:9px;top:50%;transform:translateY(-50%);color:var(--soft);pointer-events:none;font-size:12px}
select.ctrl{background:var(--card);border:1px solid var(--bdr);border-radius:10px;padding:8px 10px;font-size:12px;outline:none;cursor:pointer}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(275px,1fr));gap:15px}
.card{background:var(--card);border:1px solid var(--bdr);border-radius:var(--r);overflow:hidden;display:flex;flex-direction:column;transition:transform .16s,border-color .16s,box-shadow .16s,opacity .16s}
.card:hover{transform:translateY(-2px);border-color:var(--bdr2);box-shadow:var(--shd)}
.card.ex{opacity:.46;filter:grayscale(.45)}
.media{position:relative;aspect-ratio:4/3.3;background:var(--stu);display:flex;align-items:center;justify-content:center;overflow:hidden;cursor:zoom-in;padding:12px}
.media img{max-width:100%;max-height:100%;object-fit:contain;border-radius:6px;transition:transform .22s}
.card:hover .media img{transform:scale(1.03)}
.btl{position:absolute;top:9px;left:9px;background:rgba(18,16,14,.84);color:#f8e5c8;padding:4px 8px;border-radius:999px;font-size:10.5px;font-weight:700}
.btr{position:absolute;top:9px;right:9px}
.schip{padding:4px 8px;border-radius:999px;font-size:10.5px;font-weight:700;cursor:pointer;border:none}
.schip.ok{background:rgba(20,48,34,.88);color:#8ce4b0}.schip.tb{background:rgba(196,116,24,.92);color:#fff}
.bbl{position:absolute;bottom:9px;left:9px;background:rgba(18,16,14,.8);color:#fff;padding:3px 7px;border-radius:6px;font-size:10.5px;font-weight:600}
.cbody{padding:13px 14px 12px;display:flex;flex-direction:column;flex:1;gap:7px}
.ccat{font-size:10.5px;text-transform:uppercase;letter-spacing:.07em;color:var(--amb);font-weight:700;display:flex;justify-content:space-between}
.ctit{margin:0;font-size:14.5px;font-weight:700;line-height:1.3}
.cst{font-size:11.5px;color:var(--mut);line-height:1.35;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.cnote{font-size:11.5px;color:var(--soft);background:var(--bg2);border-left:2px solid var(--bdr2);padding:5px 8px;border-radius:0 6px 6px 0}
.sflag{font-size:11px;color:var(--mut);display:flex;align-items:center;gap:5px;flex-wrap:wrap}
.dp{display:inline-flex;padding:2px 6px;border-radius:999px;font-size:10px;font-weight:700}
.dp.dn{background:var(--grns);color:var(--grn)}.dp.up{background:var(--rsts);color:var(--rst)}.dp.pk{background:var(--ambs);color:var(--amb)}
.pblk{margin-top:auto;padding-top:9px;border-top:1px solid var(--bdr);display:flex;align-items:flex-end;justify-content:space-between;gap:8px}
.pmain{font-size:20px;font-weight:800;font-variant-numeric:tabular-nums;line-height:1.1}
.punit{font-size:11px;color:var(--mut);margin-top:2px;font-variant-numeric:tabular-nums}
.pest{font-size:11px;color:var(--soft);text-decoration:line-through;margin-left:5px;font-weight:500}
.cfoot{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:9px 14px 13px}
.qstep{display:inline-flex;align-items:center;background:var(--bg2);border:1px solid var(--bdr);border-radius:8px;overflow:hidden}
.qstep button{border:none;background:transparent;width:28px;height:30px;cursor:pointer;font-weight:700}
.qstep button:hover{background:var(--bdr)}
.qstep span{min-width:24px;text-align:center;font-weight:700;font-size:12px;font-variant-numeric:tabular-nums}
.brow{display:flex;gap:6px;align-items:center}
.bsm{border:1px solid var(--bdr);background:var(--bg2);color:var(--txt);padding:6px 9px;border-radius:8px;font-size:11.5px;font-weight:600;cursor:pointer}
.bsm:hover{border-color:var(--amb);color:var(--amb)}
.bsm.in{border-color:var(--grn);color:var(--grn);background:var(--grns)}
.bshop{background:var(--amb);color:#19120b;border:none;padding:7px 11px;border-radius:8px;font-size:11.5px;font-weight:700;display:inline-flex;align-items:center;gap:4px;cursor:pointer}
.mbgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:10px}
.mbt{position:relative;aspect-ratio:1/1;background:var(--stu);border-radius:13px;overflow:hidden;border:1px solid var(--bdr);cursor:pointer;display:flex;align-items:center;justify-content:center;padding:10px}
.mbt img{max-width:100%;max-height:100%;object-fit:contain}
.mbov{position:absolute;inset:auto 0 0 0;background:linear-gradient(transparent,rgba(16,13,10,.92) 40%);padding:22px 10px 8px;color:#fff;display:flex;justify-content:space-between;align-items:flex-end;gap:6px}
.mbn{font-size:11.5px;font-weight:600;line-height:1.2;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.mbp{font-size:13px;font-weight:800;color:#ffb454;white-space:nowrap;font-variant-numeric:tabular-nums}
.lwrap{background:var(--card);border:1px solid var(--bdr);border-radius:var(--r);overflow-x:auto;-webkit-overflow-scrolling:touch}
table.led{width:100%;border-collapse:collapse;min-width:680px}
table.led th{text-align:left;padding:10px 12px;font-size:10.5px;text-transform:uppercase;letter-spacing:.06em;color:var(--mut);border-bottom:1px solid var(--bdr);background:var(--bg2)}
table.led td{padding:9px 12px;border-bottom:1px solid var(--bdr);vertical-align:middle}
table.led tr:last-child td{border-bottom:none}
.thm{width:44px;height:44px;border-radius:7px;background:var(--stu);padding:3px;object-fit:contain;cursor:zoom-in}
.num{text-align:right;font-variant-numeric:tabular-nums}
.dbk{position:fixed;inset:0;background:rgba(0,0,0,.6);backdrop-filter:blur(4px);z-index:60;opacity:0;pointer-events:none;transition:opacity .2s}
.dbk.open{opacity:1;pointer-events:auto}
.drw{position:fixed;top:0;right:0;bottom:0;width:min(450px,100vw);background:var(--bg2);border-left:1px solid var(--bdr);z-index:65;transform:translateX(100%);transition:transform .22s ease;display:flex;flex-direction:column}
.drw.open{transform:translateX(0)}
.dhd{padding:15px 18px;border-bottom:1px solid var(--bdr);display:flex;justify-content:space-between;align-items:center}
.dhd h2{margin:0;font-size:16px}
.dbd{flex:1;overflow-y:auto;padding:14px 16px;display:flex;flex-direction:column;gap:12px}
.bg{background:var(--card);border:1px solid var(--bdr);border-radius:11px;overflow:hidden}
.bgh{padding:9px 12px;background:var(--bg);border-bottom:1px solid var(--bdr);display:flex;justify-content:space-between;font-weight:700;font-size:12.5px}
.bi{padding:9px 12px;display:flex;align-items:center;gap:9px;border-bottom:1px solid var(--bdr)}
.bi:last-child{border-bottom:none}
.bi img{width:40px;height:40px;border-radius:6px;background:var(--stu);object-fit:contain;padding:2px}
.bii{flex:1;min-width:0}
.bit{font-size:12px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.bis{font-size:10.5px;color:var(--mut)}
.dft{padding:14px 16px;border-top:1px solid var(--bdr);background:var(--card);display:flex;flex-direction:column;gap:8px}
.tln{display:flex;justify-content:space-between;font-size:12.5px;color:var(--mut)}
.tln.g{font-size:17px;font-weight:800;color:var(--txt);padding-top:6px;border-top:1px solid var(--bdr)}
.mbk{position:fixed;inset:0;background:rgba(0,0,0,.74);backdrop-filter:blur(5px);z-index:80;display:none;align-items:center;justify-content:center;padding:14px}
.mbk.open{display:flex}
.mod{width:min(820px,100%);max-height:92vh;overflow-y:auto;background:var(--card);border:1px solid var(--bdr2);border-radius:18px;display:grid;grid-template-columns:1fr 1.1fr}
.mmed{background:var(--stu);padding:20px;display:flex;align-items:center;justify-content:center;min-height:240px}
.mmed img{max-width:100%;max-height:400px;object-fit:contain;border-radius:8px}
.minf{padding:18px 20px;display:flex;flex-direction:column;gap:10px}
.frow{display:flex;gap:8px;align-items:center}
.frow input{flex:1;background:var(--bg2);border:1px solid var(--bdr);border-radius:8px;padding:7px 9px;font-size:12.5px;min-width:0}
.prep{margin-top:24px;background:var(--card);border:1px solid var(--bdr);border-radius:var(--r);padding:15px 18px}
.plist{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:9px;margin-top:10px}
.pitem{display:flex;align-items:flex-start;gap:9px;padding:9px 11px;border-radius:10px;background:var(--bg2);border:1px solid var(--bdr);cursor:pointer;font-size:12px}
.pitem.done{opacity:.55;text-decoration:line-through}
.pitem input{accent-color:var(--amb);margin-top:2px}
@media(max-width:960px){.hero{grid-template-columns:1fr}}
@media(max-width:720px){.kpis{grid-template-columns:repeat(2,1fr)}.mod{grid-template-columns:1fr}}
@media(max-width:520px){.top-in{padding:10px 12px}.wrap{padding:14px 12px 56px}.rlist{grid-template-columns:1fr}.grid{grid-template-columns:1fr}.kval{font-size:18px}.brand p{display:none}}
@media print{.top,.tb,.drw,.dbk,.mbk{display:none!important}body{background:#fff;color:#000}}
</style>
</head>
<body>
<header class="top">
  <div class="top-in">
    <div class="brand">
      <div class="dot">27K</div>
      <div><h1>2700K Room Edit</h1><p id="bsub">Curated Bedroom Redesign Store · 20 Picks</p></div>
    </div>
    <div class="acts">
      <div class="seg" id="pmSw">
        <button data-mode="live" class="active">Live</button>
        <button data-mode="planner">Planner</button>
        <button data-mode="est">Est.</button>
      </div>
      <button class="ibtn" id="thBtn">☀ Light</button>
      <button class="ibtn" id="rsBtn">↺</button>
      <button class="bagbtn" id="bagBtn"><span>Bag</span><span id="bagTot">£0.00</span><span class="bagcnt" id="bagCnt">20</span></button>
    </div>
  </div>
</header>

<main class="wrap">
  <section class="hero">
    <div class="panel">
      <div class="kpis">
        <div class="kpi"><div class="klbl" id="kmLbl">Live Checkout</div><div class="kval amb" id="kTot">£0.00</div><div class="ksub" id="kTotS">Exact pack math</div></div>
        <div class="kpi"><div class="klbl">Remaining</div><div class="kval grn" id="kRem">£0.00</div><div class="ksub" id="kBudS">of £1,500 target</div></div>
        <div class="kpi"><div class="klbl">Saved vs Est.</div><div class="kval" id="kSav">£0.00</div><div class="ksub" id="kEstS">vs £1,203 est.</div></div>
        <div class="kpi"><div class="klbl">Still To Buy</div><div class="kval" id="kBuy">£0.00</div><div class="ksub" id="kBuyS">0 left</div></div>
      </div>
      <div class="bhead"><strong>Spend by Room Category</strong><span id="bPct" style="color:var(--mut);font-variant-numeric:tabular-nums">0%</span></div>
      <div class="bbar" id="bBar"></div>
      <div class="leg" id="cLeg"></div>
    </div>
    <div class="panel">
      <div style="display:flex;justify-content:space-between;align-items:center"><strong style="font-size:13.5px">Totals by UK Store</strong><span style="font-size:11px;color:var(--mut)">Tap to filter</span></div>
      <div class="rlist" id="rList"></div>
    </div>
  </section>

  <section class="tb">
    <div class="pills" id="cPills"></div>
    <div class="crow">
      <div class="cl">
        <div class="sbox"><span class="sico">🔍</span><input id="qIn" type="text" placeholder="Search items, stores, placement..."/></div>
        <select class="ctrl" id="stSel">
          <option value="all">All Statuses</option>
          <option value="inbag">In Bag</option>
          <option value="tobuy">To Buy</option>
          <option value="purchased">Purchased</option>
          <option value="changed">Price Differs</option>
        </select>
        <select class="ctrl" id="soSel">
          <option value="default">Sort: Room Order</option>
          <option value="line-desc">Total: High → Low</option>
          <option value="line-asc">Total: Low → High</option>
          <option value="unit-desc">Unit: High → Low</option>
          <option value="savings-desc">Biggest Savings</option>
        </select>
      </div>
      <div class="cr">
        <div class="seg" id="vwSw">
          <button data-view="grid" class="active">Shop Grid</button>
          <button data-view="moodboard">Moodboard</button>
          <button data-view="ledger">Table</button>
        </div>
      </div>
    </div>
  </section>

  <section id="show"></section>

  <section class="prep">
    <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap">
      <strong>Room Prep Tasks (2700K Setup)</strong>
      <span style="font-size:11.5px;color:var(--mut)" id="pProg">0 / 3 done</span>
    </div>
    <div class="plist" id="pList"></div>
  </section>
</main>

<div class="dbk" id="dbk"></div>
<aside class="drw" id="drw">
  <div class="dhd"><h2>Your Shopping Bag</h2><button class="ibtn" id="clsBag">✕ Close</button></div>
  <div class="dbd" id="bagBd"></div>
  <div class="dft">
    <div class="tln"><span>Items Subtotal</span><span id="dSub" style="font-variant-numeric:tabular-nums">£0.00</span></div>
    <div class="tln"><span>Planner Comparison</span><span id="dPln" style="font-variant-numeric:tabular-nums">£0.00</span></div>
    <div class="tln g"><span>Grand Total</span><span id="dGrd" style="color:var(--amb);font-variant-numeric:tabular-nums">£0.00</span></div>
    <div style="display:flex;gap:8px;margin-top:4px">
      <button class="bsm" style="flex:1" id="expBtn">↓ Export JSON</button>
      <button class="bshop" style="flex:1;justify-content:center" onclick="window.print()">🖨 Print</button>
    </div>
  </div>
</aside>

<div class="mbk" id="mbk"><div class="mod" id="mCnt"></div></div>

<script>
const CAT=__CATALOG_JSON__;
const COL={"cat-1":"#ffb454","cat-2":"#f2cf7e","cat-3":"#e07a5f","cat-4":"#9b89b3","cat-5":"#63c78d"};
const SK="b27k_gsite_v1";
function defS(){const ov={},pd={};CAT.items.forEach(i=>ov[i.id]={qty:i.qty,inBag:true,purchased:i.purchased,customPrice:null,customUrl:i.url||""});CAT.prepTasks.forEach(t=>pd[t.id]=!!t.done);return{theme:"dark",priceMode:"live",view:"grid",category:"all",retailer:"all",status:"all",sort:"default",search:"",overrides:ov,prepDone:pd}}
let S=(()=>{try{const x=JSON.parse(localStorage.getItem(SK)||"null");if(x&&x.overrides){const b=defS();return{...b,...x,overrides:{...b.overrides,...x.overrides},prepDone:{...b.prepDone,...(x.prepDone||{})}}}}catch(e){}return defS()})();
function sv(){try{localStorage.setItem(SK,JSON.stringify(S))}catch(e){}}
const fmt=n=>"£"+(Number(n)||0).toLocaleString("en-GB",{minimumFractionDigits:2,maximumFractionDigits:2});
const esc=s=>String(s||"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function calc(it){
  const o=S.overrides[it.id],q=o.qty,pu=it.plannerUnit!==null?it.plannerUnit:it.estUnit,el=it.estUnit*q,pl=pu*q;
  let u=pu,l=pl,pk=q,sp=0;
  if(o.customPrice!==null&&o.customPrice!==""&&!isNaN(o.customPrice)){u=Number(o.customPrice);l=u*q}
  else if(S.priceMode==="live"){if(it.livePackPrice!=null){const ps=it.packSize||1;pk=Math.ceil(q/ps);sp=pk*ps-q;l=pk*it.livePackPrice;u=it.liveUnitPrice}}
  else if(S.priceMode==="est"){u=it.estUnit;l=el}
  return{qty:q,inBag:o.inBag,purchased:o.purchased,url:o.customUrl||it.url||"",unit:u,line:l,estLine:el,plannerLine:pl,packs:pk,spares:sp,sav:el-l,diff:l-pl};
}
function imgTag(it,cls=""){return `<img src="${esc(it.imageUrl)}" alt="${esc(it.title)}" class="${cls}" referrerpolicy="no-referrer" loading="lazy" onerror="this.style.opacity='.25'"/>`}
function catN(id){return (CAT.categories[id]&&CAT.categories[id].name)||id}
function catS(id){return (CAT.categories[id]&&CAT.categories[id].short)||id}
function render(){
  document.documentElement.setAttribute("data-theme",S.theme);
  document.getElementById("thBtn").textContent=S.theme==="dark"?"☀ Light":"☾ Dark";
  document.querySelectorAll("#pmSw button").forEach(b=>b.classList.toggle("active",b.dataset.mode===S.priceMode));
  document.querySelectorAll("#vwSw button").forEach(b=>b.classList.toggle("active",b.dataset.view===S.view));
  const items=CAT.items,bud=CAT.targetBudget||1500;
  let tot=0,est=0,pln=0,tbt=0,tbc=0,ibc=0;
  const ct={},cc={},rt={},rc={};
  Object.keys(CAT.categories).forEach(k=>{ct[k]=0;cc[k]=0});
  items.forEach(it=>{
    const c=calc(it);cc[it.categoryId]=(cc[it.categoryId]||0)+1;rc[it.retailer]=(rc[it.retailer]||0)+1;
    if(c.inBag){ibc++;tot+=c.line;est+=c.estLine;pln+=c.plannerLine;ct[it.categoryId]=(ct[it.categoryId]||0)+c.line;rt[it.retailer]=(rt[it.retailer]||0)+c.line;if(!c.purchased){tbt+=c.line;tbc++}}
  });
  document.getElementById("bsub").textContent=`Curated Bedroom Redesign Store · ${items.length} Picks`;
  document.getElementById("kmLbl").textContent={live:"Live Checkout",planner:"Planner Total",est:"Orig. Estimate"}[S.priceMode];
  document.getElementById("kTot").textContent=fmt(tot);
  document.getElementById("kTotS").textContent=S.priceMode==="live"?"Exact pack-size math":S.priceMode==="planner"?`All ${items.length} planner prices`:"Before price hunting";
  const rem=bud-tot,re=document.getElementById("kRem");
  re.textContent=(rem>=0?fmt(rem):"-"+fmt(-rem));re.className="kval "+(rem>=0?"grn":"");
  document.getElementById("kBudS").textContent=`${Math.round(tot/bud*100)}% of £${bud.toLocaleString()} target`;
  const svv=est-tot;document.getElementById("kSav").textContent=(svv>=0?fmt(svv):"-"+fmt(-svv));
  document.getElementById("kEstS").textContent=`vs ${fmt(est)} estimate`;
  document.getElementById("kBuy").textContent=fmt(tbt);document.getElementById("kBuyS").textContent=`${tbc} of ${ibc} remaining`;
  document.getElementById("bagTot").textContent=fmt(tot);document.getElementById("bagCnt").textContent=ibc;
  const pct=Math.min(100,tot/bud*100);document.getElementById("bPct").textContent=`${fmt(tot)} / ${fmt(bud)} (${pct.toFixed(1)}%)`;
  const bar=document.getElementById("bBar"),leg=document.getElementById("cLeg");bar.innerHTML="";leg.innerHTML="";
  Object.entries(CAT.categories).forEach(([cid,inf])=>{
    const v=ct[cid]||0,w=v/bud*100;
    if(w>0)bar.innerHTML+=`<div class="bseg" style="width:${w}%;background:${COL[cid]||'#ffb454'}" title="${inf.name}: ${fmt(v)}"></div>`;
    leg.innerHTML+=`<span class="leg-i" onclick="setCat('${cid}')"><span class="sw" style="background:${COL[cid]||'#ffb454'}"></span><span>${inf.short} <strong style="color:var(--txt)">${fmt(v)}</strong></span></span>`;
  });
  const rets=Object.keys(rc).sort((a,b)=>(rt[b]||0)-(rt[a]||0));
  document.getElementById("rList").innerHTML=rets.map(r=>`<div class="rrow ${S.retailer===r?'active':''}" onclick="togRet('${esc(r)}')"><div><span class="rn">${esc(r)}</span><span class="rc">(${rc[r]})</span></div><div class="rp">${fmt(rt[r]||0)}</div></div>`).join("");
  let ph=`<button class="pill ${S.category==='all'?'active':''}" onclick="setCat('all')">All (${items.length}) <span>${fmt(tot)}</span></button>`;
  Object.entries(CAT.categories).forEach(([cid,inf])=>{ph+=`<button class="pill ${S.category===cid?'active':''}" onclick="setCat('${cid}')">${inf.name} (${cc[cid]||0}) <span>${fmt(ct[cid]||0)}</span></button>`});
  if(S.retailer!=="all")ph+=`<button class="pill active" onclick="togRet('${esc(S.retailer)}')">Store: ${esc(S.retailer)} ✕</button>`;
  document.getElementById("cPills").innerHTML=ph;
  const q=S.search.trim().toLowerCase();
  let fl=items.filter(it=>{
    const c=calc(it);
    if(S.category!=="all"&&it.categoryId!==S.category)return false;
    if(S.retailer!=="all"&&it.retailer!==S.retailer)return false;
    if(S.status==="inbag"&&!c.inBag)return false;
    if(S.status==="tobuy"&&c.purchased)return false;
    if(S.status==="purchased"&&!c.purchased)return false;
    if(S.status==="changed"&&Math.abs(c.diff)<.5)return false;
    if(q&&!`${it.title} ${it.storeTitle} ${it.retailer} ${it.notes} ${it.stockNote} ${catN(it.categoryId)}`.toLowerCase().includes(q))return false;
    return true;
  });
  if(S.sort==="line-desc")fl.sort((a,b)=>calc(b).line-calc(a).line);
  else if(S.sort==="line-asc")fl.sort((a,b)=>calc(a).line-calc(b).line);
  else if(S.sort==="unit-desc")fl.sort((a,b)=>calc(b).unit-calc(a).unit);
  else if(S.sort==="savings-desc")fl.sort((a,b)=>calc(b).sav-calc(a).sav);
  const sh=document.getElementById("show");
  if(!fl.length)sh.innerHTML=`<div class="panel" style="text-align:center;padding:40px;color:var(--mut)">No matching items. <button class="bsm" style="margin-left:8px" onclick="clrF()">Clear</button></div>`;
  else if(S.view==="grid")sh.innerHTML=`<div class="grid">${fl.map(rCard).join("")}</div>`;
  else if(S.view==="moodboard")sh.innerHTML=`<div class="mbgrid">${fl.map(rTile).join("")}</div>`;
  else sh.innerHTML=rLed(fl);
  const dc=CAT.prepTasks.filter(t=>S.prepDone[t.id]).length;
  document.getElementById("pProg").textContent=`${dc} / ${CAT.prepTasks.length} done`;
  document.getElementById("pList").innerHTML=CAT.prepTasks.map(t=>`<label class="pitem ${S.prepDone[t.id]?'done':''}"><input type="checkbox" ${S.prepDone[t.id]?'checked':''} onchange="togP('${t.id}')"/><span>${esc(t.text)}</span></label>`).join("");
  rBag(tot,pln);
}
function rCard(it){
  const c=calc(it);
  const pk=(S.priceMode==="live"&&it.packSize>1)?`<span class="dp pk">${c.packs}× ${it.packSize}-pk (${fmt(it.livePackPrice)}/pk${c.spares?`, +${c.spares} spare`:""})</span>`:"";
  let df="";if(S.priceMode==="live"&&Math.abs(c.diff)>=.5){const u=c.diff>0;df=`<span class="dp ${u?'up':'dn'}">${u?'+':'-'}${fmt(Math.abs(c.diff))} vs plan</span>`}
  return `<article class="card ${c.inBag?'':'ex'}"><div class="media" onclick="openM('${it.id}')">${imgTag(it)}<span class="btl">${esc(it.retailer)}</span><div class="btr" onclick="event.stopPropagation()"><button class="schip ${c.purchased?'ok':'tb'}" onclick="togPur('${it.id}')">${c.purchased?'✓ Purchased':'To Buy'}</button></div>${c.qty>1?`<span class="bbl">Qty ${c.qty}</span>`:''}</div><div class="cbody"><div class="ccat"><span>${esc(catS(it.categoryId))}</span><span style="color:var(--soft);font-weight:500">${it.id.toUpperCase()}</span></div><h3 class="ctit">${esc(it.title)}</h3><div class="cst">${esc(it.storeTitle)}</div><div class="sflag">${pk}${df}<span>${esc(it.stockNote)}</span></div><div class="cnote">${esc(it.notes)}</div><div class="pblk"><div><div class="pmain">${fmt(c.line)}${c.estLine>c.line+.5?`<span class="pest">${fmt(c.estLine)}</span>`:''}</div><div class="punit">${c.qty>1?`${fmt(c.unit)} × ${c.qty}`:'Unit price'}${S.priceMode==='live'?` · Plan ${fmt(c.plannerLine)}`:''}</div></div><button class="bsm" onclick="openM('${it.id}')">Details</button></div></div><div class="cfoot"><div class="qstep"><button onclick="chQ('${it.id}',-1)">−</button><span>${c.qty}</span><button onclick="chQ('${it.id}',1)">+</button></div><div class="brow"><button class="bsm ${c.inBag?'in':''}" onclick="togB('${it.id}')">${c.inBag?'In Bag':'Excluded'}</button><a class="bshop" href="${esc(c.url)}" target="_blank" rel="noopener noreferrer">Shop →</a></div></div></article>`;
}
function rTile(it){const c=calc(it);return `<div class="mbt ${c.inBag?'':'ex'}" onclick="openM('${it.id}')">${imgTag(it)}<span class="btl" style="font-size:9.5px;padding:3px 6px">${esc(it.retailer)}</span><div class="mbov"><div class="mbn">${esc(it.title)}</div><div class="mbp">${fmt(c.line)}</div></div></div>`}
function rLed(list){
  let sl=0,sp=0;
  const rows=list.map(it=>{const c=calc(it);if(c.inBag){sl+=c.line;sp+=c.plannerLine}return `<tr style="${c.inBag?'':'opacity:.45'}"><td>${imgTag(it,'thm')}</td><td><div style="font-weight:700;cursor:pointer" onclick="openM('${it.id}')">${esc(it.title)}</div><div style="font-size:11px;color:var(--mut)">${esc(it.retailer)} · ${esc(catS(it.categoryId))} · ${esc(it.stockNote)}</div></td><td class="num">${c.qty}${it.packSize>1&&S.priceMode==='live'?`<div style="font-size:10px;color:var(--amb)">${c.packs}×${it.packSize}pk</div>`:''}</td><td class="num">${fmt(c.unit)}</td><td class="num" style="color:var(--mut)">${fmt(c.plannerLine)}</td><td class="num" style="font-weight:800;color:var(--amb)">${fmt(c.line)}</td><td><a class="bsm" href="${esc(c.url)}" target="_blank" rel="noopener noreferrer">Open →</a></td></tr>`}).join("");
  return `<div class="lwrap"><table class="led"><thead><tr><th>Photo</th><th>Item & Store</th><th class="num">Qty</th><th class="num">Unit</th><th class="num">Plan</th><th class="num">Total</th><th>Link</th></tr></thead><tbody>${rows}</tbody><tfoot><tr style="background:var(--bg2);font-weight:800"><td colspan="4" style="padding:11px 12px">Filtered In-Bag Total (${list.filter(i=>calc(i).inBag).length} items)</td><td class="num" style="padding:11px 12px;color:var(--mut)">${fmt(sp)}</td><td class="num" style="padding:11px 12px;color:var(--amb);font-size:15px">${fmt(sl)}</td><td></td></tr></tfoot></table></div>`;
}
function rBag(sub,pln){
  const g={};CAT.items.forEach(it=>{const c=calc(it);if(!c.inBag)return;if(!g[it.retailer])g[it.retailer]={items:[],tot:0};g[it.retailer].items.push({it,c});g[it.retailer].tot+=c.line});
  document.getElementById("bagBd").innerHTML=Object.entries(g).sort((a,b)=>b[1].tot-a[1].tot).map(([r,x])=>`<div class="bg"><div class="bgh"><span>${esc(r)} (${x.items.length})</span><span style="color:var(--amb)">${fmt(x.tot)}</span></div>${x.items.map(({it,c})=>`<div class="bi">${imgTag(it)}<div class="bii"><div class="bit">${esc(it.title)}</div><div class="bis">Qty ${c.qty}${it.packSize>1&&S.priceMode==='live'?` (${c.packs}×${it.packSize}-pk)`:''} · ${c.purchased?'Purchased ✓':'To Buy'}</div></div><div style="text-align:right"><div style="font-weight:700">${fmt(c.line)}</div><a href="${esc(c.url)}" target="_blank" rel="noopener noreferrer" style="font-size:10.5px;color:var(--amb)">Buy →</a></div></div>`).join("")}</div>`).join("");
  document.getElementById("dSub").textContent=fmt(sub);document.getElementById("dPln").textContent=fmt(pln);document.getElementById("dGrd").textContent=fmt(sub);
}
function openM(id){
  const it=CAT.items.find(x=>x.id===id);if(!it)return;const o=S.overrides[id],c=calc(it);
  document.getElementById("mCnt").innerHTML=`<div class="mmed">${imgTag(it)}</div><div class="minf"><div style="display:flex;justify-content:space-between;align-items:center"><span style="font-size:11px;font-weight:700;color:var(--amb);text-transform:uppercase">${esc(it.retailer)} · ${esc(catN(it.categoryId))}</span><button class="ibtn" onclick="clsM()">✕</button></div><h2 style="margin:0;font-size:18px;line-height:1.25">${esc(it.title)}</h2><div style="font-size:12.5px;color:var(--mut)">${esc(it.storeTitle)}</div><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:7px"><div class="kpi" style="padding:9px"><div class="klbl">Live</div><div style="font-size:16px;font-weight:800;color:var(--amb)">${fmt(Math.ceil(c.qty/(it.packSize||1))*it.livePackPrice)}</div></div><div class="kpi" style="padding:9px"><div class="klbl">Plan</div><div style="font-size:16px;font-weight:800">${fmt(c.plannerLine)}</div></div><div class="kpi" style="padding:9px"><div class="klbl">Est.</div><div style="font-size:16px;font-weight:800;color:var(--mut)">${fmt(c.estLine)}</div></div></div><div class="cnote" style="font-size:12px"><strong>Placement & Specs:</strong> ${esc(it.notes)}</div><div style="font-size:12px;color:var(--mut)"><strong>Store Check:</strong> ${esc(it.stockNote)}</div><div style="display:flex;flex-direction:column;gap:6px;padding-top:8px;border-top:1px solid var(--bdr)"><label style="font-size:11.5px;color:var(--mut)">Override Unit Price (£)</label><div class="frow"><input id="mpI" type="number" step="0.01" placeholder="${c.unit.toFixed(2)}" value="${o.customPrice!==null?o.customPrice:''}"/><button class="bsm" onclick="svM('${id}')">Save</button></div><label style="font-size:11.5px;color:var(--mut)">Product URL</label><div class="frow"><input id="muI" type="url" value="${esc(o.customUrl||'')}"/><button class="bsm" onclick="svM('${id}')">Update</button></div></div><div style="display:flex;gap:8px;margin-top:auto;padding-top:8px;flex-wrap:wrap"><a class="bshop" style="flex:1;justify-content:center;padding:10px" href="${esc(c.url)}" target="_blank" rel="noopener noreferrer">Open on ${esc(it.retailer)} →</a><button class="bsm" onclick="togPur('${id}');openM('${id}')">${c.purchased?'✓ Purchased':'Mark Purchased'}</button></div></div>`;
  document.getElementById("mbk").classList.add("open");
}
const clsM=()=>document.getElementById("mbk").classList.remove("open");
function svM(id){const p=document.getElementById("mpI").value.trim(),u=document.getElementById("muI").value.trim();S.overrides[id].customPrice=p===""?null:Number(p);S.overrides[id].customUrl=u;sv();render();openM(id)}
function setCat(c){S.category=c;sv();render()}
function togRet(r){S.retailer=S.retailer===r?"all":r;sv();render()}
function clrF(){S.category="all";S.retailer="all";S.status="all";S.search="";document.getElementById("qIn").value="";document.getElementById("stSel").value="all";render()}
function chQ(id,d){S.overrides[id].qty=Math.max(1,S.overrides[id].qty+d);sv();render()}
function togB(id){S.overrides[id].inBag=!S.overrides[id].inBag;sv();render()}
function togPur(id){S.overrides[id].purchased=!S.overrides[id].purchased;sv();render()}
function togP(id){S.prepDone[id]=!S.prepDone[id];sv();render()}
document.getElementById("pmSw").addEventListener("click",e=>{if(e.target.dataset.mode){S.priceMode=e.target.dataset.mode;sv();render()}});
document.getElementById("vwSw").addEventListener("click",e=>{if(e.target.dataset.view){S.view=e.target.dataset.view;sv();render()}});
document.getElementById("thBtn").addEventListener("click",()=>{S.theme=S.theme==="dark"?"light":"dark";sv();render()});
document.getElementById("rsBtn").addEventListener("click",()=>{S=defS();sv();document.getElementById("qIn").value="";document.getElementById("stSel").value="all";document.getElementById("soSel").value="default";render()});
document.getElementById("qIn").addEventListener("input",e=>{S.search=e.target.value;render()});
document.getElementById("stSel").addEventListener("change",e=>{S.status=e.target.value;render()});
document.getElementById("soSel").addEventListener("change",e=>{S.sort=e.target.value;render()});
const setD=o=>{document.getElementById("drw").classList.toggle("open",o);document.getElementById("dbk").classList.toggle("open",o)};
document.getElementById("bagBtn").addEventListener("click",()=>setD(true));
document.getElementById("clsBag").addEventListener("click",()=>setD(false));
document.getElementById("dbk").addEventListener("click",()=>setD(false));
document.getElementById("mbk").addEventListener("click",e=>{if(e.target.id==="mbk")clsM()});
document.addEventListener("keydown",e=>{if(e.key==="Escape"){clsM();setD(false)}});
document.getElementById("expBtn").addEventListener("click",()=>{
  const out={theme:S.theme,targetBudget:CAT.targetBudget,deliveryExtra:0,prepTasks:CAT.prepTasks.map(t=>({...t,done:!!S.prepDone[t.id]})),items:CAT.items.map(it=>{const o=S.overrides[it.id];return{id:it.id,categoryId:it.categoryId,title:it.title,qty:o.qty,estUnit:it.estUnit,actualPrice:o.customPrice!==null?o.customPrice:(S.priceMode==="live"?it.liveUnitPrice:it.plannerUnit),notes:it.notes,url:o.customUrl||it.url,searchQuery:it.searchQuery,purchased:o.purchased}})};
  const a=document.createElement("a");a.href=URL.createObjectURL(new Blob([JSON.stringify(out,null,2)],{type:"application/json"}));a.download="bedroom-redesign-2700k-updated.json";a.click();
});
render();
</script>
</body>
</html>"""


def clean_url(u: str) -> str:
    m = re.search(r"(https://www\.amazon\.co\.uk)/.*?/dp/([A-Z0-9]{10})", u)
    if m:
        return f"{m.group(1)}/dp/{m.group(2)}"
    return u


def main():
    raw = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    slim_items = []
    for it in raw["items"]:
        slim_items.append({
            "id": it["id"],
            "categoryId": it["categoryId"],
            "title": it["title"],
            "storeTitle": it["storeTitle"],
            "retailer": it["retailer"],
            "qty": it["qty"],
            "estUnit": it["estUnit"],
            "plannerUnit": it["plannerUnit"],
            "liveUnitPrice": it["liveUnitPrice"],
            "livePackPrice": it["livePackPrice"],
            "packSize": it["packSize"],
            "stockNote": it["stockNote"],
            "notes": it["notes"],
            "url": clean_url(it["url"]),
            "purchased": it["purchased"],
            "imageUrl": it["imageUrl"],
        })
    slim = {
        "targetBudget": raw["targetBudget"],
        "prepTasks": raw["prepTasks"],
        "categories": raw["categories"],
        "items": slim_items,
    }
    html = TEMPLATE.replace("__CATALOG_JSON__", json.dumps(slim, ensure_ascii=False, separators=(",", ":")))
    # Remove blank lines and leading indentation in HTML/JS for compact embed
    html = "\n".join(line.strip() for line in html.splitlines() if line.strip())
    OUT_EMBED.write_text(html, encoding="utf-8")
    print(f"Wrote {OUT_EMBED}")
    print(f"Size: {len(html):,} chars ({len(html.encode('utf-8')):,} bytes)")


if __name__ == "__main__":
    main()
