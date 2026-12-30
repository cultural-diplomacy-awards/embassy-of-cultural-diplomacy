/* Литі золоті назви на першому екрані (як «Велич Жінки України»). Один файл на всі сайти.
   <h1 data-lyti=".ln"> — селектор рядків усередині h1; без значення — увесь h1 одним рядком. Перший рядок дрібніший, якщо їх кілька (data-lyti-even — однакові).
   data-lyti-lead — навпаки: перший рядок великий, решта дрібніша (min/max — data-lyti-max, data-lyti-mob). window.lyti() — підхопити назви, додані скриптом.
   data-lyti-max="92" — найбільший кегль. Текст бере з h1 кожною мовою; сам h1 лишається для читачів і пошуку. Немає літери — видно звичайний h1.
   Малюнки літер робить tools/lyti_litery.py. Слова завжди цілі: рядок ділиться лише між словами.
   data-auto на тегу script — усі h1–h3 сторінки стають литими самі (h2 великі, h3 менші), а текст абзаців трохи більшає. Не чіпати: data-nolyti на заголовку або на блоці. */
(function(){
"use strict";
var AUTO=document.currentScript.hasAttribute("data-auto");
var K=window.LYTI;if(!K)return;
var dir=document.currentScript.src.replace(/[^\/]*$/,""),V="?"+(document.currentScript.src.split("?")[1]||""),pics={},N=/[ЇЙЁҐÀÂÄÉÈÊËÎÏÔÖÙÛÜ()ĆŃÓŚŹŻČĎĚŇŘŠŤŮŽÁÍÚÝĹŔŐŰĂÃÕÅÑÌÒĢĀĒĪŪĖĞİĊĠĬŎŬ]/,LOW=/[ДЦЩ„()ÇĄĘȘȚŞŢĶĻŅĮŲ,;]/;
var st=document.createElement("style");
st.textContent=".lyt{display:block;width:100%;line-height:0;margin:0;pointer-events:none}.lyt canvas{display:inline-block;max-width:none;vertical-align:top}.lyt-src{position:absolute!important;width:1px!important;height:1px!important;margin:0!important;padding:0!important;overflow:hidden!important;clip-path:inset(50%);white-space:nowrap}.lyz{background:linear-gradient(178deg,#fff2bd 8%,#f0bd52 42%,#c98420 60%,#f3cf78 88%) 0 0/100% 1lh!important;-webkit-background-clip:text!important;background-clip:text!important;color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important;filter:drop-shadow(0 .5px 0 #7a430a) drop-shadow(0 1.5px 0 #5c2f06) drop-shadow(0 3px 3px rgba(20,6,0,.45));animation:none!important}";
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
 var box=document.createElement("div"),last="",job=0,sel=h.getAttribute("data-lyti");box.className="lyt";var A=h.__auto;
 if(A){var hs=getComputedStyle(h),ps=getComputedStyle(h.parentNode);box.style.marginTop=hs.marginTop;box.style.marginBottom=hs.marginBottom;box.style.order=hs.order;box.style.gridArea=hs.gridArea;box.style.textAlign=hs.textAlign;if(A.dk)box.style.filter="brightness(.84) saturate(1.2) contrast(1.12)";
  if(/flex/.test(ps.display)&&!/column/.test(ps.flexDirection)){box.style.flex="1 1 0";box.style.minWidth="0"}}
 box.setAttribute("aria-hidden","true");h.parentNode.insertBefore(box,h.nextSibling);
 function plain(){box.innerHTML="";last="";h.classList.remove("lyt-src")}
 function build(){
  var L=(A?[{textContent:(h.innerText||h.textContent).replace(/\p{Extended_Pictographic}|\ufe0f|\u200d/gu,"").replace(/[\u2010\u2011]/g,"-").replace(/\u00ad/g,"")}]:sel?[].filter.call(h.querySelectorAll(sel),function(e){return e.getClientRects().length}):[h]).map(function(e){return e.textContent.replace(/([«„“])[\s\u00a0\u202f]+/g,"$1").replace(/[\s\u00a0\u202f]+([»”])/g,"$1").replace(/'/g,"’").toUpperCase().replace(/[ΆΈΉΊΌΎΏ]/g,function(c){return"ΑΕΗΙΟΥΩ"["ΆΈΉΊΌΎΏ".indexOf(c)]}).trim().split(/[\s\u00a0]+/).filter(Boolean)}).filter(function(w){return w.length});
  if(h.hasAttribute("data-lyti-tail")&&L.length===1&&L[0].length>1)L=[L[0].slice(0,-1),L[0].slice(-1)];
  var id=++job,all=[].concat.apply([],L).join("");if(!all)return;
  if(![].every.call(all,function(c){return K.g[c]})||(A&&all.length>(A.k==="H3"?80:110)))return plain();
  var cs=getComputedStyle(box),room=Math.floor(box.clientWidth);if(room<(A?70:120))return;
  var mob=room<560,MX=mob?+(h.getAttribute("data-lyti-mob")||62):Math.min(+(h.getAttribute("data-lyti-max")||84),room/6),inn=room-4,mn=0,rows=[],lead=L.length>1&&h.hasAttribute("data-lyti-lead"),small=!lead&&L.length>1&&!h.hasAttribute("data-lyti-even");
  if(A){MX=mob?A.mob:Math.min(A.max,room/(A.k==="H3"?5:7));MX=Math.max(MX,16);mn=Math.min(MX,mob?A.min:A.min*1.25)}
  var big=(lead?L.slice(0,1):L.slice(small?1:0)).map(function(w){return fit(w,inn,mn||(mob?33:Math.min(54,MX)),MX)}),B=Math.min.apply(0,big.map(function(b){return b.em}));
  if(small){var f=fit(L[0],inn,Math.min(mob?19:26,B*.6),B*.7);f.r.forEach(function(r){rows.push([r,f.em])})}
  big.forEach(function(b){b.r.forEach(function(r){rows.push([r,B])})});
  if(lead)L.slice(1).forEach(function(w){var f=fit(w,inn,mob?17:24,B*.5);if(f.r.length>3){var s3=split(w,3);f={r:s3.r,em:Math.min(B*.5,inn/s3.m)}}f.r.forEach(function(r){rows.push([r,f.em])})});
  var key=JSON.stringify(rows)+devicePixelRatio+cs.textAlign;if(key===last)return;
  var set={};[].forEach.call(all,function(c){set[K.g[c][0]]=1});
  Promise.all(Object.keys(set).map(function(n){return pic(n).then(function(i){set[n]=i})})).then(function(){
   if(id!==job)return;last=key;
   var y=0,W=0,P=rows.map(function(q,i){var t=q[0].join(""),e=q[1];y+=i?e*.9+rows[i-1][1]*.2+(N.test(t)?e*.1:0)+(LOW.test(rows[i-1][0].join(""))?e*.05:0):e*(N.test(t)?1:.8);W=Math.max(W,len(q[0])*e);return y});
   var l=rows[rows.length-1],Hh=Math.ceil(y+l[1]*(LOW.test(l[0].join(""))?.34:.24)),d=Math.min(A?2:3,window.devicePixelRatio||1),left=/^(start|left|-webkit-auto)$/.test(cs.textAlign)&&(A||innerWidth>860);
   W=left||A?Math.min(room,Math.ceil(W+8)):room;var c=document.createElement("canvas"),x=c.getContext("2d");c.width=W*d;c.height=Hh*d;c.style.width=W+"px";c.style.height=Hh+"px";x.scale(d,d);x.imageSmoothingQuality="high";
   rows.forEach(function(q,i){var e=q[1],k=e/K.em,X=left?2:(W-len(q[0])*e)/2+.027*e;q[0].forEach(function(w){[].forEach.call(w,function(ch){var g=K.g[ch];x.drawImage(set[g[0]],g[1],g[2],g[3],K.h,X-g[4]*k,P[i]-K.top*e,g[3]*k,K.h*k);X+=g[5]*e});X+=SP*e})});
   box.innerHTML="";if(!A)box.style.textAlign=left?"left":"center";box.appendChild(c);h.classList.add("lyt-src");
  },plain)}
 build();new MutationObserver(build).observe(h,{childList:true,subtree:true,characterData:true});
 new MutationObserver(function(){setTimeout(build,0)}).observe(document.documentElement,{attributes:true,attributeFilter:["lang","data-lang","class"]});
 if(document.body!==h.parentNode)new MutationObserver(function(){setTimeout(build,0)}).observe(document.body,{attributes:true,attributeFilter:["lang","data-lang","class"]});
 var t;addEventListener("resize",function(){clearTimeout(t);t=setTimeout(build,120)});
 if(window.ResizeObserver)new ResizeObserver(function(){clearTimeout(t);t=setTimeout(build,60)}).observe(box);
}
window.lyti=function(){[].forEach.call(document.querySelectorAll("[data-lyti]"),one)};window.lyti();
if(AUTO){
 var NO="nav,dialog,[data-nolyti],[class*=snv],[role=dialog],.lb,.modal,.lyt,button,label,summary,select",BAD="a,button,img,svg,input,canvas,video,picture,select,[data-lyti]";
 var scan=function(){
  [].forEach.call(document.querySelectorAll("h1,h2,h3"),function(h){
   if(h.__auto||h.__skip||h.hasAttribute("data-lyti")||h.classList.contains("lyt-src"))return;
   if(h.closest(NO)){h.__skip=1;return}
   if(!h.textContent.trim())return;
   var s=getComputedStyle(h);if(/absolute|fixed/.test(s.position)||s.writingMode!=="horizontal-tb"||h.querySelector("img,picture,canvas,svg,video")){h.__skip=1;return}
   var fs=parseFloat(s.fontSize),k=h.tagName;var q=(s.color.match(/[\d.]+/g)||[]).map(Number),dk=q.length>2&&q[0]*.3+q[1]*.59+q[2]*.11<115&&!(q[3]===0);h.classList.add("lyz");
   if(h.querySelector(BAD)){h.__skip=1;h.style.fontSize=(fs*1.15).toFixed(1)+"px";return}
   h.__auto=k==="H1"?{k:k,max:84,mob:52,min:28}:k==="H2"?{k:k,max:Math.max(44,Math.min(74,fs*1.5)),mob:Math.max(34,Math.min(46,fs*1.35)),min:25}:{k:k,max:Math.max(24,Math.min(44,fs*1.3)),mob:Math.max(21,Math.min(30,fs*1.25)),min:16.5};
   h.__auto.dk=dk;one(h)});
  [].forEach.call(document.querySelectorAll("p,main li,section li,dd"),function(p){
   if(p.__big||p.closest(NO)||p.closest("footer,header"))return;var t=p.textContent.length;if(t<30)return;p.__big=1;if(p.tagName!=="P"&&p.querySelector("p,ul,a,button,img"))return;
   var fs=parseFloat(getComputedStyle(p).fontSize);if(fs>=12&&fs<20)p.style.fontSize=Math.min(20.5,fs*1.12).toFixed(1)+"px"});
 },sj;
 scan();new MutationObserver(function(){clearTimeout(sj);sj=setTimeout(scan,80)}).observe(document.body,{childList:true,subtree:true});addEventListener("load",scan);
}
})();
