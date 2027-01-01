/* «АКАДЕМІЯ АРКАДІЯ» — механіка журналу (та сама, що в «РИТМУ» й «ГІППОКРАТІ»). Тексти лежать у content.js. */
"use strict";{
const $=s=>document.querySelector(s),P=PAGES,M=P.length,root=document.documentElement,book=$("#book"),stage=$("#stage");
let L=0,single=true,pw=0,ph=0,cur=0,busy=false,drag=null,pd=null,queue=0,hinted=false;   // cur — номер сторінки (на розвороті — правої; M — задня обкладинка)
const LG=["uk","en"],LI=l=>LG.indexOf(l);try{L=Math.max(0,LI(localStorage.getItem("arkadiia-zh-lang")))}catch(e){}{const q=/[?&]lang=(uk|en)/.exec(location.search);if(q)L=LI(q[1])}
const t=a=>a?(a[L]||a[1]).replace(/\|/g," ").replace(/ (?=[:;?!»])/g,"\u00a0").replace(/« /g,"«\u00a0").replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/[\p{L}\d]+(?:-[\p{L}]+)+/gu,m=>`<span class="nw">${m}</span>`):"";
/* рядки за змістом: «|» у тексті */
const tl=a=>a&&a[L].includes("|")?a[L].split("|").map(x=>`<span class="ln">${t([x,x])}</span>`).join(" "):t(a);
const mast=()=>`<img class="mast" src="img/lytyi-${LG[L]}.webp" alt="${L?"ACADEMY ARCADIA":"АКАДЕМІЯ АРКАДІЯ"}" draggable="false">`;
const secName=p=>p.sec?t(RUBRICS[p.sec]):t(p.name),tag=p=>secName(p)?`<span class="tag">${secName(p)}</span>`:"";
const fo=(i,on)=>`<div class="fo${on?" on":""}"><span>${L?"ACADEMY ARCADIA":"АКАДЕМІЯ АРКАДІЯ"}</span><span>${i+1}</span></div>`,im=(p)=>p.video?`<video class="im live${p.up?" up":""}" src="img/${p.video}" poster="img/${p.img}" muted loop playsinline disablepictureinpicture preload="auto" style="object-position:${p.pos||"50% 50%"};${p.up?`top:-${p.up}%`:""}"></video>`:`<img class="im" src="img/${p.img}" alt="" draggable="false" style="object-position:${p.pos||"50% 50%"}">`;
/* мерехтіння золота й каменів: [x, y, розмір] у частках картинки */
const spk=(w,h,a,c="",fit="xMidYMid slice")=>`<svg class="spk ${c}" viewBox="0 0 ${w} ${h}" preserveAspectRatio="${fit}" aria-hidden="true">${a.map(([x,y,k])=>`<g transform="translate(${x*w} ${y*h}) scale(${k})"><path d="M0-1Q.015-.045 .035-.035Q.045-.015 .8 0Q.045.015 .035.035Q.015.045 0 1Q-.015.045-.035.035Q-.045.015-.8 0Q-.045-.015-.035-.035Q-.015-.045 0-1ZM.13 0A.13.13 0 1 0-.13 0A.13.13 0 1 0 .13 0Z"/></g>`).join("")}</svg>`;
const rays=`<svg class="rays" viewBox="-100 -100 200 200" aria-hidden="true">${Array.from({length:48},(_,i)=>`<path transform="rotate(${i*7.5})" opacity="${i%2?.35:.8}" d="M0 -${i%2?80:98}L${i%2?.9:1.7} 0H-${i%2?.9:1.7}Z"/>`).join("")}</svg>`;
const ram=`<div class="ram" aria-hidden="true"><b class="t"></b><b class="b"></b><b class="l"></b><b class="r"></b><i></i><i></i><i></i><i></i></div>`;
const V={
cover:p=>["cv",`<video class="wo live" src="img/${p.video}" poster="img/${p.img}" autoplay muted loop playsinline disablepictureinpicture preload="auto" aria-label="${["Платон на сходах мармурового храму Академії","Plato on the steps of the marble temple of the Academy"][L]}"></video><div class="sh"></div>${spk(100,100,[[.12,.05,7],[.5,.03,8],[.88,.05,7],[.5,.375,7]],"sp1","none")}${mast()}<p class="mot">${t(p.motto)}</p><div class="cap bottom"><div class="iss">${p.themes.map(x=>`<span>${t(x)}</span>`).join("<i></i>")}</div><h1>${tl(p.main)}</h1><p class="sub">${t(p.sub)}</p><div class="ft"><div class="num">${t(p.issue)}</div><div class="flip"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg><span>${["Гортайте сторінки","Swipe the pages"][L]}</span></div></div></div>${ram}<div class="gl"></div>`],
one:(p,i)=>["tx on1 "+p.tone+" k-"+p.kind,`<div class="ph"><figure style="--ar:${p.ar}"><img src="${p.img}" alt="${t(p.h)}" draggable="false"></figure></div><div class="aws">${p.aw.map(a=>`<span>${t(a)}</span>`).join("")}</div><h2>${t(p.h)}</h2><p class="ct">${t(p.c)}</p><div class="bd"><div>${p.p.map(x=>`<p>${t(x)}</p>`).join("")}</div><div class="pull">${t(p.pull)}</div><div><a class="lk" draggable="false" href="../../${p.link}?lang=${L?"en":"uk"}">${["Сторінка лауреата","The laureate’s page"][L]}</a></div></div>`+fo(i)],
laur:(p,i)=>["la",`<img class="im" src="img/promeni.jpg" alt="" draggable="false"><figure><img src="img/${p.img}" alt="${t(p.h)}" draggable="false"></figure><div class="cap bottom dark">${tag(p)}<h2>${tl(p.h)}</h2><p class="ld">${tl(p.lead)}</p></div>`+fo(i,1)],
art:(p,i)=>["",im(p)+`<div class="gl"></div><div class="cap ${p.at}${p.dark?" dark":""}">${p.quote?`<p class="q">${tl(p.quote)}</p>${p.by?`<p class="by">${t(p.by)}</p>`:""}`:`${tag(p)}<h2>${tl(p.h)}</h2><p class="ld">${tl(p.lead)}</p>`}</div>`+fo(i,p.dark)],
/* живий тривимірний Орден: спільний рушій assets/jewel3d.js, p.d3 — тека з картами; без WebGL лишається світлина */
order:(p,i)=>["st one",rays+`<div class="halo"></div><div class="o3d${p.d3.includes("zasluzhenyi")?" kol":""}" data-jewel3d="${p.d3}" data-jewel3d-touch="off" data-jewel3d-amp=".7"><img src="${p.img}" alt="${t(p.alt)}" draggable="false"></div><div class="cap bottom dark">${tag(p)}<h2>${tl(p.h)}</h2><p class="ld">${tl(p.lead)}</p></div>`+fo(i,1)],
star:(p,i)=>["st",rays+`<div class="ord"><img src="img/medal.webp" alt="${t(p.h||p.line)}" draggable="false">${spk(700,1300,[[.12,.02,60],[.88,.02,52],[.5,.38,46],[.12,.62,56],[.86,.74,60],[.4,.95,48],[.27,.56,40]],"","xMidYMid meet")}</div><div class="cap bottom dark">${tag(p)}<h2>${tl(p.h)}</h2><p class="ld">${tl(p.lead)}</p></div>`+fo(i,1)],
text:(p,i)=>["tx "+p.tone,`${tag(p)}<h2>${tl(p.h)}</h2><div class="bd"><div class="${p.drop?"drop":""}">${p.p.map(x=>`<p>${t(x)}</p>`).join("")}</div>${p.pull?`<div class="pull">${tl(p.pull)}</div>`:""}${p.note?`<div class="note">${t(p.note)}</div>`:""}${p.sign?`<div class="sign">${t(p.sign).replace(/^(.+)\n/,"<small>$1</small>")}</div>`:""}${p.link?`<div><a class="lk" draggable="false" href="../../${p.link[0]}?lang=${L?"en":"uk"}${p.link[2]||""}">${t(p.link[1])}</a></div>`:""}</div>`+fo(i)],
list:(p,i)=>["tx "+p.tone,`${tag(p)}<h2>${tl(p.h)}</h2><div class="bd"><ol>${p.items.map(q=>`<li><b>${t(q[0])}</b>${t(q[1])}</li>`).join("")}</ol>${p.note?`<div class="note">${t(p.note)}</div>`:""}${p.link?`<div><a class="lk" draggable="false" href="../../${p.link[0]}?lang=${L?"en":"uk"}${p.link[2]||""}">${t(p.link[1])}</a></div>`:""}</div>`+fo(i)],
toc:(p,i)=>["tx toc night"+(p.stars?" many":""),`<h2>${t(p.name)}</h2><div class="bd">${P.map((q,j)=>(q.type==="art"||q.type==="order"||q.toc)&&q.sec&&!q.skip?`<a href="#p${j+1}" data-go="${j}"><b>${j+1}</b><span><strong>${secName(q)}</strong>${q.type==="one"?t(TOCL):t(q.toc||q.h)}</span></a>`:"").join("")}</div>`+fo(i)],
back:p=>p.video?["bk vd",im(p)+`<div class="sh"></div>${mast()}<div class="q"><span class="ln">${t(p.line)}</span></div><div class="sm">${t(p.small).replace(/\n/g,"<br>")}</div>${ram}<div class="gl"></div>`]:["bk",rays+`${mast()}<div class="q"><span class="ln">${t(p.line)}</span></div><div class="ord"><img src="img/medal.webp" alt="${t(p.h||p.line)}" draggable="false">${spk(700,1300,[[.12,.02,60],[.88,.02,52],[.5,.38,46],[.12,.62,56],[.86,.74,60],[.4,.95,48],[.27,.56,40]],"","xMidYMid meet")}</div><div class="sm">${t(p.small).replace(/\n/g,"<br>")}</div>${ram}<div class="gl"></div>`]};
let els=[];
const meas=document.createElement("div");meas.id="meas";document.body.append(meas);
function make(){meas.innerHTML="";els=P.map((p,i)=>{const e=document.createElement("section"),[c,h]=V[p.type](p,i);e.className=`pg ${c} ${i%2?"even":"odd"}`;e.innerHTML=h.replace(/ src="(img\/(?!medal|lytyi|cover)|\.\.\/)/g,' data-s="$1');meas.append(e);return e});near(cur);fit()}
/* картинки вантажаться лише поблизу: у журналі понад сімдесят сторінок */
function near(c){for(let i=Math.max(0,c-5);i<Math.min(M,c+8);i++)els[i].querySelectorAll("[data-s]").forEach(m=>{m.src=m.dataset.s;delete m.dataset.s})}
/* текст заповнює сторінку; слова ніколи не розриваються */
const pulls=e=>{for(const h of e.querySelectorAll(".pull")){let f=parseFloat(h.style.fontSize)||1.42,n=0;while(h.scrollWidth>h.clientWidth+1&&n++<30)h.style.fontSize=(f*=.96)+"em"}};
function fit(){for(const e of els){const home=e.parentNode;if(home!==meas)meas.append(e);
 for(const h of e.querySelectorAll("h1,h2,.q,.ld")){h.style.fontSize="";let f=parseFloat(getComputedStyle(h).fontSize),n=0;while(h.scrollWidth>h.clientWidth+1&&n++<30)h.style.fontSize=(f*=.96)+"px"}
 const pb=e.querySelector(".bd");if(pb&&e.querySelector(".pull")){pb.style.setProperty("--fs",.95);e.querySelectorAll(".pull").forEach(h=>h.style.fontSize="");pulls(e)}
 const b=e.querySelector(".bd");if(b){let lo=.4,hi=e.classList.contains("toc")?1.05:1.12;const ok=f=>{b.style.setProperty("--fs",f);return b.scrollHeight<=b.clientHeight+1&&b.scrollWidth<=b.clientWidth+1};if(!ok(hi)){for(let i=0;i<8;i++){const m=(lo+hi)/2;ok(m)?lo=m:hi=m}ok(lo)}}
 pulls(e);
 if(home!==meas&&home)home.append(e)}}
/* ---- розкладка ---- */
const norm=c=>single?Math.max(0,Math.min(M-1,c)):Math.max(0,Math.min(M,c+(c%2)));
function layout(){const W=stage.clientWidth,H=stage.clientHeight,was=single;single=W<H*1.02;
 ph=H-(single?5:12);pw=Math.floor(single?Math.min(W-8,ph*.82):Math.min((W-20)/2,ph*.8));
 if(was!==single)cur=single?Math.min(M-1,cur?cur-1:0):cur;cur=norm(cur);
 document.body.classList.toggle("single",single);document.body.classList.toggle("wide",ph/pw<1.45);
 for(const[k,v]of[["--pw",pw],["--ph",ph],["--u",pw/100],["--rx",single?0:pw]])root.style.setProperty(k,v+"px");
 book.style.width=(single?pw:2*pw)+"px";book.style.height=ph+"px";book.style.marginLeft=-(single?pw/2:pw)+"px";fit();show()}
let sl,sr;
function put(s,i){if(i>=0&&i<M){if(els[i].parentNode!==s){back(s);s.append(els[i])}}else back(s)}
function back(s){while(s.firstChild)meas.append(s.firstChild)}
function show(){near(cur);if(!sl){sl=document.createElement("div");sl.className="slot l";sr=document.createElement("div");sr.className="slot r";book.append(sl,sr)}
 put(sl,single?-1:cur-1);put(sr,cur);window.jewel3d&&[sl,sr].forEach(s=>jewel3d.scan(s));cam(cur);ui();alive();for(let i=cur-3;i<cur+5;i++)els[i]&&els[i].querySelectorAll("img").forEach(m=>m.decode&&m.decode().catch(()=>{}))}
const cam=c=>book.style.transform=`translateX(${single?0:c===0?-pw/2:c>=M?pw/2:0}px)`;
/* ---- шелест: той самий, що в альманахах ---- */
let ac=null,sound=true;try{sound=localStorage.getItem("almanakh-sound")!=="off"}catch(e){}
function ctx(){if(!ac){try{ac=new(window.AudioContext||window.webkitAudioContext)()}catch(e){}}if(ac&&ac.state==="suspended")ac.resume();return ac}
function noiseBuf(a,dur,shape){const sr=a.sampleRate,n=Math.floor(sr*dur),buf=a.createBuffer(1,n,sr),d=buf.getChannelData(0);let c=0;for(let i=0;i<n;i++){c=c*.6+(Math.random()*2-1)*.4;d[i]=((Math.random()*2-1)*.55+c*.6)*shape(i/n)}return buf}
function rustle(){if(!sound)return;const a=ctx();if(!a)return;const t0=a.currentTime+.01,dur=.5+Math.random()*.18,pos=[];for(let j=0;j<7+Math.floor(Math.random()*5);j++)pos.push(Math.random()*.85);
 const src=a.createBufferSource();src.buffer=noiseBuf(a,dur,t=>{let e=t<.12?t/.12:Math.pow(1-(t-.12)/.88,1.5);e*=.5+.5*Math.sin(Math.PI*Math.min(1,t*1.1));let b=0;for(const p of pos){const q=(t-p)*55;if(q>0&&q<6)b+=Math.exp(-q)*.9}return e*(.5+b)});
 const hp=a.createBiquadFilter();hp.type="highpass";hp.frequency.value=520;const lp=a.createBiquadFilter();lp.type="lowpass";lp.Q.value=.7;lp.frequency.setValueAtTime(5600+Math.random()*1500,t0);lp.frequency.exponentialRampToValueAtTime(1800,t0+dur);
 const g=a.createGain();g.gain.value=.17;src.connect(hp);hp.connect(lp);lp.connect(g);g.connect(a.destination);src.start(t0);
 const th=a.createOscillator(),tg=a.createGain();th.type="sine";th.frequency.setValueAtTime(150,t0+dur*.8);th.frequency.exponentialRampToValueAtTime(60,t0+dur);tg.gain.setValueAtTime(0,t0);tg.gain.setValueAtTime(0,t0+dur*.8);tg.gain.linearRampToValueAtTime(.05,t0+dur*.82);tg.gain.exponentialRampToValueAtTime(.001,t0+dur+.12);th.connect(tg);tg.connect(a.destination);th.start(t0);th.stop(t0+dur+.15)}
for(const e of["pointerdown","keydown"])addEventListener(e,()=>sound&&ctx(),true);
/* ---- аркуш із трьох сегментів, що вигинається ---- */
const inc=()=>single?1:2,can=f=>f?cur+inc()<=(single?M-1:M):cur-inc()>=0;
/* жива обкладинка: грає сама; на аркуші, що гортається, стоїть її поточний кадр */
function still(a,c){const v=a.querySelector("video"),k=c.querySelector("video");if(!k)return;const st=k.style.cssText;const n=document.createElement("canvas"),W=v.videoWidth,H=v.videoHeight;if(!W||v.readyState<2){const m=new Image;m.src=v.poster;m.className=k.className;m.style.cssText=st;m.alt="";k.replaceWith(m);return}n.width=W;n.height=H;n.className=k.className;n.style.cssText=st;n.getContext("2d").drawImage(v,0,0);k.replaceWith(n)}
function alive(){for(const v of document.querySelectorAll("video.live")){v.muted=true;if(book.contains(v)&&!document.hidden){if(v.paused){const q=v.play();q&&q.catch(()=>{})}}else v.pause()}}
document.addEventListener("visibilitychange",alive);addEventListener("pointerdown",alive,true);
const clone=i=>{if(i<0||i>=M){const b=document.createElement("div");b.className="pg blank";return b}const c=els[i].cloneNode(true);still(els[i],c);c.querySelectorAll("img").forEach(m=>m.decoding="sync");const a=els[i].querySelectorAll("canvas");c.querySelectorAll("canvas").forEach((m,j)=>{try{a[j].width&&m.getContext("2d").drawImage(a[j],0,0)}catch(e){}});return c};
/* тінь від аркуша на сторінках під ним */
const shR=document.createElement("div"),shL=document.createElement("div");shR.className="under r";shL.className="under l";
function begin(f){const to=cur+(f?inc():-inc()),F=f?cur:to,B=single?-1:F+1,T=document.createElement("div");T.className="turn";
 const cuts=[0,.5,.8,1],segs=[];let par=T,pv=0;
 for(let j=0;j<3;j++){const a=cuts[j],b=cuts[j+1],w=(b-a)*pw,cw=w+(j<2?1.5:0),s=document.createElement("div");s.className="seg";s.style.cssText=`width:${w}px;left:${j?pv:0}px`;const sh=[];
  for(const[k,n,off]of[["f",F,-a*pw],["b",B,-(1-b)*pw-(cw-w)]]){const c=document.createElement("div");c.className="sf "+k;c.style.width=cw+"px";const g=clone(n);g.style.left=off+"px";const i=document.createElement("i");c.append(g,i);s.append(c);sh.push(i)}
  par.append(s);segs.push([s,sh]);par=s;pv=w}
 book.append(shL,shR,T);const d={f,to,T,segs,th:f?0:180,b:0};pose(d,d.th,0);
 if(single)put(sr,f?to:cur);else if(f)put(sr,to);else put(sl,to-1);
 cam(to);return d}
/* θ — поворот біля корінця; b — наскільки край випереджає (+) або відстає (−). Числа ті самі, що в альманасі */
function pose(d,th,b){d.th=th;d.b=b;let acc=0,x=0,z=0;const cuts=[.5,.3,.2];
 d.segs.forEach(([s,sh],j)=>{const rel=j===0?th:b*(j===1?30:26);s.style.transform=`rotateY(${-rel}deg)`;acc+=rel;
  const r0=acc*Math.PI/180;x+=cuts[j]*pw*Math.cos(r0);z+=cuts[j]*pw*Math.sin(r0);
  const ang=Math.max(0,Math.min(180,acc)),r=ang*Math.PI/180,e=j?Math.abs(b)*.18:0,flat=Math.min(1,Math.sin(th*Math.PI/180)*8);
  sh[0].style.opacity=(flat*(.08+.5*Math.sin(r)*(ang<90?1:.6)+e)).toFixed(3);sh[1].style.opacity=(flat*(.08+.5*Math.sin(r)*(ang>90?1:.6)+e)).toFixed(3);
  sh[0].style.setProperty("--g",(ang/1.8).toFixed(1)+"%");sh[1].style.setProperty("--g",(100-ang/1.8).toFixed(1)+"%")});
 const D=single?pw*4.2:pw*5.6,ox=single?pw*.3:0,px=ox+(x-ox)*D/Math.max(D*.2,D-Math.max(0,z)),sn=Math.sin(th*Math.PI/180),op=(.8*Math.min(1,sn*1.6)).toFixed(3),w=pw*(.05+.32*sn)+"px",rx=single?0:pw;
 if(px>=0){shR.style.left=rx+Math.max(0,px-pw*.012)+"px";shR.style.width=w;shR.style.opacity=op;shL.style.opacity=0}
 else{shL.style.right=(single?pw:pw)+Math.max(0,-px-pw*.012)+"px";shL.style.width=w;shL.style.opacity=single?0:op;shR.style.opacity=0}}
const lead=p=>Math.sin(Math.PI*p)*(.85-p);
/* fwd — куди рухається аркуш; b0 — вигин, з яким його відпустив палець */
const run=(d,to,ms,ez,fwd,b0)=>new Promise(r=>{const a=d.th,t0=performance.now();(function fr(n){const p=Math.max(0,Math.min(1,(n-t0)/ms)),e=ez(p),th=a+(to-a)*e,pr=fwd?th/180:1-th/180;
 pose(d,th,(b0!=null?b0*(1-e)+lead(pr)*e*.6:lead(pr))*(fwd?1:-1));p<1?requestAnimationFrame(fr):r()})(t0)});
const io=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2,out=p=>1-Math.pow(1-p,3);
function end(d,ok){if(ok)cur=d.to;show();d.T.remove();shL.remove();shR.remove();busy=false;relay&&(relay=false,layout())}
let relay=false;
async function go(f){if(busy){queue=f?1:-1;return}if(!can(f))return;busy=true;hide();rustle();const d=begin(f);await run(d,f?180:0,1000,io,f);end(d,true);if(queue){const q=queue;queue=0;go(q>0)}}
function jump(i){if(busy)return;const c=norm(i);if(c===cur)return;const f=c>cur;if(Math.abs(c-cur)>inc()){cur=c-(f?inc():-inc());show()}go(f)}
/* ---- панель ---- */
const S={on:'<svg viewBox="0 0 24 24"><path d="M11 5 6 9H3v6h3l5 4z"/><path d="M15.5 8.5a5 5 0 0 1 0 7M18.5 5.5a9 9 0 0 1 0 13"/></svg>',off:'<svg viewBox="0 0 24 24"><path d="M11 5 6 9H3v6h3l5 4z"/><path d="m16 9 6 6M22 9l-6 6"/></svg>'};
function ui(){const w=(...a)=>a[L];$("#toc").innerHTML='<svg viewBox="0 0 24 24"><path d="M4 6h16M4 12h16M4 18h11"/></svg>';$("#toc").ariaLabel=w("Зміст","Contents");$("#snd").innerHTML=sound?S.on:S.off;$("#snd").ariaLabel=sound?w("Вимкнути звук","Turn sound off"):w("Увімкнути звук","Turn sound on");
 $("#pos").textContent=!hinted?w("Гортайте сторінки","Swipe the pages"):single?`${cur+1} / ${M}`:cur===0||cur>=M?`${cur?M:1} / ${M}`:`${cur}–${cur+1} / ${M}`;$("#prev").disabled=!can(false);$("#next").disabled=!can(true);$("#prev").ariaLabel=w("Назад","Back");$("#next").ariaLabel=w("Далі","Next");
 document.querySelectorAll(".lng button").forEach(b=>b.setAttribute("aria-pressed",b.dataset.l===LG[L]));root.lang=LG[L];document.title=L?"ACADEMY ARCADIA":"АКАДЕМІЯ АРКАДІЯ";
 try{history.replaceState(null,"",cur?"#p"+(Math.min(cur,M-1)+1):location.pathname+location.search)}catch(e){}}
function hide(){if(!hinted){hinted=true;ui()}}
$("#toc").onclick=()=>jump(P.findIndex(p=>p.type==="toc"));$("#prev").onclick=()=>go(false);$("#next").onclick=()=>go(true);
$("#snd").onclick=()=>{sound=!sound;try{localStorage.setItem("almanakh-sound",sound?"on":"off")}catch(e){}rustle();ui()};
$(".lng").onclick=e=>{const b=e.target.closest("button");if(!b||busy)return;const n=LG.indexOf(b.dataset.l);if(n===L)return;L=n;try{localStorage.setItem("arkadiia-zh-lang",LG[n])}catch(e){}back(sl);back(sr);make();show()};
addEventListener("keydown",e=>{if(e.key==="ArrowRight"||e.key==="PageDown")go(true);else if(e.key==="ArrowLeft"||e.key==="PageUp")go(false);else if(e.key==="Home")jump(0);else if(e.key==="End")jump(M)});
/* ---- палець ---- */
stage.addEventListener("pointerdown",e=>{if(e.button||e.target.closest(".arr"))return;pd={x:e.clientX,y:e.clientY,id:e.pointerId,h:[[e.clientX,performance.now()]],el:e.target}});
const speed=h=>h.length>1?(h[h.length-1][0]-h[0][0])/Math.max(1,h[h.length-1][1]-h[0][1]):0;
stage.addEventListener("pointermove",e=>{if(!pd||e.pointerId!==pd.id)return;const dx=e.clientX-pd.x,dy=e.clientY-pd.y;pd.h.push([e.clientX,performance.now()]);if(pd.h.length>6)pd.h.shift();
 if(!drag){if(busy||Math.abs(dx)<10||Math.abs(dx)<Math.abs(dy)*1.2)return;const f=dx<0;if(!can(f)){pd=null;return}busy=true;hide();drag=begin(f);try{stage.setPointerCapture(e.pointerId)}catch(_){}}
 const p=Math.max(0,Math.min(1,(drag.f?-dx:dx)/(pw*(single?.95:1.9)))),v=speed(pd.h),k=Math.max(-.5,Math.min(.8,(drag.f?-v:v)*.5))*Math.sin(Math.PI*p)+.35*Math.sin(Math.PI*p);
 pose(drag,drag.f?180*p:180-180*p,k*(drag.f?1:-1))});
async function up(e,cancel){if(!pd||e.pointerId!==pd.id)return;const q=pd,d=drag;pd=drag=null;
 if(!d){if(cancel||Math.abs(e.clientX-q.x)>9||Math.abs(e.clientY-q.y)>9)return;if(q.el.closest&&q.el.closest(".lk"))return;const a=q.el.closest&&q.el.closest("[data-go]");if(a){jump(+a.dataset.go);return}const r=book.getBoundingClientRect(),x=(e.clientX-r.left)/r.width;go(single?x>.35:cur===0?true:cur>=M?false:x>.5);return}
 const now=performance.now(),l=q.h[q.h.length-1][1];q.h=now-l>90?[[e.clientX,now-1],[e.clientX,now]]:[...q.h,[e.clientX,now]];
 const v=speed(q.h),vin=d.f?-v:v,p=d.f?d.th/180:1-d.th/180,ok=!cancel&&(p>.5||vin>.35&&p>.04),to=ok===d.f?180:0;if(ok)rustle();else cam(cur);
 await run(d,to,Math.max(260,1000*Math.abs(to-d.th)/180*(vin>.8?.6:.9)),out,ok?d.f:!d.f,Math.abs(d.b)*(ok?1:-1));end(d,ok)}
stage.addEventListener("pointerup",e=>up(e,false));stage.addEventListener("pointercancel",e=>up(e,true));
book.addEventListener("click",e=>{const a=e.target.closest("a[data-go]");if(a){e.preventDefault();if(!e.detail)jump(+a.dataset.go)}});
/* ---- старт ---- */
const m=/^#p(\d+)$/.exec(location.hash);make();single=stage.clientWidth<stage.clientHeight*1.02;cur=norm(m?Math.min(M-1,m[1]-1):0);layout();
addEventListener("resize",()=>busy?relay=true:layout());document.fonts&&document.fonts.ready.then(()=>busy?relay=true:layout());
}
