/* «ГРАНДИ ОДЕСИ» — механіка журналу (та сама, що в «РИТМУ» й «ГІППОКРАТІ»). Тексти лежать у content.js. */
"use strict";{
/* фото не дійшло через слабкий зв’язок: до трьох повторних спроб */
addEventListener("error",e=>{const i=e.target;if(!i||i.tagName!=="IMG")return;const n=+(i.dataset.n||0);if(n>2)return;i.dataset.n=n+1;setTimeout(()=>{const u=new URL(i.src);u.searchParams.set("r",n+1);i.src=u},1500*(n+1))},true);
const $=s=>document.querySelector(s),P=PAGES,M=P.length,root=document.documentElement,book=$("#book"),stage=$("#stage");
let L=0,single=true,pw=0,ph=0,cur=0,busy=false,drag=null,pd=null,queue=0,hinted=false;   // cur — номер сторінки (на розвороті — правої; M — задня обкладинка)
const NM=["ГРАНДИ ОДЕСИ","GRANDEES OF ODESA","GRANDS D’ODESA"],LG=["uk","en","fr"],LI=l=>LG.indexOf(l);try{L=Math.max(0,LI(localStorage.getItem("grandy-zhurnal-lang")))}catch(e){}{const q=/[?&]lang=(uk|en|fr)/.exec(location.search);if(q)L=LI(q[1])}
const t=a=>a?(a[L]||a[1]).replace(/ (?=[:;?!»])/g,"\u00a0").replace(/« /g,"«\u00a0").replace(/(№|No\.|n°) (?=\d)/g,"$1\u00a0").replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/[\p{L}]+(?:-[\p{L}]+)+/gu,m=>`<span class="nw">${m}</span>`):"";
const mast=()=>`<img class="mast" src="img/lytyi-${LG[L]}.webp" alt="${NM[L]}" draggable="false">`;
/* підказка мови для посилань на сайти: французької там немає */
const SL=()=>L?"en":"uk";
const secName=p=>p.sec?t(RUBRICS[p.sec]):t(p.name),tag=p=>secName(p)?`<span class="tag">${secName(p)}</span>`:"";
const fo=(i,on)=>`<div class="fo${on?" on":""}"><span>${NM[L]}</span><span>${i+1}</span></div>`,im=(p,c="im")=>p.draw?(window.RIS||{})[p.draw]:p.video?`<video class="${c} live" src="img/${p.video}" poster="img/${p.img}" muted loop playsinline disablepictureinpicture preload="auto" style="object-position:${p.pos||"50% 50%"}"></video>`:`<img class="${c}" src="img/${p.img}" alt="" draggable="false" style="object-position:${p.pos||"50% 50%"}">`;
/* мерехтіння золота й каменів: [x, y, розмір] у частках картинки */
const spk=(w,h,a,c="",fit="xMidYMid slice")=>`<svg class="spk ${c}" viewBox="0 0 ${w} ${h}" preserveAspectRatio="${fit}" aria-hidden="true">${a.map(([x,y,k])=>`<g transform="translate(${x*w} ${y*h}) scale(${k})"><path d="M0-1Q.015-.045 .035-.035Q.045-.015 .8 0Q.045.015 .035.035Q.015.045 0 1Q-.015.045-.035.035Q-.045.015-.8 0Q-.045-.015-.035-.035Q-.015-.045 0-1ZM.13 0A.13.13 0 1 0-.13 0A.13.13 0 1 0 .13 0Z"/></g>`).join("")}</svg>`;
/* скільки місць вільно */
const vil=n=>n?[n===1?"Вільне 1 місце":`Вільно ${n} місця`,n===1?"1 place open":`${n} places open`,n===1?"1 place libre":`${n} places libres`][L]:["Місця зайнято","All places taken","Complet"][L];
const rays=`<svg class="rays" viewBox="-100 -100 200 200" aria-hidden="true">${Array.from({length:48},(_,i)=>`<path transform="rotate(${i*7.5})" opacity="${i%2?.35:.8}" d="M0 -${i%2?80:98}L${i%2?.9:1.7} 0H-${i%2?.9:1.7}Z"/>`).join("")}</svg>`;
const V={
cover:p=>["cv",`<video class="wo live" src="img/${p.video}" poster="img/${p.img}" autoplay muted loop playsinline disablepictureinpicture preload="auto" aria-label="${t(p.alt)}"></video><div class="iss">${p.themes.map(x=>`<span>${t(x)}</span>`).join("")}</div><div class="cap bottom">${mast()}<h1>${t(p.main)}</h1><ul>${p.lines.map(x=>`<li>${t(x)}</li>`).join("")}</ul><div class="ft"><div class="num">${t(p.issue)}</div><div class="flip"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg><span>${["Гортайте сторінки","Swipe to turn the pages","Tournez les pages"][L]}</span></div></div></div><div class="gl"></div>`],
art:(p,i)=>["",im(p)+`<div class="gl"></div><div class="cap ${p.at}${p.dark?" dark":""}">${p.quote?`<p class="q">${t(p.quote)}</p>${p.by?`<p class="by">${t(p.by)}</p>`:""}`:`${tag(p)}<h2>${t(p.h)}</h2><p>${t(p.lead)}</p>${p.src?`<p style="font-size:calc(var(--u)*2.9);opacity:.85">${t(p.src)}</p>`:""}${dali(p,i)}`}</div>`+fo(i,p.dark)],
kart:(p,i)=>["kt1",`<div class="kw">${p.foto?`<div class="zum">${im({img:p.img,pos:"50% 100%"})}${spk(p.foto[0],p.foto[1],p.foto[2],"","xMidYMax slice")}</div>`:im(p,"im pan")}<div class="gl"></div>${p.free!=null||p.flag?`<div class="rama"></div>`:""}${p.free!=null||p.flag?`<div class="free${p.free===0?" zan":""}">${p.flag?t(p.flag):vil(p.free)}</div>`:""}</div><div class="kc1">${p.quote?`<p class="q">${t(p.quote)}</p>`:`${tag(p)}<h2>${t(p.h)}</h2><p class="ld">${t(p.lead)}</p>`}${p.src?`<p class="src">${t(p.src)}</p>`:""}${dali(p,i)}</div>`+fo(i,1)],
places:(p,i)=>["tx toc plc night",`${tag(p)}<h2>${t(p.h)}</h2><div class="bd">${P.map((q,j)=>q.free!=null?`<a href="#p${j+1}" data-go="${j}"><span><strong>${t(q.dir)}</strong></span><i>${[1,2,3].map(n=>`<svg viewBox="-12 -12 24 24" class="${n<=q.free?"on":""}"><path d="M0-11L3-3 11 0 3 3 0 11-3 3-11 0-3-3z"/></svg>`).join("")}</i></a>`:"").join("")}<div class="note">${t(p.note)}</div><div class="plb"><a class="lk" draggable="false" href="../${p.link[0]}?lang=${SL()}${p.link[2]}">${t(p.link[1])}</a><b class="call">${t(p.call)}</b></div></div>`+fo(i)],
gram:(p,i)=>["gr",rays+`<div class="gw"><img src="img/${p.img}" alt="${t(p.alt)}" draggable="false"></div><div class="gc">${tag(p)}<h2>${t(p.h)}</h2>${dali(p,i)}</div>`+fo(i,1)],
/* «Афіша Одеси»: шість головних подій місяця з ../afisha-odesa/podii.js; минулі зникають самі */
afisha:(p,i)=>{const c=window.AF&&AF.current(),b=`<div class="afb"><a class="lk" draggable="false" href="../afisha-odesa/?lang=${LG[L]}">${["Вся афіша","Full programme","Toute l’affiche"][L]}</a></div>`;
 return["tx night afs",`${tag(p)}<h2>${c?AF.month(c.m,L):t(window.AF?AF.WAIT:p.name)}</h2><div class="bd">${c?AF.top(c,6).map(e=>{const w=AF.dm(e.to||e.d,L),k=w.indexOf(" ");return`<div class="af"><div class="afd">${e.to?`<small>${["до","until","jusqu’au"][L]}</small>`:""}<b>${w.slice(0,k)}</b><small>${w.slice(k+1)}</small></div><div><strong>${t(e.ti)}</strong><span>${t([0,0,0].fill(AF.short(e,L)))}, <em>${e.to?e.hrs||"":e.t}</em></span></div></div>`}).join(""):`<p>${["Ми вже обираємо найкращі вечори нового місяця. Завіса скоро підніметься!","We are already choosing the finest evenings of the new month. The curtain will soon rise!","Nous choisissons déjà les plus belles soirées du mois. Le rideau se lèvera bientôt !"][L]}</p>`}${b}</div>`+fo(i)]},
/* живий тривимірний Орден: спільний рушій assets/jewel3d.js; без WebGL лишається світлина */
order:(p,i)=>["st one",rays+`<div class="halo"></div><div class="o3d" data-jewel3d="${p.d3}" data-jewel3d-touch="off" data-jewel3d-amp=".7"><img src="img/${p.img}" alt="${t(p.h)}" draggable="false">${spk(100,100,[[.49,.257,9],[.5,.02,8],[.978,.5,7],[.487,.978,7],[.022,.495,7],[.8,.2,6]],"","xMidYMid meet")}</div><div class="cap bottom dark">${tag(p)}<h2>${t(p.h)}</h2><p>${t(p.lead)}</p></div>`+fo(i,1)],
text:(p,i)=>["tx "+p.tone+(p.ode?" ode":""),`${tag(p)}<h2>${t(p.h)}</h2><div class="bd"><div class="${p.drop?"drop":""}">${p.p.map(x=>`<p>${t(x).replace(/\n/g,"<br>")}</p>`).join("")}</div>${p.pull?`<div class="pull">${t(p.pull)}</div>`:""}${p.note?`<div class="note">${t(p.note)}</div>`:""}${p.sign?`<div class="sign">${t(p.sign).replace(/^(.+)\n/,"<small>$1</small>")}</div>`:""}${p.link?`<div><a class="lk" draggable="false" href="../${p.link[0]}?lang=${SL()}${p.link[2]||""}">${t(p.link[1])}</a></div>`:""}</div>`+fo(i)],
list:(p,i)=>["tx "+p.tone+(p.tight?" tight":""),`${tag(p)}<h2>${t(p.h)}</h2><div class="bd"><ol>${p.items.map(q=>`<li><b>${t(q[0])}</b>${t(q[1])}</li>`).join("")}</ol>${p.note?`<div class="note">${t(p.note)}</div>`:""}${p.link?`<div><a class="lk" draggable="false" href="../${p.link[0]}?lang=${SL()}${p.link[2]||""}">${t(p.link[1])}</a></div>`:""}</div>`+fo(i)],
toc:(p,i)=>{const a=P.map((q,j)=>[q,j]).filter(([q])=>(/^(art|kart|order|gram)$/.test(q.type)||q.toc)&&q.sec&&!q.skip&&q.sec!=="talk"),n=Math.ceil(a.length/2);return["tx toc night",`<h2>${t(p.name)}</h2><div class="bd">${a.slice(p.half*n,p.half*n+n).map(([q,j])=>`<a href="#p${j+1}" data-go="${j}"><b>${j+1}</b><span><strong>${secName(q)}</strong>${t(q.toc||q.h)}</span></a>`).join("")}</div>`+fo(i)]},
back:p=>["bk",rays+`${mast()}<div class="q">${t(p.line)}</div><div class="ord"><img src="img/order.webp" alt="" draggable="false"></div><div class="sm">${t(p.small).replace(/\n/g,"<br>")}</div><div class="gl"></div>`]};
/* на телефоні видно одну сторінку: кнопка під заголовком веде до самої статті */
const dali=(p,i)=>{const n=P[i+1];return p.sec&&n&&n.sec===p.sec&&!/^(kart|art|gram)$/.test(n.type)?`<a class="dali" draggable="false" href="#p${i+2}" data-go="${i+1}">${(p.sec==="talk"?["Запитання героєві","Questions for the hero","Questions au héros"]:p.sec==="heroes"?["Обрати місце","Choose a place","Choisir une place"]:p.sec==="afisha"?["Події місяця","This month","Ce mois-ci"]:p.sec==="vikt"?["До загадок","To the riddles","Vers les énigmes"]:["Читати статтю","Read the article","Lire l’article"])[L]}<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg></a>`:""};
let els=[];
const meas=document.createElement("div");meas.id="meas";document.body.append(meas);
function make(){meas.innerHTML="";els=P.map((p,i)=>{const e=document.createElement("section"),[c,h]=V[p.type](p,i);e.className=`pg ${c} ${i%2?"even":"odd"}`;e.innerHTML=h.replace(/ (src|poster)="(img\/(?!order|lytyi|cover))/g,' data-$1="$2');meas.append(e);return e});near(cur);fit()}
/* картинки й відео вантажаться лише поблизу поточної сторінки */
function near(c){for(let i=Math.max(0,c-3);i<Math.min(M,c+5);i++)els[i].querySelectorAll("[data-src]").forEach(m=>{if(m.dataset.poster){m.poster=m.dataset.poster;delete m.dataset.poster}m.src=m.dataset.src;delete m.dataset.src})}
/* текст заповнює сторінку; слова ніколи не розриваються */
function fit(){for(const e of els){const home=e.parentNode;if(home!==meas)meas.append(e);
 for(const h of e.querySelectorAll("h1,h2")){h.style.fontSize="";let f=parseFloat(getComputedStyle(h).fontSize),n=0;while(h.scrollWidth>h.clientWidth+1&&n++<30)h.style.fontSize=(f*=.96)+"px"}
 const b=e.querySelector(".bd");if(b){let lo=.4,hi=e.classList.contains("toc")?1.05:1.12;const ok=f=>{b.style.setProperty("--fs",f);return b.scrollHeight<=b.clientHeight+1&&b.scrollWidth<=b.clientWidth+1};if(!ok(hi)){for(let i=0;i<8;i++){const m=(lo+hi)/2;ok(m)?lo=m:hi=m}ok(lo)}}
 const kc=e.querySelector(".kc1");if(kc){let f=1;kc.style.setProperty("--k",1);const tis=()=>{const s=getComputedStyle(kc),A=kc.firstElementChild,B=[...kc.children].filter(x=>x.offsetHeight).pop();return kc.scrollHeight>kc.clientHeight+1||B.offsetTop+B.offsetHeight-A.offsetTop>kc.clientHeight-parseFloat(s.paddingTop)-parseFloat(s.paddingBottom)+1};while(tis()&&f>.55)kc.style.setProperty("--k",f-=.04)}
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
 put(sl,single?-1:cur-1);put(sr,cur);window.jewel3d&&[sl,sr].forEach(s=>jewel3d.scan(s));cam(cur);ui();alive();grai();for(let i=cur-3;i<cur+5;i++)els[i]&&els[i].querySelectorAll("img").forEach(m=>m.decode&&m.decode().catch(()=>{}))}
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
for(const e of["pointerdown","pointerup","keydown"])addEventListener(e,()=>sound&&ctx(),true);
/* ---- музика сторінки: поле zvuk:[файл, довжина кола]; звучить на сторінці та її статті, слухається кнопки звуку ---- */
let gra=null;const zv={};
function grai(){const q=[single?-1:cur-1,cur].map(i=>P[i]).filter(p=>p&&p.sec).map(p=>P.find((x,n)=>x.zvuk&&x.sec===p.sec&&Math.abs(n-P.indexOf(p))<3)).find(Boolean),k=sound&&!document.hidden&&q?q.zvuk[0]:"";if((gra?gra.k:"")===k)return;
 if(gra){const g=gra;gra=null;if(g.s){const n=ac.currentTime;g.g.gain.cancelScheduledValues(n);g.g.gain.setValueAtTime(g.g.gain.value,n);g.g.gain.linearRampToValueAtTime(0,n+.9);g.s.stop(n+1)}}
 if(!k)return;const a=ctx();if(!a)return;const me=gra={k};
 (zv[k]=zv[k]||fetch("img/"+k).then(r=>r.arrayBuffer()).then(b=>new Promise((y,n)=>a.decodeAudioData(b,y,n)))).then(b=>{if(gra!==me)return;const s=me.s=a.createBufferSource(),g=me.g=a.createGain(),n=a.currentTime;s.buffer=b;s.loop=true;s.loopStart=.1;s.loopEnd=.1+q.zvuk[1];g.gain.setValueAtTime(0,n);g.gain.linearRampToValueAtTime(.55,n+1.2);s.connect(g);g.connect(a.destination);s.start(n,.22)}).catch(()=>{delete zv[k];if(gra===me)gra=null})}
document.addEventListener("visibilitychange",grai);
/* ---- аркуш із трьох сегментів, що вигинається ---- */
const inc=()=>single?1:2,can=f=>f?cur+inc()<=(single?M-1:M):cur-inc()>=0;
/* жива обкладинка: грає сама; на аркуші, що гортається, стоїть її поточний кадр */
function still(a,c){const v=a.querySelector("video"),k=c.querySelector("video");if(!k)return;const st=`object-position:${getComputedStyle(v).objectPosition};animation:none`;const n=document.createElement("canvas"),W=v.videoWidth,H=v.videoHeight;if(!W||v.readyState<2){const m=new Image;m.src=v.poster;m.className=k.className;m.style.cssText=st;m.alt="";k.replaceWith(m);return}n.width=W;n.height=H;n.className=k.className;n.style.cssText=st;n.getContext("2d").drawImage(v,0,0);k.replaceWith(n)}
function alive(){for(const v of document.querySelectorAll("video.live")){v.muted=true;if(book.contains(v)&&!document.hidden){if(v.paused){const q=v.play();q&&q.catch(()=>{})}}else v.pause()}}
document.addEventListener("visibilitychange",alive);addEventListener("pointerdown",alive,true);
const clone=i=>{if(i<0||i>=M){const b=document.createElement("div");b.className="pg blank";return b}const c=els[i].cloneNode(true);still(els[i],c);c.querySelectorAll("img").forEach(m=>m.decoding="sync");const a=[...els[i].querySelectorAll(".o3d canvas")];c.querySelectorAll(".o3d canvas").forEach((m,j)=>{try{a[j].width&&m.getContext("2d").drawImage(a[j],0,0)}catch(e){}});return c};
/* тінь від аркуша на сторінках під ним */
const shR=document.createElement("div"),shL=document.createElement("div");shR.className="under r";shL.className="under l";
function begin(f){const to=cur+(f?inc():-inc());near(to);const F=f?cur:to,B=single?-1:F+1,T=document.createElement("div");T.className="turn";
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
function ui(){const w=(...a)=>a[L];$("#toc").innerHTML='<svg viewBox="0 0 24 24"><path d="M4 6h16M4 12h16M4 18h11"/></svg>';$("#toc").ariaLabel=w("Зміст","Contents","Sommaire");$("#snd").innerHTML=sound?S.on:S.off;$("#snd").ariaLabel=sound?w("Вимкнути звук","Turn sound off","Couper le son"):w("Увімкнути звук","Turn sound on","Activer le son");
 $("#pos").textContent=!hinted?w("Гортайте сторінки","Swipe the pages","Tournez les pages"):single?`${cur+1} / ${M}`:cur===0||cur>=M?`${cur?M:1} / ${M}`:`${cur}–${cur+1} / ${M}`;$("#prev").disabled=!can(false);$("#next").disabled=!can(true);$("#prev").ariaLabel=w("Назад","Back","Retour");$("#next").ariaLabel=w("Далі","Next","Suivant");
 document.querySelectorAll(".lng button").forEach(b=>b.setAttribute("aria-pressed",b.dataset.l===LG[L]));root.lang=LG[L];document.title=NM[L];
 try{history.replaceState(null,"",cur?"#p"+(Math.min(cur,M-1)+1):location.pathname+location.search)}catch(e){}}
function hide(){if(!hinted){hinted=true;ui()}}
$("#toc").onclick=()=>jump(P.findIndex(p=>p.type==="toc"));$("#prev").onclick=()=>go(false);$("#next").onclick=()=>go(true);
$("#snd").onclick=()=>{sound=!sound;try{localStorage.setItem("almanakh-sound",sound?"on":"off")}catch(e){}rustle();ui();grai()};
$(".lng").onclick=e=>{const b=e.target.closest("button");if(!b||busy)return;const n=LG.indexOf(b.dataset.l);if(n===L)return;L=n;try{localStorage.setItem("grandy-zhurnal-lang",LG[n])}catch(e){}back(sl);back(sr);make();show()};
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
