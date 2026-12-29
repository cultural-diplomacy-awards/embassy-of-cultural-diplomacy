/* Литі золоті назви на першому екрані (як «Велич Жінки України»). Один файл на всі сайти.
   <h1 data-lyti=".ln"> — селектор рядків усередині h1; без значення — увесь h1 одним рядком. Перший рядок дрібніший, якщо їх кілька (data-lyti-even — однакові).
   data-lyti-lead — навпаки: перший рядок великий, решта дрібніша (min/max — data-lyti-max, data-lyti-mob). window.lyti() — підхопити назви, додані скриптом.
   data-lyti-max="92" — найбільший кегль. Текст бере з h1 кожною мовою; сам h1 лишається для читачів і пошуку. Немає літери — видно звичайний h1.
   Малюнки літер робить tools/lyti_litery.py. Слова завжди цілі: рядок ділиться лише між словами. */
(function(){
"use strict";
var K=window.LYTI;if(!K)return;
var dir=document.currentScript.src.replace(/[^\/]*$/,""),V="?"+(document.currentScript.src.split("?")[1]||""),pics={},N=/[ЇЙЁҐÀÂÄÉÈÊËÎÏÔÖÙÛÜ()]/,LOW=/[ДЦЩ„()Ç]/;
var st=document.createElement("style");
st.textContent=".lyt{display:block;width:100%;line-height:0;margin:0;pointer-events:none}.lyt canvas{display:inline-block;max-width:none;vertical-align:top}.lyt-src{position:absolute!important;width:1px!important;height:1px!important;margin:0!important;padding:0!important;overflow:hidden!important;clip-path:inset(50%);white-space:nowrap}";
document.head.appendChild(st);
function pic(n){return pics[n]||(pics[n]=new Promise(function(ok,no){var i=new Image();i.onload=function(){ok(i)};i.onerror=no;i.src=dir+n+".webp"+V}))}
function wl(w){var s=0;for(var i=0;i<w.length;i++)s+=K.g[w[i]][5];return s}
var SP=.3;
function len(r){return r.reduce(function(a,w){return a+wl(w)+SP},-SP)}
/* найрівніший поділ слів на n рядків */
function split(ws,n){var best=null;(function go(i,left,acc,mx){if(best&&mx>=best.m)return;if(left===1){var r=ws.slice(i),m=Math.max(mx,len(r));if(!best||m<best.m)best={m:m,r:acc.concat([r])};return}
 for(var j=i+1;j<=ws.length-left+1;j++){var q=ws.slice(i,j);go(j,left-1,acc.concat([q]),Math.max(mx,len(q)))}})(0,n,[],0);return best}
function fit(ws,room,min,max){for(var n=1;;n++){var b=split(ws,n),em=Math.min(max,room/b.m);if(em>=min||n>=ws.length)return{r:b.r,m:b.m,em:em}}}
function one(h){
 if(h.__lyt)return;h.__lyt=1;
 var box=document.createElement("div"),last="",job=0,sel=h.getAttribute("data-lyti");box.className="lyt";box.setAttribute("aria-hidden","true");h.parentNode.insertBefore(box,h.nextSibling);
 function plain(){box.innerHTML="";last="";h.classList.remove("lyt-src")}
 function build(){
  var L=(sel?[].filter.call(h.querySelectorAll(sel),function(e){return e.getClientRects().length}):[h]).map(function(e){return e.textContent.replace(/([«„“])[\s\u00a0\u202f]+/g,"$1").replace(/[\s\u00a0\u202f]+([»”])/g,"$1").replace(/'/g,"’").toUpperCase().replace(/[ΆΈΉΊΌΎΏ]/g,function(c){return"ΑΕΗΙΟΥΩ"["ΆΈΉΊΌΎΏ".indexOf(c)]}).trim().split(/[\s\u00a0]+/).filter(Boolean)}).filter(function(w){return w.length});
  if(h.hasAttribute("data-lyti-tail")&&L.length===1&&L[0].length>1)L=[L[0].slice(0,-1),L[0].slice(-1)];
  var id=++job,all=[].concat.apply([],L).join("");if(!all)return;
  if(![].every.call(all,function(c){return K.g[c]}))return plain();
  var cs=getComputedStyle(box),room=Math.floor(box.clientWidth);if(room<120)return;
  var mob=room<560,MX=mob?+(h.getAttribute("data-lyti-mob")||62):Math.min(+(h.getAttribute("data-lyti-max")||84),room/6),inn=room-4,rows=[],lead=L.length>1&&h.hasAttribute("data-lyti-lead"),small=!lead&&L.length>1&&!h.hasAttribute("data-lyti-even");
  var big=(lead?L.slice(0,1):L.slice(small?1:0)).map(function(w){return fit(w,inn,mob?33:Math.min(54,MX),MX)}),B=Math.min.apply(0,big.map(function(b){return b.em}));
  if(small){var f=fit(L[0],inn,Math.min(mob?19:26,B*.6),B*.7);f.r.forEach(function(r){rows.push([r,f.em])})}
  big.forEach(function(b){b.r.forEach(function(r){rows.push([r,B])})});
  if(lead)L.slice(1).forEach(function(w){var f=fit(w,inn,mob?17:24,B*.5);if(f.r.length>3){var s3=split(w,3);f={r:s3.r,em:Math.min(B*.5,inn/s3.m)}}f.r.forEach(function(r){rows.push([r,f.em])})});
  var key=JSON.stringify(rows)+devicePixelRatio+cs.textAlign;if(key===last)return;
  var set={};[].forEach.call(all,function(c){set[K.g[c][0]]=1});
  Promise.all(Object.keys(set).map(function(n){return pic(n).then(function(i){set[n]=i})})).then(function(){
   if(id!==job)return;last=key;
   var y=0,W=0,P=rows.map(function(q,i){var t=q[0].join(""),e=q[1];y+=i?e*.9+rows[i-1][1]*.2+(N.test(t)?e*.1:0)+(LOW.test(rows[i-1][0].join(""))?e*.05:0):e*(N.test(t)?1:.8);W=Math.max(W,len(q[0])*e);return y});
   var l=rows[rows.length-1],Hh=Math.ceil(y+l[1]*(LOW.test(l[0].join(""))?.34:.24)),d=Math.min(3,window.devicePixelRatio||1),left=/^(start|left|-webkit-auto)$/.test(cs.textAlign)&&innerWidth>860;
   W=left?Math.ceil(W+4):room;var c=document.createElement("canvas"),x=c.getContext("2d");c.width=W*d;c.height=Hh*d;c.style.width=W+"px";c.style.height=Hh+"px";x.scale(d,d);x.imageSmoothingQuality="high";
   rows.forEach(function(q,i){var e=q[1],k=e/K.em,X=left?2:(W-len(q[0])*e)/2+.027*e;q[0].forEach(function(w){[].forEach.call(w,function(ch){var g=K.g[ch];x.drawImage(set[g[0]],g[1],g[2],g[3],K.h,X-g[4]*k,P[i]-K.top*e,g[3]*k,K.h*k);X+=g[5]*e});X+=SP*e})});
   box.innerHTML="";box.style.textAlign=left?"left":"center";box.appendChild(c);h.classList.add("lyt-src");
  },plain)}
 build();new MutationObserver(build).observe(h,{childList:true,subtree:true,characterData:true});
 new MutationObserver(function(){setTimeout(build,0)}).observe(document.documentElement,{attributes:true,attributeFilter:["lang","data-lang","class"]});
 if(document.body!==h.parentNode)new MutationObserver(function(){setTimeout(build,0)}).observe(document.body,{attributes:true,attributeFilter:["lang","data-lang","class"]});
 var t;addEventListener("resize",function(){clearTimeout(t);t=setTimeout(build,120)});
 if(window.ResizeObserver)new ResizeObserver(function(){clearTimeout(t);t=setTimeout(build,60)}).observe(box);
}
window.lyti=function(){[].forEach.call(document.querySelectorAll("[data-lyti]"),one)};window.lyti();
})();
