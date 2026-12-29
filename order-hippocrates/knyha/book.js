/* Книга-альманах кавалерів Ордена Гіппократа «Гранд Доктор»: аркуші, золотий обріз, звук гортання, адреса кожного розвороту */
window.__almBoot=function(){
const __S=new AbortController(), __ael=EventTarget.prototype.addEventListener;
EventTarget.prototype.addEventListener=function(t,f,o){o=(o==null||typeof o==="boolean")?{capture:!!o}:Object.assign({},o);if(!o.signal)o.signal=__S.signal;return __ael.call(this,t,f,o);};
try{
"use strict";
const B=window.BOOK, LANG=(window.LANG==="en")?"en":"uk", EN=LANG==="en", SITE=B.site;
const L=B.laureates.map(l=>EN&&l.en?Object.assign({},l,{name:l.en.name,lines:l.en.lines,country:l.en.country,date:l.en.date,roles:l.en.roles,reasons:l.en.reasons,city:"Kyiv"}):l);
const PFX=EN?"en/":"", ROOT=EN?(B.root_en||B.root+"en/"):B.root;
const $=(s,r=document)=>r.querySelector(s);
const GH=/github\.io$/.test(location.hostname);
const esc=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const nw=t=>esc(t).replace(/«[^«»]{1,42}»|“[^“”]{1,42}”/g,m=>`<span class="nw">${m}</span>`).replace(/[\p{L}\d’'ʼ.]+(?:[-‑–][\p{L}\d’'ʼ.]+)+/gu,m=>`<span class="nw">${m}</span>`);
const medal=`<span class="medal star"><img src="img/order-star.webp?v=2" alt=""></span>`;
const HU=`<span class="ln">Гіппократа «Гранд Доктор»</span>`, HE=`<span class="ln">of Hippocrates “Grand Doctor”</span>`;
const TX={
uk:{
 AWARD:`<span class="ln">Всесвітнього Ордена Золотої Зірки</span>${HU}`,
 ORDER:`<span class="ln">Всесвітній Орден Золотої Зірки</span>${HU}`,
 eyeb:l=>`${({m:"Кавалер",f:"Кавалерка",p:"Кавалери"})[l.g]} Ордена Гіппократа`, joint:"Спільне нагородження",
 meta:l=>`Рішення <span class="nw"><b>№ ${esc(l.no)}</b></span> · <span class="nw">${esc(l.date)}</span> · <span class="nw">м. ${esc(l.city)}</span>`,
 cap:l=>`${esc(l.date)} · м. ${esc(l.city)}`,
 EB:{cert:l=>`Диплом Ордена · № ${esc(l.no)}`, set:l=>`Орден і диплом · № ${esc(l.no)}`, photo:l=>"Вручення Ордена", star:l=>"Знак Ордена"},
 ALT:{cert:"Диплом кавалера Ордена Гіппократа", set:"Орден Гіппократа «Гранд Доктор», диплом і посвідчення", photo:"Вручення Ордена Гіппократа", star:"Всесвітній Орден Золотої Зірки Гіппократа «Гранд Доктор»"},
 zoom:"Збільшити зображення", reasonsH:"За що вручається Орден", ogm:n=>`Альманах кавалерів · сторінка ${n}`, more:l=>`Сторінка ${({m:"кавалера",f:"кавалерки",p:"кавалерів"})[l.g]} →`, lauUrl:l=>`${SITE}laureates/${l.page}/?lang=uk`,
 cover:`<div class="org"><span class="fit">ГО «Посольство культурної дипломатії»</span></div>`, big:"АЛЬМАНАХ", sub:"кавалерів", tom:"Том I · 2026",
 exl:`<span class="ln">Посольство</span><span class="ln">культурної дипломатії</span>`,
 title:`<div class="org"><span class="ln">Громадська організація</span><span class="ln">«Посольство культурної дипломатії»</span></div>
 <h2 class="serif"><span class="ln">Альманах</span><span class="ln">кавалерів</span></h2>`, tm:`<span class="ln">Том перший</span><span class="ln">Київ · 2026</span>`,
 prose:`<h3>Слово до альманаху</h3><i class="orn"></i>
 <p class="first">Ця книга є золотим літописом шани тим, хто тримає в руках найдорожчий скарб землі: людське життя. На її сторінках сяють імена лікарів, яких громадська організація <span class="nw">«Посольство культурної дипломатії»</span> удостоїла Всесвітнього Ордена Золотої Зірки Гіппократа <span class="nw">«Гранд Доктор»</span>.</p>
 <p>Понад дві тисячі років минуло відтоді, як Гіппократ, батько медицини, заповів лікареві мудрість, совість і милосердя. Його заповідь живе в кожному безсонному чергуванні, у кожній руці, простягнутій до хворого, у кожному подиху, повернутому людині.</p>
 <p>Кавалери Ордена є гордістю лікарської справи. Їхні знання осяяні добротою, їхня майстерність зігріта любов’ю до людини, а їхня праця дарує надію там, де вона щойно згасала.</p>
 <p>Схилімо голову перед величчю їхнього покликання. Нехай Золота Зірка Гіппократа сяє над ними, а кожна нова сторінка цієї книги відкриває світові ще одне славетне ім’я!</p>
 <div class="sign">Роман Каширін<small>Засновник ГО «Посольство культурної дипломатії»</small></div>`,
 toc:"Зміст", secs:[["Символіка Ордена",6],["Місія Ордена",7],["Девіз Ордена",8]], odeT:"Ода кавалерам",
 mh:`<span class="ln">Magnus Doctor</span>`, motto:`<span class="ln">«Великий лікар»</span>`,
 symH:"Символіка Ордена", sym:[
  ["Гіппократ","У серці Ордена сяє образ батька медицини: етичні засади лікарської справи, мудрість і відповідальність."],
  ["Magnus Doctor","«Великий лікар»: визнання найвищого професіоналізму та служіння людям, на якому тримається медицина."],
  ["Primum non nocere","«Передусім не зашкодь»: заповідь, що веде лікаря в кожному рішенні та кожній дії."],
  ["Золота Зірка","Вісім золотих променів із кристалами несуть світло знання до всіх країн. Рубінова емаль славить життя і серце, біла береже чистоту служіння."]],
 goalH:"Місія Ордена", goals:[
  ["Медична етика","Утвердження етичних норм у медичній практиці, навчання принципам гуманності та співчуття."],
  ["Міжнародна співпраця","Мережа фахівців охорони здоров’я для обміну досвідом, знаннями й найкращими практиками."],
  ["Дослідження та інновації","Підтримка наукових досліджень, нових методів лікування та медичних технологій."],
  ["Доступ до допомоги","Рівний доступ до медичної допомоги для всіх, особливо там, де ресурсів бракує."],
  ["Освіта та підготовка","Навчальні програми для медичних працівників, студентів-медиків і волонтерів."]],
 oathT:`<span class="ln">«Передусім не зашкодь»</span>`, oathP:"Принцип, що понад дві тисячі років лежить в основі лікарської справи. Він осяює кожну дію кавалерів і членів Ордена.",
 odeH:`<span class="ln">Ода</span><span class="ln">Кавалерам Гіппократа</span>`,
 ode:[["Сія над світом Зірка золота,","Вогонь рубіну в серці не згасає;","І мудрий Гіппократ крізь всі літа","Своїх синів на подвиг надихає."],["Коли глибока ніч стоїть стіною","І тане подих, мов свічі вогні,","Їх руки сходять ясною зорею","І повертають сонце в наші дні."],["Їх клятва не зашкодити священна,","Любов і мудрість їх веде свята;","Їх праця, мов молитва сокровенна,","Дарує людям весни і літа."],["Тож честь вам, лицарі добра і світла,","Чиї серця для ближнього горять!","Хай Зірка Гіппократа заповітна","Віками буде вам з небес сіять!"]],
 endb:`<span class="ln">Primum non nocere</span>`, ends:`<span class="ln">Орден Золотої Зірки</span><span class="ln">Гіппократа</span>`,
 backorg:`<span class="ln">Громадська організація</span><span class="ln">«Посольство культурної дипломатії»</span>`,
 docT:l=>(l?l.name+" — ":"")+"Альманах кавалерів Ордена Гіппократа «Гранд Доктор»",
 pos:{cover:"Обкладинка",backc:"Задня обкладинка",title:"Титул",s2:"Слово · Зміст",s3:"Символіка Ордена",s4:"Місія · Девіз",ode:"Ода кавалерам",page:(a,b)=>`Сторінка ${a} з ${b}`,spread:(a,b)=>`Розворот ${a} з ${b}`},
 musOn:"Вимкнути мелодію", musOff:"Увімкнути мелодію", sndOn:"Вимкнути звук", sndOff:"Увімкнути звук",
 shareT:l=>l?`${l.name} — ${({m:"кавалер",f:"кавалерка",p:"кавалери"})[l.g]} Всесвітнього Ордена Золотої Зірки Гіппократа «Гранд Доктор»`:"Альманах кавалерів Всесвітнього Ордена Золотої Зірки Гіппократа «Гранд Доктор»",
 copied:"Посилання на цей розворот скопійовано", linkP:"Посилання:", award:l=>`Нагорода: ${l.name}`
},
en:{
 AWARD:`<span class="ln">of the World Order of the Golden Star</span>${HE}`,
 ORDER:`<span class="ln">World Order of the Golden Star</span>${HE}`,
 eyeb:l=>l.g==="p"?"Holders of the Order of Hippocrates":"Holder of the Order of Hippocrates", joint:"Joint award",
 meta:l=>`Decision <span class="nw"><b>No. ${esc(l.no)}</b></span> · <span class="nw">${esc(l.date)}</span> · <span class="nw">${esc(l.city)}</span>`,
 cap:l=>`${esc(l.date)} · ${esc(l.city)}`,
 EB:{cert:l=>`Diploma of the Order · No. ${esc(l.no)}`, set:l=>`Order and diploma · No. ${esc(l.no)}`, photo:l=>"Presentation of the Order", star:l=>"Insignia of the Order"},
 ALT:{cert:"Diploma of a holder of the Order of Hippocrates", set:"Order of Hippocrates “Grand Doctor”, diploma and certificate", photo:"Presentation of the Order of Hippocrates", star:"World Order of the Golden Star of Hippocrates “Grand Doctor”"},
 zoom:"Enlarge image", reasonsH:"Grounds for the Order", ogm:n=>`Almanac of the Holders · page ${n}`, more:l=>l.g==="p"?"Holders’ page →":"Holder’s page →", lauUrl:l=>`${SITE}laureates/${l.page}/?lang=en`,
 cover:`<div class="org"><span class="ln">Public organization</span><span class="ln">“Embassy of Cultural Diplomacy”</span></div>`, big:"ALMANAC", sub:"of the Holders", tom:"Volume I · 2026",
 exl:`<span class="ln">Embassy of Cultural Diplomacy</span>`,
 title:`<div class="org"><span class="ln">Public organization</span><span class="ln">“Embassy of Cultural Diplomacy”</span></div>
 <h2 class="serif"><span class="ln">Almanac</span><span class="ln">of the Holders</span></h2>`, tm:`<span class="ln">Volume One</span><span class="ln">Kyiv · 2026</span>`,
 prose:`<h3>Foreword</h3><i class="orn"></i>
 <p class="first">This book is a golden chronicle of honour to those who hold in their hands the most precious treasure on earth: human life. Its pages shine with the names of physicians whom the Public organization <span class="nw">“Embassy of Cultural Diplomacy”</span> has deemed worthy of the World Order of the Golden Star of Hippocrates <span class="nw">“Grand Doctor”</span>.</p>
 <p>More than two thousand years have passed since Hippocrates, the father of medicine, bequeathed to the physician wisdom, conscience and mercy. His precept lives in every sleepless vigil, in every hand held out to the sick, in every breath given back to a human being.</p>
 <p>The holders of the Order are the pride of the healing art. Their knowledge is lit by kindness, their mastery is warmed by love for humankind, and their labour brings hope where it was fading a moment before.</p>
 <p>Let us bow our heads before the greatness of their calling. May the Golden Star of Hippocrates shine above them, and may every new page of this book reveal one more glorious name to the world!</p>
 <div class="sign">Roman Kashyrin<small>Founder of the Public organization <span class="nw">“Embassy of Cultural Diplomacy”</span></small></div>`,
 toc:"Contents", secs:[["Symbolism of the Order",6],["Mission of the Order",7],["Motto of the Order",8]], odeT:"Ode to the Holders",
 mh:`<span class="ln">Magnus Doctor</span>`, motto:`<span class="ln">“Great Physician”</span>`,
 symH:"Symbolism of the Order", sym:[
  ["Hippocrates","At the heart of the Order shines the father of medicine: the ethical foundations of healing, wisdom and responsibility."],
  ["Magnus Doctor","“Great Physician”: recognition of the highest professionalism and of the service to people on which medicine rests."],
  ["Primum non nocere","“First, do no harm”: the precept that guides a physician in every decision and every deed."],
  ["The Golden Star","Eight golden rays set with crystals carry the light of knowledge to every country. Ruby enamel honours life and the heart, white guards the purity of service."]],
 goalH:"Mission of the Order", goals:[
  ["Medical ethics","Upholding ethical standards in medical practice, teaching humanity and compassion."],
  ["International cooperation","A network of healthcare professionals sharing experience, knowledge and best practice."],
  ["Research and innovation","Supporting research, new methods of treatment and medical technologies."],
  ["Access to care","Equal access to medical care for all, especially where resources are scarce."],
  ["Education and training","Learning programmes for healthcare workers, medical students and volunteers."]],
 oathT:`<span class="ln">“First, do no harm”</span>`, oathP:"A principle that has underpinned medicine for more than two thousand years. It illumines every deed of the holders and members of the Order.",
 odeH:`<span class="ln">Ode</span><span class="ln">to the Holders of the Order</span>`,
 ode:[["Above the world the Golden Star is burning,","Its ruby heart aflame with sacred light;","And Hippocrates, through ages still returning,","Inspires his sons to labour through the night."],["When darkness stands unyielding at the door","And breath grows faint as candles in the air,","The dawn comes rising, radiant once more,","From healing hands, from wisdom and from care."],["To do no harm: this holy oath they cherish,","With love and knowledge as their sword and shield;","Through them no flame of hope is left to perish,","And to their skill the deepest sorrows yield."],["So honour, knights of mercy, to your calling,","Whose hearts for others burn both near and far!","Through all the years, on you forever falling,","Shine down the light of the immortal Star!"]],
 endb:`<span class="ln">Primum non nocere</span>`, ends:`<span class="ln">Order of the Golden Star</span><span class="ln">of Hippocrates</span>`,
 backorg:`<span class="ln">Public organization</span><span class="ln">“Embassy of Cultural Diplomacy”</span>`,
 docT:l=>(l?l.name+" — ":"")+"Almanac of the Holders of the Order of Hippocrates “Grand Doctor”",
 pos:{cover:"Cover",backc:"Back cover",title:"Title page",s2:"Foreword · Contents",s3:"Symbolism of the Order",s4:"Mission · Motto",ode:"Ode to the Holders",page:(a,b)=>`Page ${a} of ${b}`,spread:(a,b)=>`Spread ${a} of ${b}`},
 musOn:"Turn melody off", musOff:"Turn melody on", sndOn:"Turn sound off", sndOff:"Turn sound on",
 shareT:l=>l?`${l.name} — ${l.g==="p"?"holders":"holder"} of the World Order of the Golden Star of Hippocrates “Grand Doctor”`:"Almanac of the Holders of the World Order of the Golden Star of Hippocrates “Grand Doctor”",
 copied:"Link to this spread copied", linkP:"Link:", award:l=>`Award: ${l.name}`
}}[LANG];
const AWARD=TX.AWARD, ORDER=TX.ORDER;
const FIRST_L=9; // перша ліва сторінка кавалера
const lauLeft=i=>FIRST_L+2*i;
const fullName=l=>l.name;
const metaLine=l=> l.no ? TX.meta(l) : "";
const capLine=l=> l.date? TX.cap(l) : "";
const EB=TX.EB, ALT=TX.ALT;

/* ---------- сторінки ---------- */
const P=[];
P.push({cls:"cover front",html:`<i class="spine"></i><div class="cf"></div><i class="corner tl"></i><i class="corner tr"></i><i class="corner bl"></i><i class="corner br"></i>
 <div class="cv">${TX.cover}<div class="nest">${medal}</div>
 <h1 class="goldt"><span class="big fit">${TX.big}</span><span class="sub">${TX.sub}</span></h1>
 <div class="award goldt">${AWARD}</div><div class="tom">${TX.tom}</div></div>`});
P.push({cls:"endp back",html:`<div class="ex">${medal}<b>Ex libris</b><small>${TX.exl}</small></div>`});
P.push({cls:"paper front",html:`<div class="pg title"><i class="frame"></i>${medal}
 ${TX.title}<div class="aw">${AWARD}</div>
 <div class="tm">${TX.tm}</div></div>`});
P.push({cls:"paper back",html:`<div class="pg prose"><i class="frame"></i>${TX.prose}
 </div>`});
const tocLi=(l,i)=>`<li><a href="${PFX}${l.slug}/" data-go="${l.slug}"><span class="nm fit">${esc(fullName(l))}</span><span class="dots"></span><span class="n">${lauLeft(i)}</span></a></li>`;
const secLi=([t,n])=>`<li><a href="#spread-${Math.floor((n+1)/2)+1}" data-pg="${n}"><span class="nm fit">${t}</span><span class="dots"></span><span class="n">${n}</span></a></li>`;
const hp=(cls,n,h)=>P.push({cls:"paper "+(n%2?"back":"front"),html:`<div class="pg ${cls}"><i class="frame"></i>${h}<div class="folio">${n}</div></div>`});
hp("toc short",4,`<h3>${TX.toc}</h3><i class="orn"></i><ol>${TX.secs.map(secLi).join("")}${L.map(tocLi).join("")}${secLi([TX.odeT,lauLeft(L.length)])}</ol>${medal}`);
hp("title motto",5,`${medal}<div class="aw">${ORDER}</div><h2 class="serif mh">${TX.mh}</h2><div class="tm">${TX.motto}</div>`);
hp("hp",6,`<h3>${TX.symH}</h3><i class="orn"></i><ul class="hp-l">${TX.sym.map(([h,p])=>`<li><b>${h}</b><span>${nw(p)}</span></li>`).join("")}</ul>`);
hp("hp",7,`<h3>${TX.goalH}</h3><i class="orn"></i><ul class="hp-l go">${TX.goals.map(([h,p])=>`<li><b>${h}</b><span>${p}</span></li>`).join("")}</ul>`);
hp("title motto",8,`${medal}<h2 class="serif mh">Primum non nocere</h2><div class="tm">${TX.oathT}</div><p class="hp-w">${TX.oathP}</p>`);
L.forEach((l,i)=>{
  const n=lauLeft(i), cap=capLine(l), wide=l.w/l.h>=1.2;
  const ebt=l.ebt&&l.ebt[LANG], gal=window.KGAL?KGAL.strip(l):"";
  const pic=`<button type="button" data-zoom="${i}" aria-label="${TX.zoom}"${wide?"":` style="aspect-ratio:${l.w}/${l.h};--ar:${(l.w/l.h).toFixed(4)}"`}><img data-src="${l.img}" alt="${esc(ebt||ALT[l.kind])}: ${esc(fullName(l))}"><span class="zoom">⤢</span></button>`;
  const body = wide
    ? `<div class="pic hz">${pic}</div><div class="sig">${medal}<div class="on">${ORDER}</div></div>`
    : `<div class="pic vt ${l.kind}">${pic}</div>`;
  P.push({cls:"paper back",slug:l.slug,html:`<div class="pg dip ${l.kind}${gal?" hasgal":""}"><i class="frame"></i><div class="eb">${ebt?esc(ebt):EB[l.kind](l)}</div>
   ${body}${gal}${cap?`<div class="cap">${cap}</div>`:""}<div class="folio">${n}</div></div>`});
  const ml=metaLine(l);
  P.push({cls:"paper front",slug:l.slug,html:`<div class="pg lau ${l.g}"><i class="frame"></i>${medal}
   <div class="eb"><span class="ln">${TX.eyeb(l)}</span>${l.joint?`<span class="ln joint">${TX.joint}</span>`:""}</div>
   <h2><span class="ln fit">${esc(l.lines[0])}</span>${l.lines[1]?`<span class="ln fit">${esc(l.lines[1])}</span>`:""}</h2><div class="ctry">${l.country.split("|").map(x=>`<span class="ln">${esc(x)}</span>`).join("")}</div><i class="orn"></i><div class="og-meta">${TX.ogm(n+1)}</div>
   <div class="body"><ul class="roles">${l.roles.map(r=>`<li>${nw(r)}</li>`).join("")}</ul>
   <h4>${TX.reasonsH}</h4><ol class="reasons">${l.reasons.map(r=>`<li>${nw(r)}</li>`).join("")}</ol>
   ${ml?`<div class="meta">${ml}</div>`:`<div class="meta empty"></div>`}
   <div><a class="more" href="${TX.lauUrl(l)}" target="_blank" rel="noopener">${TX.more(l)}</a></div></div>
   <div class="folio">${n+1}</div></div>`});
});
P.push({cls:"paper back",html:`<div class="pg fin ode"><i class="frame"></i>${medal}<h3>${TX.odeH}</h3><i class="orn"></i>
 <div class="poem">${TX.ode.map(st=>`<div class="st">${st.map(x=>`<span class="ln">${x}</span>`).join("")}</div>`).join("")}</div><div class="folio">${P.length}</div></div>`});
P.push({cls:"endp front",html:`<div class="ex">${medal}<b>${TX.endb}</b><small>${TX.ends}</small></div>`});
P.push({cls:"cover back",html:`<i class="spine"></i><div class="cf"></div><div class="bcv">${medal}<b class="goldt">${ORDER}</b><small>${TX.backorg}</small></div>`});
if(P.length%2) throw new Error("непарна кількість сторінок");
const M=P.length, NL=M/2;

/* ================== 3D-ГОРТАННЯ ==================
   Закрита книга лежить під кутом; тверда обкладинка відкривається довкола корінця й показує свою товщину;
   кожен аркуш піднімається від краю, вигинається (три сегменти) і перевертається на 180°, по ньому біжить
   тінь, а на сторінку під ним падає тінь. Тягнути можна пальцем або мишею: аркуш іде за рукою. */
const stage=$(".stage"), vp=$(".viewport"), book=$(".book");
const BASE=new URL("./",document.baseURI).href;          // адреса цієї книги (knyha-3d/)
let single=false, pw=0, ph=0, dead=false;
__S.signal.addEventListener("abort",()=>{dead=true;});
let sheets=[], NS=0, k=0;          // k — скільки аркушів перегорнуто
let blockL,blockR,boardL,boardR,ribbon,uwL,uwR,shL,shR;
const maxK=()=>single? M-1 : NL;
/* канонічна сторінка (0..M-1) ⇄ стан */
const pageOfK=kk=> single? kk : (kk===0?0:(kk===NL?M-1:2*kk-1));
const kOfPage=p=> single? Math.max(0,Math.min(M-1,p)) : Math.ceil(Math.max(0,Math.min(M-1,p))/2);
const spreadNo=()=> (single? Math.ceil(k/2) : k)+1;
const curS=()=> single? Math.ceil(k/2) : k;

function build(){
  sheets.forEach(s=>s.remove());
  book.innerHTML=`<div class="board l"></div><div class="board r"></div><div class="block l"><div class="gilt"></div><div class="base"></div></div><div class="block r"><div class="gilt"></div><div class="base"></div></div><div class="ribbon"></div><div class="uw l"><i></i></div><div class="uw r"><i></i></div>`;
  sheets=[];
  if(!single){
    for(let i=0;i<NL;i++){
      const lf=document.createElement("div");lf.className="leaf";lf.dataset.i=i;
      const f=P[2*i],b=P[2*i+1];
      lf.innerHTML=`<div class="face ${f.cls}">${f.html}</div><div class="face ${b.cls}">${b.html}</div>`;
      book.appendChild(lf);sheets.push(lf);
    }
  }else{
    for(let i=0;i<M;i++){
      const lf=document.createElement("div");lf.className="leaf";lf.dataset.i=i;
      const f=P[i], cls=f.cls.replace(/\bback\b/,"front sgl"), bk=i===0?"cover back inner":"paper back blank";
      lf.innerHTML=`<div class="face ${cls}">${f.html}</div><div class="face ${bk}"></div>`;
      book.appendChild(lf);sheets.push(lf);
    }
  }
  NS=sheets.length;
  blockL=$(".block.l",book);blockR=$(".block.r",book);boardL=$(".board.l",book);boardR=$(".board.r",book);ribbon=$(".ribbon",book);
  uwL=$(".uw.l",book);uwR=$(".uw.r",book);shL=uwL.firstChild;shR=uwR.firstChild;
}
const zFor=(i,f)=> f? i+1 : NS-i;
function applyStatic(){
  sheets.forEach((lf,i)=>{const f=i<k;lf.classList.toggle("flipped",f);lf.style.zIndex=zFor(i,f);});
  visFor(k);
}
function visFor(kk,extra){
  const lo=single? kk : kk-1, hi=kk;
  sheets.forEach((lf,i)=>{lf.style.visibility=((i>=lo&&i<=hi)||(extra&&extra.has(i)))&&!lf._hide?"":"hidden";});
}
function blocks(){
  const T=Math.max(4,pw*(single&&!document.body.classList.contains("og")?.025:.04)), last=maxK();
  if(single){
    book.style.setProperty("--tr",(T*(last-k)/last+1)+"px");
    blockR.style.opacity=k<last?1:0; boardR.style.opacity=1; boardL.style.opacity=0; blockL.style.opacity=0; ribbon.style.opacity=1;
  }else{
    book.style.setProperty("--tr",(T*(NL-k)/NL+1)+"px");
    book.style.setProperty("--tl",(T*k/NL+1)+"px");
    blockL.style.opacity=k>0?1:0; blockR.style.opacity=k<NL?1:0;
    boardL.style.opacity=k>0?1:0; boardR.style.opacity=k<NL?1:0;
    ribbon.style.opacity=k<NL?1:0;
  }
}
function camera(kk,instant){
  let x=0;
  if(!single){ if(kk===0) x=-pw/2; else if(kk===NL) x=pw/2; }
  if(instant){book.style.transition="none";vp.style.transition="none";}
  book.style.transform=`translateX(${x}px)`;
  document.body.classList.toggle("tilt",kk===0);
  document.body.classList.toggle("closed",kk===0||(!single&&kk===NL));
  if(instant){void book.offsetWidth;book.style.transition="";vp.style.transition="";}
}
function layout(){
  const og=document.body.classList.contains("og"), W=innerWidth,H=innerHeight, cl=document.body.classList;
  /* книга — якомога більша. Широкий екран: кнопки стають обабіч книги (body.sides), і вона займає всю висоту; інакше — вузькі смуги згори й знизу */
  let top=og?14:56, bot=og?14:58, sides=false, icon=false;
  const avH=H-top-bot-(og?6:4), avW=W-(og?40:24), SIDE=104;
  const was=single, cp=pageOfK(k);
  single = W < H*0.95;
  document.body.classList.toggle("single",single);
  if(!og&&single){
    ph=Math.min(avH,(W-10)/1.035*1.414);
    if(W<=640&&$(".bar a.embl")){ if(H-bot-102>=ph) top=102; else icon=true; }
  }else if(!og){
    const a=Math.min(avH,(W-12)/2.08*1.414), b=Math.min(H-26,(W-2*SIDE)/2*1.414);
    sides=b>a; ph=sides?b:a; if(sides) top=bot=0;
  }else if(single){ph=Math.min(avH-26,(avW-28)*1.414);}
  else{ph=Math.min(avH*.94,(avW/2)*1.414*.96,1100);}
  pw=ph/1.414; pw=Math.floor(pw);ph=Math.floor(pw*1.414);
  document.documentElement.style.setProperty("--u",(pw/100)+"px");
  const side=(W-2*pw)/2;
  cl.toggle("sides",sides); cl.toggle("narrow",sides&&side<212); cl.toggle("slim",sides&&side-pw*.05<94); cl.toggle("emb-ico",icon);
  document.documentElement.style.setProperty("--side",Math.floor(Math.min(side-pw*.05,260))+"px");
  vp.style.marginLeft=!og&&single?-Math.round(pw*.025)+"px":"";
  book.style.width=(single?pw:2*pw)+"px";book.style.height=ph+"px";
  vp.style.width=(single?pw:2*pw)+"px";vp.style.height=ph+"px";
  vp.style.marginTop=(top-bot)+"px";
  book.style.setProperty("--rib",Math.round(ph*.08)+"px");
  if(!sheets.length||was!==single){ cancelTurns(); build(); k=kOfPage(cp); applyStatic(); loadNear(); if(window.__fxRun) setTimeout(window.__fxRun,0); }
  fitAll(); blocks(); camera(k,true); ui();
  const nv=$(".nav"); if(nv&&!og){ const gap=(sides?H-4:nv.getBoundingClientRect().top+14)-vp.getBoundingClientRect().bottom; book.style.setProperty("--rib",Math.max(0,Math.min(Math.round(ph*.08),Math.floor(gap)))+"px"); }
}

/* ---------- вміщення тексту без переносів ---------- */
function fitLine(el){
  el.style.fontSize="";
  const par=el.parentElement, avail=par.clientWidth - (parseFloat(getComputedStyle(par).paddingLeft)+parseFloat(getComputedStyle(par).paddingRight));
  const w=el.scrollWidth;
  if(w>avail&&avail>0){let fs=parseFloat(getComputedStyle(el).fontSize)*avail/w*.985;el.style.fontSize=fs+"px";let n=0;while(el.scrollWidth>Math.min(avail,el.clientWidth||avail)&&n++<40){fs*=.985;el.style.fontSize=fs+"px";}}
}
function fitToc(a){
  const nm=a.querySelector(".nm"); nm.style.fontSize="";
  const n=a.querySelector(".n"), avail=a.clientWidth-n.offsetWidth-pw*.06;
  if(nm.scrollWidth>avail){const fs=parseFloat(getComputedStyle(nm).fontSize);nm.style.fontSize=(fs*avail/nm.scrollWidth)+"px";}
}
function fitAll(){
  book.querySelectorAll(".lau,.prose,.ode").forEach(pg=>{
    pg.classList.remove("scroll");pg.style.setProperty("--fs",1);
    const body=pg.querySelector(".body")||pg;
    const poem=pg.querySelector(".poem"), fo=pg.querySelector(".folio");
    const over=()=>poem? poem.offsetTop+poem.offsetHeight > fo.offsetTop-pw*.02 : body===pg? pg.scrollHeight>pg.clientHeight+1 : body.scrollHeight>body.clientHeight+1;
    let f=1; const mn=.56; while(over()&&f>mn){f-=.01;pg.style.setProperty("--fs",f.toFixed(2));}
    if(over()) pg.classList.add("scroll");
  });
  book.querySelectorAll(".ln,.fit").forEach(el=>{ if(!el.closest(".toc")) fitLine(el); });
  book.querySelectorAll(".toc li a").forEach(fitToc);
}
/* сторінки, приховані visibility, не мають розмірів — під час вміщення тимчасово показуємо всі */
const _fitAll=fitAll;
fitAll=function(){ sheets.forEach(s=>s.classList.add("measure")); _fitAll(); sheets.forEach(s=>s.classList.remove("measure")); };

/* ---------- звук: шелест сторінки й глухий удар твердої обкладинки (синтез, без файлів) ---------- */
let ac=null, soundOn=true; const SND=window.__almSnd;
try{ soundOn = localStorage.getItem("almanakh-sound")!=="off"; }catch(e){}
function ctx(){ if(!ac){ try{ac=new (window.AudioContext||window.webkitAudioContext)();}catch(e){} } if(ac&&ac.state==="suspended") ac.resume(); return ac; }
function noiseBuf(a,dur,shape){const sr=a.sampleRate,n=Math.floor(sr*dur),buf=a.createBuffer(1,n,sr),d=buf.getChannelData(0);let c=0;for(let i=0;i<n;i++){c=c*.6+(Math.random()*2-1)*.4;d[i]=((Math.random()*2-1)*.55+c*.6)*shape(i/n);}return buf;}
function flipSound(kind){
  if(!soundOn) return; const a=ctx(); if(!a) return; const t0=a.currentTime+.01;
  if(kind==="cover"){
    /* тверда палітурка: глухий скрип шкіри, потім м'який удар дошки */
    const src=a.createBufferSource(); src.buffer=noiseBuf(a,.75,t=>t<.1?t/.1:Math.pow(1-(t-.1)/.9,2.2));
    const lp=a.createBiquadFilter(); lp.type="lowpass"; lp.frequency.setValueAtTime(1500,t0); lp.frequency.exponentialRampToValueAtTime(380,t0+.75);
    const hp=a.createBiquadFilter(); hp.type="highpass"; hp.frequency.value=90;
    const g=a.createGain(); g.gain.value=.22; src.connect(hp);hp.connect(lp);lp.connect(g);g.connect(a.destination);src.start(t0);
    const o=a.createOscillator(), og=a.createGain(); o.type="sine";
    o.frequency.setValueAtTime(110,t0+.62); o.frequency.exponentialRampToValueAtTime(48,t0+.9);
    og.gain.setValueAtTime(0,t0); og.gain.setValueAtTime(0,t0+.6); og.gain.linearRampToValueAtTime(.34,t0+.63); og.gain.exponentialRampToValueAtTime(.001,t0+1.05);
    o.connect(og);og.connect(a.destination);o.start(t0);o.stop(t0+1.1);
    const s2=a.createBufferSource(); s2.buffer=noiseBuf(a,.12,t=>Math.pow(1-t,3));
    const l2=a.createBiquadFilter(); l2.type="lowpass"; l2.frequency.value=600; const g2=a.createGain(); g2.gain.value=.3;
    s2.connect(l2);l2.connect(g2);g2.connect(a.destination);s2.start(t0+.62);
    return;
  }
  /* папір: записаний шелест (три варіанти по черзі); поки файли не завантажились — синтез нижче */
  if(SND&&SND.page()) return;
  const dur=.5+Math.random()*.18, pos=[];for(let j=0;j<7+Math.floor(Math.random()*5);j++)pos.push(Math.random()*.85);
  const src=a.createBufferSource(); src.buffer=noiseBuf(a,dur,t=>{let e=t<.12?t/.12:Math.pow(1-(t-.12)/.88,1.5);e*=.5+.5*Math.sin(Math.PI*Math.min(1,t*1.1));let b=0;for(const p of pos){const q=(t-p)*55;if(q>0&&q<6)b+=Math.exp(-q)*.9;}return e*(.5+b);});
  const hp=a.createBiquadFilter(); hp.type="highpass"; hp.frequency.value=520;
  const lp=a.createBiquadFilter(); lp.type="lowpass"; lp.Q.value=.7; lp.frequency.setValueAtTime(5600+Math.random()*1500,t0); lp.frequency.exponentialRampToValueAtTime(1800,t0+dur);
  const g=a.createGain(); g.gain.value=.17; src.connect(hp);hp.connect(lp);lp.connect(g);g.connect(a.destination);src.start(t0);
  const th=a.createOscillator(), tg=a.createGain(); th.type="sine"; th.frequency.setValueAtTime(150,t0+dur*.8); th.frequency.exponentialRampToValueAtTime(60,t0+dur);
  tg.gain.setValueAtTime(0,t0); tg.gain.setValueAtTime(0,t0+dur*.8); tg.gain.linearRampToValueAtTime(.05,t0+dur*.82); tg.gain.exponentialRampToValueAtTime(.001,t0+dur+.12);
  th.connect(tg);tg.connect(a.destination);th.start(t0);th.stop(t0+dur+.15);
}
/* мелодія: лише коли відкривається передня обкладинка; коли книгу закривають — згасає */
function coverMusic(fromK,fwd){ if(!SND) return; if(fwd&&fromK===0){ if(soundOn) SND.play(); } else if(!fwd&&fromK===1) SND.stop(1.2); }
const unlock=()=>{ if(soundOn){ ctx(); SND&&SND.unlock(); } };
addEventListener("pointerdown",unlock,true); addEventListener("keydown",unlock,true);

/* ---------- аркуш, що гортається: сегменти з копіями обох сторін ---------- */
const isCover=i=> single? i===0 : (i===0||i===NL-1);
function makeTurner(i){
  const lf=sheets[i], fF=lf.children[0], fB=lf.children[1], hard=isCover(i);
  lf.querySelectorAll("img[data-src]").forEach(im=>{im.src=im.dataset.src;im.removeAttribute("data-src");});
  const T=document.createElement("div"); T.className="turner"+(hard?" hard":"");
  const th=Math.max(3,pw*.022); T.style.setProperty("--th",th+"px");
  const cuts=hard?[0,1]:[0,.5,.8,1], segs=[];
  let parent=T, prevW=0;
  for(let j=0;j<cuts.length-1;j++){
    const a=cuts[j], b=cuts[j+1], w=(b-a)*pw, last=j===cuts.length-2;
    const sg=document.createElement("div"); sg.className="seg";
    sg.style.width=w+"px"; sg.style.left=(j===0?0:prevW)+"px";
    const cw=w+(last?0:1.5);
    const mk=(face,cls,off)=>{const c=document.createElement("div");c.className="sf "+cls;c.style.width=cw+"px";
      const cl=face.cloneNode(true);cl.style.width=pw+"px";cl.style.left=off+"px";c.appendChild(cl);
      const sh=document.createElement("i");sh.className="sh";c.appendChild(sh);sg.appendChild(c);return sh;};
    const shF=mk(fF,"f",-a*pw), shB=mk(fB,"b",-(1-b)*pw-(cw-w));
    if(hard){const e=document.createElement("div");e.className="edge";sg.appendChild(e);const e2=document.createElement("div");e2.className="edge top";sg.appendChild(e2);const e3=document.createElement("div");e3.className="edge bot";sg.appendChild(e3);}
    parent.appendChild(sg); segs.push({el:sg,shF,shB}); parent=sg; prevW=w;
  }
  book.appendChild(T);
  lf._hide=true; lf.style.visibility="hidden";
  return {T,segs,i,hard};
}
/* кут і вигин: θ — поворот біля корінця; b — наскільки край випереджає (+) або відстає (−) */
function pose(tn,th,b){
  const s=tn.segs; let acc=0;
  s.forEach((sg,j)=>{
    const rel = j===0? th : b*(j===1? 30 : 26);
    sg.el.style.transform=`rotateY(${-rel}deg)`;
    acc+=rel; const ang=Math.max(0,Math.min(180,acc)), r=ang*Math.PI/180;
    /* світло зліва-згори: лицева сторона темнішає, коли аркуш стає на ребро, зворотна — навпаки */
    const fOp=.08+.5*Math.sin(r)*(ang<90?1:.6) + (j>0?Math.abs(b)*.18:0);
    const bOp=.08+.5*Math.sin(r)*(ang>90?1:.6) + (j>0?Math.abs(b)*.18:0);
    sg.shF.style.opacity=fOp.toFixed(3); sg.shB.style.opacity=bOp.toFixed(3);
    sg.shF.style.setProperty("--g",(ang/180*100).toFixed(1)+"%"); sg.shB.style.setProperty("--g",(100-ang/180*100).toFixed(1)+"%");
  });
  /* тінь на сторінці під аркушем: рахуємо, де в перспективі опинився край аркуша */
  const cuts=tn.hard?[1]:[.5,.3,.2]; let x=0,z=0,a2=0;
  s.forEach((sg,j)=>{ a2+= j===0? th : b*(j===1?30:26); const r=a2*Math.PI/180; x+=cuts[j]*pw*Math.cos(r); z+=cuts[j]*pw*Math.sin(r); });
  const D=single? pw*4.2 : pw*5.6, ox=single? pw*.3 : 0, px=ox+(x-ox)*D/Math.max(D*.2,D-Math.max(0,z));
  const sn=Math.sin(th*Math.PI/180), op=(.8*Math.min(1,sn*1.6)).toFixed(3), w=(pw*(.05+.32*sn))+"px";
  if(px>=0){
    shR.style.left=Math.max(0,px-pw*.012)+"px"; shR.style.width=w; shR.style.opacity=op; shR.className="r"; shL.style.opacity=0;
  }else{
    shL.style.left=""; shL.style.right=Math.max(0,-px-pw*.012)+"px"; shL.style.width=w; shL.style.opacity=op; shL.className="l"; shR.style.opacity=0;
  }
}
const ease=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
const easeOut=t=>1-Math.pow(1-t,3);
const leadOf=pr=>Math.sin(Math.PI*pr)*(.85-pr);
let anims=[];
function cancelTurns(){ anims.forEach(a=>a.cancel()); anims=[]; book.querySelectorAll(".turner").forEach(t=>t.remove()); sheets.forEach(s=>{s._hide=false;}); busy=false; }
function run(tn,from,to,dur,fwd,ez,bend0){
  return new Promise(res=>{
    const t0=performance.now(); let stop=false;
    const h={cancel(){stop=true;res(false);}}; anims.push(h);
    (function fr(now){
      if(stop||dead) return;
      const p=Math.min(1,(now-t0)/dur), e=(ez||ease)(p), th=from+(to-from)*e;
      const pr=fwd? th/180 : 1-th/180;
      const b= tn.hard?0 : (bend0!=null? bend0*(1-e)+leadOf(pr)*e*.6 : leadOf(pr))*(fwd?1:-1);
      pose(tn,th,b);
      if(p<1) requestAnimationFrame(fr); else {anims=anims.filter(x=>x!==h);res(true);}
    })(t0);
  });
}
function underFlags(fromK,fwd){
  if(single){ uwL.style.display="none"; uwR.style.display=""; return; }
  const lHas= fwd? fromK>0 : fromK-1>0, rHas= fwd? fromK+1<NL : fromK<NL;
  uwL.style.display=lHas?"":"none"; uwR.style.display=rHas?"":"none";
}
function prepTurn(fwd){
  const i= fwd? k : k-1;
  const extra=new Set(); if(fwd){extra.add(k+1);} else {extra.add(k-2);}
  sheets.forEach((lf,j)=>{ if(j===i) return; });
  underFlags(k,fwd);
  const tn=makeTurner(i);
  visFor(k,extra);
  shL.style.opacity=0; shR.style.opacity=0;
  return tn;
}
function finishTurn(tn,nk){
  k=nk; const lf=sheets[tn.i]; lf._hide=false;
  applyStatic(); tn.T.remove(); shL.style.opacity=0; shR.style.opacity=0;
  blocks(); loadNear(); afterMove();
}
let busy=false, target=null;
async function step(fwd,fast){
  const nk=k+(fwd?1:-1); if(nk<0||nk>maxK()) return false;
  busy=true;
  const tn=prepTurn(fwd);
  camera(nk); flipSound(tn.hard?"cover":"page"); coverMusic(k,fwd);
  const dur=(tn.hard?1150:1000)*(fast?.62:1);
  const ok=await run(tn,fwd?0:180,fwd?180:0,dur,fwd);
  if(!ok||dead) return false;
  finishTurn(tn,nk); busy=false; return true;
}
async function pump(){
  if(busy||target==null) return;
  while(target!=null&&target!==k&&!dead){
    const d=target-k, fwd=d>0;
    if(Math.abs(d)>2){ /* далекий перехід: швидко до передостаннього, далі видимий поворот */
      k=target-(fwd?1:-1); applyStatic(); blocks(); camera(k,true); loadNear();
      vp.classList.remove("pgin"); void vp.offsetWidth; vp.classList.add("pgin");
    }
    const ok=await step(fwd,Math.abs(target-k)>1); if(!ok) break;
  }
  target=null; ui();
}
function goK(nk){ target=Math.max(0,Math.min(maxK(),nk)); pump(); hideHint(); }
function next(){ if(busy){ if(target!=null) target=Math.min(maxK(),target+1); return;} goK(k+1); }
function prev(){ if(busy){ if(target!=null) target=Math.max(0,target-1); return;} goK(k-1); }
function goPage(p){ goK(kOfPage(p)); }
function goSlug(slug){ const i=L.findIndex(l=>l.slug===slug); if(i>=0) goPage(lauLeft(i)); }

/* ---------- адреса розвороту: #spread-N ---------- */
function currentSlug(){
  if(single){ const p=P[k]; return p&&p.slug||null; }
  const l=P[2*k-1], r=P[2*k]; return (l&&l.slug)||(r&&r.slug)||null;
}
const langQ=()=> EN?"?lang=en":"";
/* адреса: розворот кавалера — його сторінка knyha/<slug>/ (своє прев'ю в месенджерах), інші — knyha/#spread-N */
function spreadUrl(){ const sl=currentSlug(); return sl? (GH?ROOT:BASE+PFX)+sl+"/" : BASE+langQ()+(spreadNo()>1?"#spread-"+spreadNo():""); }
function afterMove(){
  const sl=currentSlug();
  const url= sl? BASE+sl+"/"+langQ() : BASE+langQ()+(spreadNo()>1?"#spread-"+spreadNo():"");
  try{ if(!/[?&]og\b/.test(location.search)) history.replaceState(null,"",url); }catch(e){}
  const l=sl&&L.find(x=>x.slug===sl);
  document.title = TX.docT(l);
  ui(); hideHint();
}

/* ---------- інтерфейс ---------- */
const posEl=$(".pos"), bPrev=$("#prev"), bNext=$("#next");
function ui(){
  if(!posEl) return;
  const sl=currentSlug(), l=sl&&L.find(x=>x.slug===sl), s=curS();
  let label; const Q=TX.pos;
  if(single?k===0:s===0) label=Q.cover; else if(single?k===M-1:s===NL) label=Q.backc;
  else if(l) label=l.name;
  else if(s===1) label=Q.title; else if(s===2) label=Q.s2; else if(s===3) label=Q.s3; else if(s===4) label=Q.s4; else label=Q.ode;
  posEl.innerHTML=`<b>${esc(label).split(" ").map(w=>`<i style="font-style:inherit">${w}</i>`).join(" ")}</b>${single?Q.page(k+1,M):Q.spread(k+1,NL+1)}`;
  const nb=posEl.querySelector("b"); if(nb){ let f=16; nb.style.fontSize=f+"px"; while(nb.clientWidth&&nb.scrollWidth>nb.clientWidth&&f>9){ f-=.25; nb.style.fontSize=f+"px"; } }
  bPrev.disabled = k<=0; bNext.disabled = k>=maxK();
  const sb=$("#snd"); if(sb){sb.innerHTML=soundOn?ICON.on:ICON.off; sb.setAttribute("aria-label",soundOn?TX.sndOn:TX.sndOff); sb.setAttribute("aria-pressed",soundOn?"true":"false");}
}
const ICON={on:`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M11 5 6 9H3v6h3l5 4z"/><path d="M15.5 8.5a5 5 0 0 1 0 7M18.5 5.5a9 9 0 0 1 0 13"/></svg>`,
 off:`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M11 5 6 9H3v6h3l5 4z"/><path d="m16 9 6 6M22 9l-6 6"/></svg>`};
function hideHint(){const h=$(".hint"); if(h) h.style.opacity=0;}
function toast(t){const e=$(".toast");e.textContent=t;e.classList.add("on");setTimeout(()=>e.classList.remove("on"),1800);}

bPrev&&bPrev.addEventListener("click",prev);
bNext&&bNext.addEventListener("click",next);
$("#snd")&&$("#snd").addEventListener("click",()=>{soundOn=!soundOn;try{localStorage.setItem("almanakh-sound",soundOn?"on":"off");}catch(e){} if(soundOn) flipSound("page"); else SND&&SND.stop(.25); ui();});
/* кнопка «нота»: мелодія обкладинки окремо від шелесту сторінок */
(function(){
  const sb=$("#snd"); if(!sb||!SND) return;
  const mb=document.createElement("button"); mb.className="ib"; mb.id="mus"; mb.type="button"; sb.after(mb);
  const N='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="7" cy="18" r="3"/><circle cx="17" cy="16" r="3"/><path d="M10 18V6l10-2v12"/>';
  const draw=()=>{ const on=SND.on&&soundOn; mb.innerHTML=N+(on?"":'<path d="M3 3l18 18"/>')+"</svg>"; mb.setAttribute("aria-label",on?TX.musOn:TX.musOff); mb.title=on?TX.musOn:TX.musOff; mb.setAttribute("aria-pressed",on?"true":"false"); };
  mb.addEventListener("click",()=>{
    if(SND.on&&soundOn){ SND.set(false); }
    else { SND.set(true); if(!soundOn){ soundOn=true; try{localStorage.setItem("almanakh-sound","on");}catch(e){} ui(); } SND.unlock(); SND.play(); }
    draw(); });
  sb.addEventListener("click",draw); draw();
})();
/* перемикач мови УКР / ENG */
(function(){
  const bar=$(".bar"), tb=$("#toc"); if(!bar||!tb) return;
  const sw=document.createElement("div"); sw.className="lng"; sw.setAttribute("role","group"); sw.setAttribute("aria-label",EN?"Language":"Мова");
  sw.innerHTML=`<button type="button" data-l="uk"${EN?"":' aria-current="true"'}>УКР</button><button type="button" data-l="en"${EN?' aria-current="true"':""}>ENG</button>`;
  bar.insertBefore(sw,tb);
  sw.addEventListener("click",e=>{const b=e.target.closest("button[data-l]"); if(!b) return; const to=b.dataset.l;
    try{localStorage.setItem("kd-lang",to);}catch(er){}
    if(to===LANG) return;
    window.__almSwitch&&window.__almSwitch(to);});
})();
$("#toc")&&$("#toc").addEventListener("click",()=>goPage(4));
$("#share")&&$("#share").addEventListener("click",async()=>{
  const url=spreadUrl(), sl=currentSlug(), l=sl&&L.find(x=>x.slug===sl);
  const title=TX.shareT(l);
  if(navigator.share){ try{ await navigator.share({title,url}); return; }catch(e){ if(e&&e.name==="AbortError") return; } }
  try{ await navigator.clipboard.writeText(url); toast(TX.copied); }catch(e){ prompt(TX.linkP,url); }
});
document.addEventListener("keydown",e=>{
  if($(".lb.on")||$(".kgal.on")){ if(e.key==="Escape") closeLb(); return; }
  if(e.target.closest&&e.target.closest("input,select,textarea")) return;
  if(e.key==="ArrowRight"||e.key==="PageDown"){e.preventDefault();next();}
  else if(e.key==="ArrowLeft"||e.key==="PageUp"){e.preventDefault();prev();}
  else if(e.key==="Home"){goK(0);} else if(e.key==="End"){goK(maxK());}
});

/* ---------- палець і миша: свайп, дотик до краю, перетягування кутика ---------- */
let pd=null, drag=null, suppressClick=false;
stage.addEventListener("pointerdown",e=>{
  if(e.button>0||$(".lb.on")) return;
  if(e.target.closest(".bar,.nav")) return;
  pd={x:e.clientX,y:e.clientY,t:performance.now(),id:e.pointerId,hist:[[e.clientX,performance.now()]],target:e.target};
},{passive:true});
stage.addEventListener("pointermove",e=>{
  if(!pd||e.pointerId!==pd.id) return;
  const dx=e.clientX-pd.x, dy=e.clientY-pd.y, now=performance.now();
  pd.hist.push([e.clientX,now]); if(pd.hist.length>6) pd.hist.shift();
  if(!drag){
    if(Math.abs(dx)<10||Math.abs(dx)<Math.abs(dy)*1.2) return;
    if(busy) return;
    const scr=pd.target.closest&&pd.target.closest(".lau.scroll .body"); if(scr&&Math.abs(dy)>Math.abs(dx)) return;
    const fwd=dx<0; if(fwd? k>=maxK() : k<=0){ pd=null; return; }
    busy=true; target=null;
    const tn=prepTurn(fwd); camera(k+(fwd?1:-1));
    drag={tn,fwd,th:fwd?0:180,b:0};
    try{stage.setPointerCapture(e.pointerId);}catch(_){}
    hideHint();
  }
  const W=single? pw*.95 : pw*1.9;
  const p=Math.max(0,Math.min(1,(drag.fwd?-dx:dx)/W));
  drag.th= drag.fwd? 180*p : 180*(1-p);
  const h=pd.hist, v=h.length>1? (h[h.length-1][0]-h[0][0])/Math.max(1,h[h.length-1][1]-h[0][1]) : 0;
  const lead=Math.max(-.5,Math.min(.8,(drag.fwd?-v:v)*.5))*Math.sin(Math.PI*p) + .35*Math.sin(Math.PI*p);
  drag.b= drag.tn.hard?0 : lead*(drag.fwd?1:-1);
  pose(drag.tn,drag.th,drag.b);
});
async function endDrag(e,cancel){
  if(!pd||(e&&e.pointerId!==pd.id)) return;
  const d=drag, P0=pd; pd=null;
  if(!d){
    if(cancel) return;
    const dx=e.clientX-P0.x, dy=e.clientY-P0.y;
    if(e.target.closest("a,button,[data-zoom]")) return;
    if(Math.abs(dx)<8&&Math.abs(dy)<8&&performance.now()-P0.t<500){
      const r=vp.getBoundingClientRect(), x=e.clientX-r.left;
      if(!single&&k===0){ next(); return; }
      if(!single&&k===NL){ prev(); return; }
      if(single){ x>r.width*.35? next(): prev(); } else { x>r.width/2? next(): prev(); }
    }
    return;
  }
  drag=null; suppressClick=true; setTimeout(()=>{suppressClick=false;},350);
  if(e){ const now=performance.now(), lt=P0.hist[P0.hist.length-1][1]; if(now-lt>90) P0.hist=[[e.clientX,now-1],[e.clientX,now]]; else P0.hist.push([e.clientX,now]); }
  const h=P0.hist, v=h.length>1? (h[h.length-1][0]-h[0][0])/Math.max(1,h[h.length-1][1]-h[0][1]) : 0;
  const pr= d.fwd? d.th/180 : 1-d.th/180, vin= d.fwd? -v : v;
  const done= !cancel && (pr>.5 || (vin>.35&&pr>.04));
  const to= done? (d.fwd?180:0) : (d.fwd?0:180);
  const rem=Math.abs(to-d.th)/180, dur=Math.max(260,(d.tn.hard?1150:1000)*rem*(vin>.8?.6:.9));
  if(done){ flipSound(d.tn.hard?"cover":"page"); coverMusic(k,d.fwd); }
  else camera(k);
  const ok=await run(d.tn,d.th,to,dur,done?d.fwd:!d.fwd,easeOut,Math.abs(d.b)*(done?1:-1));
  if(!ok||dead) return;
  if(done){ finishTurn(d.tn,k+(d.fwd?1:-1)); }
  else { const lf=sheets[d.tn.i]; lf._hide=false; d.tn.T.remove(); applyStatic(); shL.style.opacity=0; shR.style.opacity=0; }
  busy=false; ui();
}
stage.addEventListener("pointerup",e=>endDrag(e,false));
stage.addEventListener("pointercancel",e=>endDrag(e,true));
addEventListener("click",e=>{ if(suppressClick){e.stopPropagation();e.preventDefault();} },true);
book.addEventListener("click",e=>{
  const pgA=e.target.closest("a[data-pg]"); if(pgA){e.preventDefault();goPage(+pgA.dataset.pg);return;}
  const a=e.target.closest("a[data-go]"); if(a){e.preventDefault();goSlug(a.dataset.go);return;}
  const z=e.target.closest("[data-zoom]"); if(z){openLb(+z.dataset.zoom);}
});
// перегляд грамоти
const lb=$(".lb");
function openLb(i){const l=L[i]; if(window.KGAL&&(B.laureates[i].photos||[]).length){KGAL.open(B.laureates[i],0);return;}lb.querySelector("img").src=l.img;lb.querySelector("img").alt=TX.award(l);lb.classList.add("on");}
function closeLb(){lb.classList.remove("on");}
lb.addEventListener("click",closeLb);

/* ---------- зображення поблизу ---------- */
function loadNear(){
  const p0=pageOfK(k), lo=Math.max(0,p0-6), hi=Math.min(M-1,p0+6);
  for(let p=lo;p<=hi;p++){
    const lf=sheets[single?p:Math.floor(p/2)]; if(!lf) continue;
    lf.querySelectorAll("img[data-src]").forEach(im=>{im.src=im.dataset.src;im.removeAttribute("data-src");});
  }
}

/* ---------- старт ---------- */
function startPage(){
  if(window.START_C!=null){ const c=window.START_C; window.START_C=null; return c; }
  if(window.START){ const i=L.findIndex(l=>l.slug===window.START); if(i>=0) return lauLeft(i); }
  const h=decodeURIComponent(location.hash.slice(1));
  const m=/^spread-(\d+)$/.exec(h);
  if(m){ const s=Math.max(0,Math.min(NL,+m[1]-1)); return s===0?0:(s===NL?M-1:2*s-1); }
  const q=new URLSearchParams(location.search).get("l")||h;
  if(q){ const i=L.findIndex(l=>l.slug===q); if(i>=0) return lauLeft(i); }
  return 0;
}
document.body.classList.toggle("og",/[?&]og\b/.test(location.search));
const sp=startPage();
layout();
k=kOfPage(sp); applyStatic(); blocks(); loadNear(); camera(k,true); ui();
if(sp>0) afterMove();
if(document.fonts&&document.fonts.ready) document.fonts.ready.then(()=>{ if(!dead){fitAll();ui();} });
addEventListener("hashchange",()=>{ const m=/^#spread-(\d+)$/.exec(location.hash); if(m&&!busy){ const s=Math.max(0,Math.min(NL,+m[1]-1)); goPage(s===0?0:(s===NL?M-1:2*s-1)); } });
let rt=null; addEventListener("resize",()=>{clearTimeout(rt);rt=setTimeout(()=>{ if(!busy) layout(); else setTimeout(layout,1200); },150);});
setTimeout(hideHint,6000);
window.__book={get slug(){return currentSlug()},get page(){return pageOfK(k)},get spread(){return spreadNo()},goSlug,goPage,goK,next,prev,get k(){return k},get busy(){return busy},M,NL,
  /* для перевірки: зупинити поворот посередині */
  _freeze(fwd,th,b){ if(busy) return; busy=true; const tn=prepTurn(fwd); camera(k+(fwd?1:-1),true); pose(tn,th,b||0); return tn.i; }};
}finally{EventTarget.prototype.addEventListener=__ael;}
return ()=>__S.abort();
};

/* ---------- записані звуки (assets/almanakh/zvuk/): шелест сторінок і мелодія обкладинки; спільні для обох мов ---------- */
(function(){
  const DIR=new URL("../../assets/almanakh/zvuk/",document.currentScript.src).href, V="?v=202612290640";
  const raw={}, buf={}; let ac=null, cur=null, want=0, n=0;
  const S=window.__almSnd={on:true,playing:()=>!!cur};
  try{ S.on=localStorage.getItem("almanakh-music")!=="off"; }catch(e){}
  const NAMES=["shelest-1","shelest-2","shelest-3","melodiia"];
  function decode(x){ if(!ac||!raw[x]||buf[x]) return; const d=raw[x]; delete raw[x];
    ac.decodeAudioData(d,b=>{ buf[x]=b; if(x==="melodiia"&&want&&performance.now()-want<3000) S.play(); },()=>{}); }
  function load(){ NAMES.forEach(x=>fetch(DIR+x+".mp3"+V).then(r=>r.ok?r.arrayBuffer():null).then(d=>{ if(d){ raw[x]=d; decode(x); } }).catch(()=>{})); }
  if(document.readyState==="complete") load(); else addEventListener("load",load,{once:true});
  function src(b,g){ const s=ac.createBufferSource(), v=ac.createGain(); s.buffer=b; v.gain.value=g; s.connect(v); v.connect(ac.destination); return {s,v}; }
  S.unlock=()=>{ if(!ac){ try{ ac=new (window.AudioContext||window.webkitAudioContext)(); }catch(e){ return; } NAMES.forEach(decode); } if(ac.state!=="running") ac.resume(); };
  S.page=()=>{ const b=buf["shelest-"+(n%3+1)]; if(!ac||!b) return false; n++; S.unlock(); src(b,.55).s.start(); return true; };
  S.play=()=>{ if(!S.on||cur) return; S.unlock(); if(!buf.melodiia){ want=performance.now(); return; } want=0;
    const c=cur=src(buf.melodiia,.6); c.s.onended=()=>{ if(cur===c) cur=null; }; c.s.start(ac.currentTime+.45); };
  S.stop=f=>{ want=0; if(!cur) return; const c=cur, t=ac.currentTime; cur=null; c.v.gain.setValueAtTime(c.v.gain.value,t); c.v.gain.linearRampToValueAtTime(0,t+f); c.s.stop(t+f+.05); };
  S.set=v=>{ S.on=v; try{ localStorage.setItem("almanakh-music",v?"on":"off"); }catch(e){} if(!v) S.stop(.4); };
  document.addEventListener("visibilitychange",()=>{ if(document.hidden) S.stop(.2); });
})();
