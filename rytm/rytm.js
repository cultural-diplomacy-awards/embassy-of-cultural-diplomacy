/* «РИТМ» — механіка журналу. Тексти лежать у content.js. */
"use strict";{
const $=s=>document.querySelector(s),P=PAGES,M=P.length,root=document.documentElement,book=$("#book"),stage=$("#stage");
let L=0,single=true,pw=0,ph=0,cur=0,busy=false,drag=null,pd=null,queue=0,hinted=false;   // cur — номер сторінки (на розвороті — правої; M — задня обкладинка)
const LG=["uk","en","fr"];try{L=Math.max(0,LG.indexOf(localStorage.getItem("rytm-lang")))}catch(e){}{const q=/[?&]lang=(uk|en|fr)/.exec(location.search);if(q)L=LG.indexOf(q[1])}
const t=a=>a?(L===2?(a[2]||a[1]).replace(/ (?=[:;?!»])/g,"\u00a0").replace(/« /g,"«\u00a0"):a[L]||a[1]).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/[\p{L}]+(?:-[\p{L}]+)+/gu,m=>`<span class="nw">${m}</span>`):"";
/* логотип: літери намальовані для журналу */
const R=(x,y,w,h)=>`M${x} ${y}h${w}v${h}h${-w}z`,bowl="M28 0H40C62 0 72 12 72 28S62 57 40 57H28V53.5H36C46 53.5 48 44 48 28S46 3.5 36 3.5H28Z";
const G={"Р":[74,R(-2,0,40,3)+R(-2,97,38,3)+R(4,0,24,100)+bowl],"И":[96,R(0,0,36,3)+R(0,97,36,3)+R(60,0,36,3)+R(60,97,36,3)+R(6,0,24,100)+R(66,0,24,100)+"M30 82L66 8V17L30 91Z"],
"Т":[84,"M0 0H84V30H81.5C80 14 72 5 54 3.5V97H64V100H20V97H30V3.5C12 5 4 14 2.5 30H0Z"],"М":[116,"M0 0H34L62 70L88 0H116V3H110V97H116V100H80V97H86V14L56 92H53L14 8V97H24V100H0V97H10V3H0Z"],
"R":[84,R(-2,0,40,3)+R(-2,97,38,3)+R(4,0,24,100)+bowl+"M34 56H46C62 60 58 97 78 97H84V100H72C44 100 54 62 34 58Z"],"Y":[94,"M0 0H40V3H33L57 50L76 3H66V0H94V3H80L58 58V97H68V100H24V97H34V60L6 3H0Z"]};G.T=G["Т"];G.M=G["М"];
const mast=()=>{let x=2,s="";for(const c of L?"RYTM":"РИТМ"){s+=`<path transform="translate(${x} 0)" d="${G[c][1]}"/>`;x+=G[c][0]+9}return`<svg class="mast" viewBox="0 0 ${x-7} 100" role="img" aria-label="${L?"RYTM":"РИТМ"}">${s}</svg>`};
const secName=p=>p.sec?t(RUBRICS[p.sec]):t(p.name),tag=p=>secName(p)?`<span class="tag">${secName(p)}</span>`:"";
const fo=(i,on)=>`<div class="fo${on?" on":""}"><span>${L?"RYTM":"РИТМ"}</span><span>${i+1}</span></div>`,im=(p)=>p.video?`<video class="im live" src="img/${p.video}" poster="img/${p.img}" muted loop playsinline disablepictureinpicture preload="none" style="object-position:${p.pos||"50% 50%"}"></video>`:`<img class="im" src="img/${p.img}" alt="" draggable="false" style="object-position:${p.pos||"50% 50%"}">`;
/* «Подіум»: зала, прожектори, золота доріжка, спалахи камер */
const hall=q=>{const id=q?"b":"a",fl=[[6,47],[13,52],[21,46],[27,53],[34,48],[66,49],[73,53],[80,46],[88,52],[95,48],[3,57],[17,59],[84,59],[97,57]];
return`<svg class="hall" viewBox="0 0 100 150" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs><linearGradient id="bm${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff3d6" stop-opacity=".85"/><stop offset=".55" stop-color="#ffd98c" stop-opacity=".28"/><stop offset="1" stop-color="#ffd98c" stop-opacity="0"/></linearGradient><linearGradient id="wk${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6df"/><stop offset=".3" stop-color="#e9bd62"/><stop offset="1" stop-color="#7a3a12"/></linearGradient><radialGradient id="gw${id}"><stop offset="0" stop-color="#fff8e4"/><stop offset=".35" stop-color="#ffd98c" stop-opacity=".6"/><stop offset="1" stop-color="#ffd98c" stop-opacity="0"/></radialGradient></defs>
<rect width="100" height="150" fill="#16040b"/><rect y="40" width="100" height="24" fill="#3a0a1c"/><ellipse cx="50" cy="62" rx="46" ry="30" fill="url(#gw${id})" opacity=".75"/>
<g class="bms">${[[8,30,56],[30,40,58],[50,40,60],[70,42,60],[92,44,70]].map(([x,a,b])=>`<path d="M${x-1.2} -2H${x+1.2}L${b} 96H${a}Z" fill="url(#bm${id})"/>`).join("")}</g>
<path d="M0 64H100V150H0Z" fill="#1d0610"/><path d="M44 62H56L88 150H12Z" fill="url(#wk${id})"/><path d="M44 62L12 150M56 62L88 150" stroke="#fff3d0" stroke-width=".7"/><path d="M50 62V150" stroke="#fff" stroke-width="5" opacity=".16"/>
<g class="fls" fill="#fff">${fl.map(([x,y],i)=>`<path style="animation-delay:${(-i*.83).toFixed(2)}s" d="M${x} ${y-2.6}L${x+.45} ${y-.45}L${x+2.6} ${y}L${x+.45} ${y+.45}L${x} ${y+2.6}L${x-.45} ${y+.45}L${x-2.6} ${y}L${x-.45} ${y-.45}Z"/>`).join("")}</g></svg>`};
const wave=k=>{let d="";for(let x=0;x<=400;x+=5){const u=x/400,a=94*(.03+.52*Math.exp(-Math.pow((u-.375)/.075,2))+Math.exp(-Math.pow((u-.625)/.085,2))-.42*Math.exp(-Math.pow((u-.5)/.045,2))-.42*Math.exp(-Math.pow((u-.765)/.045,2)));d+=(x?"L":"M")+x+" "+(100-a*k).toFixed(1)}return d};
/* рисовані живі заставки: золота квітка в променях; дім, де загораються вікна */
const star=(x,y,r,d)=>`<path class="tw" style="animation-delay:${d}s" d="M${x} ${y-r}L${x+r*.18} ${y-r*.18}L${x+r} ${y}L${x+r*.18} ${y+r*.18}L${x} ${y+r}L${x-r*.18} ${y+r*.18}L${x-r} ${y}L${x-r*.18} ${y-r*.18}Z"/>`;
const sky=(a,c)=>a.map(([x,y,r],n)=>`<g fill="${c||"#fff6d8"}">${star(x,y,r,(-n*.57).toFixed(2))}</g>`).join("");
const SCN={bloom:()=>{const pt=(n,l,w,o,f,k)=>Array.from({length:n},(_,q)=>`<path transform="rotate(${q*360/n+o})" d="M0 0C${-w} ${-l*.35} ${-w*.9} ${-l*.75} 0 ${-l}C${w*.9} ${-l*.75} ${w} ${-l*.35} 0 0Z" fill="url(#${f})" stroke="#fff0c2" stroke-width=".35"/>`).join("");
return`<svg class="scn" viewBox="0 0 100 190" preserveAspectRatio="xMidYMin slice" aria-hidden="true"><defs><radialGradient id="hb" cx=".5" cy=".36" r=".75"><stop offset="0" stop-color="#1f8a72"/><stop offset=".45" stop-color="#0c4a40"/><stop offset="1" stop-color="#03201d"/></radialGradient><radialGradient id="hp" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="34"><stop offset="0" stop-color="#8a4a08"/><stop offset=".45" stop-color="#dba038"/><stop offset="1" stop-color="#ffeeb8"/></radialGradient><radialGradient id="hq" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="22"><stop offset="0" stop-color="#b3123f"/><stop offset=".6" stop-color="#f2768f"/><stop offset="1" stop-color="#ffe3dc"/></radialGradient><radialGradient id="hg"><stop offset="0" stop-color="#fff3c4" stop-opacity=".8"/><stop offset="1" stop-color="#ffd98c" stop-opacity="0"/></radialGradient></defs><rect width="100" height="190" fill="url(#hb)"/><g transform="translate(50 64)"><circle r="58" fill="url(#hg)"/><g class="ry">${Array.from({length:24},(_,q)=>`<path transform="rotate(${q*15})" d="M-.9 -38L0 ${q%2?-62:-78}L.9 -38Z" fill="#ffe3a0" opacity="${q%2?.45:.75}"/>`).join("")}</g><g class="bl">${pt(12,36,9,15,"hp")}</g><g class="bl b2">${pt(10,24,7,0,"hq")}</g><circle r="6.5" fill="#ffe9a6" stroke="#b9791b" stroke-width=".8"/><g fill="#a9640a">${Array.from({length:14},(_,q)=>{const a=q*2.4,r=1.45*Math.sqrt(q);return`<circle cx="${(r*Math.cos(a)).toFixed(2)}" cy="${(r*Math.sin(a)).toFixed(2)}" r=".5"/>`}).join("")}</g></g>${sky([[14,20,3.4],[86,28,4],[10,88,3],[90,96,3.6],[74,10,2.6],[28,112,3],[70,118,2.6]])}</svg>`},
house:()=>{const w=(x,y,n)=>`<g><path d="M${x} ${y+14}V${y+4.5}A4.5 4.5 0 0 1 ${x+9} ${y+4.5}V${y+14}Z" fill="#3a1026"/><path class="wn" style="animation-delay:${(n*.35).toFixed(2)}s" d="M${x} ${y+14}V${y+4.5}A4.5 4.5 0 0 1 ${x+9} ${y+4.5}V${y+14}Z" fill="url(#wl)"/><path d="M${x} ${y+14}V${y+4.5}A4.5 4.5 0 0 1 ${x+9} ${y+4.5}V${y+14}ZM${x+4.5} ${y}V${y+14}M${x} ${y+7}H${x+9}" fill="none" stroke="#e9bd62" stroke-width=".6"/><path d="M${x-1} ${y+15}H${x+10}" stroke="#ffe3a0" stroke-width="1"/></g>`;
return`<svg class="scn" viewBox="0 0 100 190" preserveAspectRatio="xMidYMin slice" aria-hidden="true"><defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#160a38"/><stop offset=".35" stop-color="#4b1d63"/><stop offset=".62" stop-color="#b8476a"/><stop offset="1" stop-color="#2a0a14"/></linearGradient><linearGradient id="wa" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5a1836"/><stop offset=".5" stop-color="#8c2a4c"/><stop offset="1" stop-color="#4a1230"/></linearGradient><radialGradient id="wl" cx=".5" cy=".7" r=".8"><stop offset="0" stop-color="#fffbe0"/><stop offset="1" stop-color="#ffb23e"/></radialGradient><radialGradient id="mn"><stop offset="0" stop-color="#fff6d0" stop-opacity=".7"/><stop offset="1" stop-color="#fff6d0" stop-opacity="0"/></radialGradient></defs><rect width="100" height="190" fill="url(#sk)"/><circle cx="78" cy="24" r="22" fill="url(#mn)"/><circle cx="78" cy="24" r="8" fill="#fff3cc"/>${sky([[14,16,3.4],[34,28,2.6],[52,12,3],[92,48,2.8],[8,46,2.6],[60,36,2.2]])}
<path d="M14 64L50 40L86 64Z" fill="#3b0f2a" stroke="#f0c469" stroke-width="1"/><circle cx="50" cy="55" r="4.6" fill="url(#wl)" stroke="#e9bd62" stroke-width=".8"/><path d="M18 65H82V122H18Z" fill="url(#wa)"/><path d="M14 64.5H86M17 91.5H83" stroke="#f0c469" stroke-width="1.6"/>${[24,45.5,67].map((x,n)=>w(x,71,n)).join("")}${w(24,98,4)}${w(67,98,5)}<path d="M42 122V104A8 8 0 0 1 58 104V122Z" fill="url(#wl)" class="wn" style="animation-delay:1.05s"/><path d="M42 122V104A8 8 0 0 1 58 104V122M50 96V122" fill="none" stroke="#f0c469" stroke-width="1"/><path d="M36 122H64L78 150H22Z" fill="#ffc35a" opacity=".32"/><path d="M0 122H100V190H0Z" fill="#2a0a14" opacity=".55"/><path d="M34 122H66M31 125H69" stroke="#f0c469" stroke-width="1.2"/>${[8,92].map(x=>`<path d="M${x} 122C${x-7} 112 ${x-5} 98 ${x} 84C${x+5} 98 ${x+7} 112 ${x} 122Z" fill="#123c34" stroke="#d9a94e" stroke-width=".5"/>`).join("")}</svg>`}};
/* цитата з підписом: cit:[текст, автор] */
const lap=x=>[`«${x.replace(/\.$/,"")}».`,`“${x}”`,`«\u00a0${x}\u00a0»`][L],cit=p=>p.cit?`<figure class="cit"><blockquote>${lap(t(p.cit[0]))}</blockquote><figcaption>${t(p.cit[1])}</figcaption></figure>`:"";
const V={
cover:p=>["cv",`<video class="wo live" src="img/${p.video}" poster="img/${p.img}" autoplay muted loop playsinline disablepictureinpicture preload="auto" aria-label="${["Елегантна жінка в смарагдовій шовковій сукні","Elegant woman in an emerald silk gown","Femme élégante en robe de soie émeraude"][L]}"></video>${mast()}<div class="iss">${p.themes.map(x=>`<span>${t(x)}</span>`).join("")}</div><div class="cap bottom">${p.hot?`<span class="tag hot">${t(p.hot)}</span>`:""}<h1>${t(p.main)}</h1><ul>${p.lines.map(x=>`<li>${t(x)}</li>`).join("")}</ul><div class="ft"><div class="num">${t(p.issue)}</div><div class="flip"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg><span>${["Гортайте сторінки","Swipe to turn the pages","Tournez les pages"][L]}</span></div></div></div><div class="gl"></div>`],
art:(p,i)=>["",(p.img?im(p):SCN[p.draw]())+`<div class="gl"></div><div class="cap ${p.at}${p.dark?" dark":""}">${p.quote?`<p class="q">${t(p.quote)}</p>${p.by?`<p class="by">${t(p.by)}</p>`:""}`:`${tag(p)}<h2>${t(p.h)}</h2><p>${t(p.lead)}</p>${p.src?`<p style="font-size:calc(var(--u)*3);font-style:italic;opacity:.9">${t(p.src)}</p>`:""}`}</div>`+fo(i,p.dark)],
runway:(p,i)=>["rw"+(p.video?" vd":""),(p.video?im(p):hall())+`<div class="big"><span class="tag hot">${["Нова рубрика","New section","Nouvelle rubrique"][L]}</span>${p.video?`<h2 class="lt"><img src="img/podium-${LG[L]}.webp?v=1" alt="${t(p.h)}" draggable="false"></h2>`:`<h2>${t(p.h)}</h2>`}</div><div class="rl">${t(p.lead)}</div>`+fo(i,1)],
portrait:(p,i)=>["pt",(p.img?im(p)+'<div class="gl"></div>':hall(1)+'<div class="fr"><i></i></div>')+`<div class="cap bottom dark">${tag(p)}<h2>${t(p.h)}</h2><p>${t(p.lead)}</p></div>`+fo(i,1)],
text:(p,i)=>["tx "+p.tone,`${tag(p)}<h2>${t(p.h)}</h2><div class="bd"><div class="${p.drop?"drop":""}">${p.p.map(x=>`<p>${t(x)}</p>`).join("")}</div>${p.pull?`<div class="pull">${t(p.pull)}</div>`:""}${cit(p)}${p.sign?`<div class="sign">${t(p.sign).replace(/^(.+)\n/,"<small>$1</small>")}</div>`:""}${p.link?`<div><a class="lk" draggable="false" href="${p.link[0]}?lang=${LG[L]}#zaiavka">${t(p.link[1])}</a></div>`:""}</div>`+fo(i)],
list:(p,i)=>["tx "+p.tone,`${tag(p)}<h2>${t(p.h)}</h2><div class="bd"><ol>${p.items.map(q=>`<li><b>${t(q[0])}</b>${t(q[1])}</li>`).join("")}</ol>${cit(p)}${p.note?`<div class="note">${t(p.note)}</div>`:""}${p.link?`<div><a class="lk" draggable="false" href="${p.link[0]}?lang=${LG[L]}#zaiavka">${t(p.link[1])}</a></div>`:""}</div>`+fo(i)],
toc:(p,i)=>["tx toc wine",`<h2>${t(p.name)}</h2><div class="bd">${P.map((q,j)=>["art","runway","beat"].includes(q.type)&&q.sec?`<a href="#p${j+1}" data-go="${j}"><b>${j+1}</b><span><strong>${secName(q)}</strong>${t(q.toc||q.h)}</span></a>`:"").join("")}</div>`+fo(i)],
palette:(p,i)=>["pal",`<div class="top">${tag(p)}<h2>${t(p.h)}</h2><p>${t(p.lead)}</p></div>${p.rows.map(r=>`<div class="row"><div style="background:${r[0]};color:${r[1]}">${t(r[2])}</div><div style="background:${r[1]};color:${r[0]}">${t(r[3])}</div></div>`).join("")}`+fo(i)],
/* «Мій ритм»: золота хвиля, що починається тишею, злітає і стихає */
beat:(p,i)=>["bt"+(p.video?" vb":""),`${p.video?im(p):""}<div class="tp">${tag(p)}<h2>${t(p.h)}</h2></div><div class="wv"><svg viewBox="0 0 400 200" preserveAspectRatio="none" aria-hidden="true">${[.3,.5,.72,1,-.3,-.5,-.72].map((k,n)=>`<path class="${k===1?"mn":"ec"}" style="animation-delay:${(-n*.45).toFixed(2)}s" d="${wave(k)}"/>`).join("")}<path class="lt1" pathLength="100" d="${wave(1)}"/></svg>${[[13,50],[37.5,27],[62.5,5],[87,50]].map(([x,y],n)=>`<svg class="st" style="left:${x}%;top:${y}%;animation-delay:${(-n*.7).toFixed(1)}s" viewBox="-10 -10 20 20" aria-hidden="true"><path d="M0-10L1.6-1.6L10 0L1.6 1.6L0 10L-1.6 1.6L-10 0L-1.6-1.6Z"/></svg>`).join("")}</div><div class="nm">${p.parts.map(x=>`<b>${t(x)}</b>`).join("")}</div><p>${t(p.lead)}</p>`+fo(i,1)],
ask:(p,i)=>{let n=p.n;return["tx ask "+p.tone,`${tag(p)}<div class="bd">${p.parts.map(([h,q])=>`<h3>${t(h)}</h3>${q.map(x=>`<div class="qu"><i>${n++}</i><span>${t(x)}</span></div>`).join("")}`).join("")}${p.pull?`<div class="pull">${t(p.pull)}</div>`:""}${p.link?`<div><a class="lk" draggable="false" href="${p.link[0]}?lang=${LG[L]}#zaiavka">${t(p.link[1])}</a></div>`:""}</div>`+fo(i)]},
breath:(p,i)=>["tx br"+(p.video?" vb":""),`${p.video?im(p):""}${tag(p)}<h2>${t(p.h)}</h2><div class="orb"><i></i><span>${t(p.inn)}</span><span>${t(p.out)}</span></div><p>${t(p.p)}</p><div class="note">${t(p.note)}</div>`+fo(i,1)],
back:p=>p.video?["bk vb",`${im(p)}${mast()}<svg width="0" height="0" style="position:absolute"><linearGradient id="bkg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6d2"/><stop offset=".38" stop-color="#f6cd6c"/><stop offset=".56" stop-color="#c98a22"/><stop offset=".8" stop-color="#f7d680"/><stop offset="1" stop-color="#d79c34"/></linearGradient></svg><div class="q">${t(p.line)}</div><div class="sm">${t(p.small).replace(/\n/g,"<br>")}</div>`]:["bk",`${mast()}<div class="q">${t(p.line)}</div><svg class="rh" viewBox="0 0 400 200" preserveAspectRatio="none"><g fill="none" stroke="#fff">${Array.from({length:9},(_,i)=>`<path vector-effect="non-scaling-stroke" stroke-width="${i===4?5:1.6}" opacity="${i===4?1:.5}" d="M0 100C50 100 60 ${100-(i-4)*24} 100 ${100-(i-4)*24}S150 100 200 100S250 ${100+(i-4)*24} 300 ${100+(i-4)*24}S350 100 400 100"/>`).join("")}</g></svg><div class="sm">${t(p.small).replace(/\n/g,"<br>")}</div><div class="gl"></div>`]};
let els=[];
const meas=document.createElement("div");meas.id="meas";document.body.append(meas);
function make(){meas.innerHTML="";els=P.map((p,i)=>{const e=document.createElement("section"),[c,h]=V[p.type](p,i);e.className=`pg ${c} ${i%2?"even":"odd"}`;e.innerHTML=h;meas.append(e);return e});fit()}
/* текст заповнює сторінку; слова ніколи не розриваються */
function fit(){for(const e of els){const home=e.parentNode;if(home!==meas)meas.append(e);
 for(const h of e.querySelectorAll("h1,h2")){h.style.fontSize="";let f=parseFloat(getComputedStyle(h).fontSize),n=0;while(h.scrollWidth>h.clientWidth+1&&n++<30)h.style.fontSize=(f*=.96)+"px"}
 const b=e.querySelector(".bd");if(b){let lo=.4,hi=e.classList.contains("toc")?1.05:1.12;const ok=f=>{b.style.setProperty("--fs",f);return b.scrollHeight<=b.clientHeight+1&&b.scrollWidth<=b.clientWidth+1};if(!ok(hi)){for(let i=0;i<8;i++){const m=(lo+hi)/2;ok(m)?lo=m:hi=m}ok(lo)}}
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
function show(){if(!sl){sl=document.createElement("div");sl.className="slot l";sr=document.createElement("div");sr.className="slot r";book.append(sl,sr)}
 put(sl,single?-1:cur-1);put(sr,cur);cam(cur);ui();alive();for(let i=cur-3;i<cur+5;i++)els[i]&&els[i].querySelectorAll("img").forEach(m=>m.decode&&m.decode().catch(()=>{}))}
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
function alive(){for(let i=Math.max(0,cur-3);i<Math.min(M,cur+4);i++)els[i].querySelectorAll("video.live").forEach(v=>v.preload="auto");for(const v of document.querySelectorAll("video.live")){v.muted=true;if(book.contains(v)&&!document.hidden){if(v.paused){const q=v.play();q&&q.catch(()=>{})}}else v.pause()}}
document.addEventListener("visibilitychange",alive);addEventListener("pointerdown",alive,true);
const clone=i=>{if(i<0||i>=M){const b=document.createElement("div");b.className="pg blank";return b}const c=els[i].cloneNode(true);still(els[i],c);c.querySelectorAll("img").forEach(m=>m.decoding="sync");return c};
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
function ui(){const w=(...a)=>a[L];$("#toc").innerHTML='<svg viewBox="0 0 24 24"><path d="M4 6h16M4 12h16M4 18h11"/></svg>';$("#toc").ariaLabel=w("Зміст","Contents","Sommaire");$("#snd").innerHTML=sound?S.on:S.off;$("#snd").ariaLabel=sound?w("Вимкнути звук","Turn sound off","Couper le son"):w("Увімкнути звук","Turn sound on","Activer le son");
 $("#pos").textContent=!hinted?w("Гортайте сторінки","Swipe the pages","Tournez les pages"):single?`${cur+1} / ${M}`:cur===0||cur>=M?`${cur?M:1} / ${M}`:`${cur}–${cur+1} / ${M}`;$("#prev").disabled=!can(false);$("#next").disabled=!can(true);$("#prev").ariaLabel=w("Назад","Back","Précédent");$("#next").ariaLabel=w("Далі","Next","Suivant");
 document.querySelectorAll(".lng button").forEach(b=>b.setAttribute("aria-pressed",b.dataset.l===LG[L]));root.lang=LG[L];document.title=L?"RYTM":"РИТМ";
 try{history.replaceState(null,"",cur?"#p"+(Math.min(cur,M-1)+1):location.pathname+location.search)}catch(e){}}
function hide(){if(!hinted){hinted=true;ui()}}
$("#toc").onclick=()=>jump(P.findIndex(p=>p.type==="toc"));$("#prev").onclick=()=>go(false);$("#next").onclick=()=>go(true);
$("#snd").onclick=()=>{sound=!sound;try{localStorage.setItem("almanakh-sound",sound?"on":"off")}catch(e){}rustle();ui()};
$(".lng").onclick=e=>{const b=e.target.closest("button");if(!b||busy)return;const n=LG.indexOf(b.dataset.l);if(n===L)return;L=n;try{localStorage.setItem("rytm-lang",LG[n])}catch(e){}back(sl);back(sr);make();show()};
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
