/* Книга-альманах кавалерів Всесвітнього Ордена Золотої Зірки «Кредо»: аркуші, золотий обріз, звук гортання, адреса кожного розвороту */
window.__almBoot=function(){
const __S=new AbortController(), __ael=EventTarget.prototype.addEventListener;
EventTarget.prototype.addEventListener=function(t,f,o){o=(o==null||typeof o==="boolean")?{capture:!!o}:Object.assign({},o);if(!o.signal)o.signal=__S.signal;return __ael.call(this,t,f,o);};
try{
"use strict";
const B=window.BOOK, LANG=(window.LANG==="en")?"en":"uk", EN=LANG==="en", SITE=B.site;

const PFX="",ROOT="";
const $=(s,r=document)=>r.querySelector(s);
const GH=/github\.io$/.test(location.hostname);
const esc=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const nw=t=>esc(t).replace(/«[^«»]{1,42}»|“[^“”]{1,42}”/g,m=>`<span class="nw">${m}</span>`).replace(/[\p{L}\d’'ʼ.]+(?:[-‑–][\p{L}\d’'ʼ.]+)+/gu,m=>`<span class="nw">${m}</span>`);

const N=EN?1:0,G=window.GO,A=(uk,en)=>EN?en:uk;
const medal=`<span class="medal star"><img src="order.webp" alt=""></span>`;
const ORG=A(`<span class="ln">ГО «Посольство</span><span class="ln">культурної дипломатії»</span>`,`<span class="ln">NGO “Embassy</span><span class="ln">of Cultural Diplomacy”</span>`);
const ORDER=A(`<span class="ln">Всесвітній Орден</span><span class="ln">«Гранди Одеси»</span>`,`<span class="ln">World Order</span><span class="ln">“Grandees of Odessa”</span>`);
const TX={AWARD:ORDER,ORDER,
 docT:l=>A("Альманах «Гранди Одеси»","Almanac “Grandees of Odessa”")+(l?" · "+l.name:""),
 pos:{cover:A("Обкладинка","Cover"),backc:A("Задня обкладинка","Back cover"),page:(a,b)=>A(`Сторінка ${a} з ${b}`,`Page ${a} of ${b}`),spread:(a,b)=>A(`Розворот ${a} з ${b}`,`Spread ${a} of ${b}`)},
 musOn:A("Вимкнути мелодію","Turn melody off"),musOff:A("Увімкнути мелодію","Turn melody on"),sndOn:A("Вимкнути звук","Turn sound off"),sndOff:A("Увімкнути звук","Turn sound on"),
 shareT:l=>A("Альманах «Гранди Одеси»","Almanac “Grandees of Odessa”"),copied:A("Посилання на цей розворот скопійовано","Link to this spread copied"),linkP:A("Посилання:","Link:"),award:l=>l.name};
const P=[],L=[];
const lauLeft=i=>L[i].page;
const mark=(slug,name,img)=>L.push({slug,name,img,page:P.length});
const wave='<i class="wv"></i>';
const paper=(cls,html,slug,t)=>{const n=P.length;P.push({cls:"paper "+(n%2?"back":"front"),slug,t,html:`<div class="pg ${cls}"><i class="frame"></i>${html}${cls.includes("plate")?"":wave}<div class="folio">${n}</div></div>`});};
P.push({cls:"cover front "+OBK.cls("grandees"),html:OBK.front("grandees",LANG,medal)});
P.push({cls:"endp back",t:"Ex libris",html:`<div class="ex">${medal}<b>Ex libris</b><small>${ORG}</small></div>`});
paper("title",`${medal}<div class="org">${ORG}</div><h2 class="serif"><span class="ln">${A("Альманах","Almanac")}</span><span class="ln">${A("Грандів","of the Grandees")}</span></h2><div class="aw">${ORDER}</div><div class="tm"><span class="ln">Urbi et Mari</span><span class="ln">${A("Місту і Морю","For the City and the Sea")}</span><span class="ln">2026</span></div>`,null,A("Титул","Title page"));
paper("prose",A(`<h3>Слово до альманаху</h3><i class="orn"></i><p class="first">Ця книга є бортовим журналом вічності. На її сторінках зібрано світло людей, чиє життя стало окрасою Одеси, чия праця примножила її красу, силу й добре ім'я у світі.</p><p>Кожна сторінка тут мов хвиля: вона здіймається, осяяна сонцем, і лягає до ніг великого Міста. Гортайте її поволі. Прислухайтеся, і між рядками озветься море.</p><p>Ми прагнемо, щоб слово вдячності звучало за життя, доки воно ще може зігріти серце. Нехай імена Грандів сяють, як вогні маяка, і ведуть за собою нові покоління до краси, милосердя та великих звершень.</p><p>Цю книгу ще не дописано. Вона чекає на тих, чиї долі море ще тільки пише.</p>`,
`<h3>Foreword</h3><i class="orn"></i><p class="first">This book is a ship's log of eternity. Its pages gather the light of people whose lives have adorned Odesa and whose labour has multiplied its beauty, its strength and its good name in the world.</p><p>Every page here is like a wave: it rises, lit by the sun, and lies down at the feet of the great City. Turn it slowly. Listen, and the sea will answer between the lines.</p><p>We want words of gratitude to be spoken in a person's lifetime, while they can still warm the heart. May the names of the Grandees shine like the lights of a beacon and lead new generations towards beauty, mercy and great deeds.</p><p>This book is not yet complete. It awaits those whose destinies the sea is still writing.</p>`)+`<div class="sign"><small class="gr">${A("Головний редактор","Editor-in-Chief")}</small>${A("Роман Володимирович Каширін","Roman Volodymyrovych Kashyrin")}<small>${A("Засновник ГО «Посольство культурної дипломатії»","Founder of the NGO “Embassy of Cultural Diplomacy”")}</small></div>`,null,A("Слово до альманаху","Foreword"));
const TOC=P.length;P.push(null);
/* картина в золотій рамі: завжди ліва сторінка розвороту, на телефоні — сторінка перед своїм текстом */
/* назви картин великими литими літерами: ключ KART → [укр, англ] (малюнок із assets/lyti) */
const KLT={ath:["ath-uk.webp?v=1","ath-en.webp?v=1"]};
/* картина на всю ширину сторінки й усю вільну висоту; KPX — яка частина картини лишається в кадрі (%, зліва направо), ціла картина — у переглядачі */
const KPX={moon:30,pous:54,coast:66,thea:48,stair:46,lib:10,harb:20,doc:50,n9f:50};
const KP=(k,slug,top)=>{const q=KART[k],c=q[EN?"en":"uk"];
 paper("kart kmax",`<div class="kt"><span class="ln">${top}</span></div><button type="button" class="kf" data-kart="${k}" style="--px:${KPX[k]??50}%" aria-label="${A("Збільшити картину","Enlarge the picture")}: ${esc(c[1])}"><img data-src="${KV.poster(k)||q.src}" data-k="${k}" alt="${esc(c.join(". "))}"><span class="zoom">⤢</span></button><div class="kc"><b>${c[0]}</b>${KLT[k]?`<img class="klt" data-src="${KLT[k][N]}" alt="${esc(c[1])}">`:`<em>${c[1]}</em>`}<small>${nw(c[2])} · ${nw(c[3])}</small></div>`,slug);};
const VB=(src,post,ar,cls,lb,snd)=>`<div class="vw ${cls}"${cls?"":` style="aspect-ratio:${ar.toFixed(4)}"`}><video class="bv" data-v="${src}" poster="${post}" muted loop playsinline webkit-playsinline disablepictureinpicture preload="none" aria-label="${lb}"></video>${snd?`<button type="button" class="vsnd" aria-pressed="false" aria-label="${A("Звук відео","Video sound")}">${VSI(0)}</button>`:""}</div>`;
const VSI=on=>`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 5 6 9H3v6h3l5 4z"/><path d="${on?"M15.5 8.5a5 5 0 0 1 0 7M18.5 5.5a9 9 0 0 1 0 13":"m16 9 6 6M22 9l-6 6"}"/></svg>`;
const KTX=window.KNT, TP=(o,slug)=>paper("prose",pr(o.h[N],o.p.map(q=>q[N]),o.f?`<p class="mx">${o.f[N]}</p>`:""),slug);
mark("odesa",A("Слово про Одесу","A word about Odesa"));
const X=G.x,pr=(h,a,x="")=>`<h3>${h}</h3><i class="orn"></i>${a.map((q,i)=>`<p${i?"":' class="first"'}>${q}</p>`).join("")}${x}`,ul=a=>`<ul class="xl">${a.map(q=>`<li>${q[N]}</li>`).join("")}</ul>`;
KP("moon","odesa",A("Перлина біля моря","The pearl by the sea"));
paper("prose",pr(A("Слово про Одесу","A word about Odesa"),X.ci.map(q=>q[N])),"odesa");
const AR=G.arc.t[N], two=t=>t.split(/(?<=\.) /).map(q=>`<span class="fl ln">${q}</span>`).join("");
mark("arkadiia",AR.h);
KP("pous","arkadiia",AR.a);
paper("prose",`<h3>${AR.h}</h3><i class="orn"></i>${AR.p.map((x,i)=>`<p${i?"":' class="first"'}>${x}</p>`).join("")}<p class="mx">${two(AR.fin)}</p>`,"arkadiia");
mark("film",KTX.film.h[N]);
paper("kart vid vfull",`<div class="kt"><span class="ln">${KTX.film.h[N]}</span></div>${VB("../arkadiia-m.mp4","../film-m.jpg",480/864,"vf",KTX.film.h[N])}<div class="kc"><small>${nw(KTX.film.c[N])}</small></div>`,"film");
TP(KTX.film,"film");
mark("retro",KTX.retro.h[N]);
paper("kart vid kmax",`<div class="kt"><span class="ln">${KTX.retro.h[N]}</span></div>${VB("../retro.mp4?v=2","../retro.jpg",1080/776,"",KTX.retro.h[N])}<div class="kc"><small>${nw(KTX.retro.c[N])}</small></div>`,"retro");
TP(KTX.retro,"retro");
mark("ellada",A("Еллада і Одеса","Hellas and Odesa"));
KP("coast","ellada",AR.b);
paper("prose cmpb",`<h3>${A("Еллада і Одеса","Hellas and Odesa")}</h3><i class="orn"></i><dl><div class="hd"><span>${AR.a}</span><span>${AR.b}</span></div>${G.arc.row.map(w=>`<dt>${w[N][0]}</dt><dd><span>${w[N][1]}</span><span>${w[N][2]}</span></dd>`).join("")}</dl>`,"ellada");
mark("hermes",KTX.hermes.h[N]);TP(KTX.hermes,"hermes");
mark("muzy",KTX.muzy.h[N]);TP(KTX.muzy,"muzy");
mark("hai",KTX.hai.h[N]);
KP("mos","hai",AR.cap);TP(KTX.hai,"hai");
mark("akademiia",A("Академія Платона й «Аркадія»","The Academy of Plato and “Arcadia”"));
KP("ath","akademiia",A("Академія Платона Аркадія","Plato’s Academy Arcadia"));
paper("prose",pr(AR.ah,AR.ap.slice(0,3)),"akademiia");
paper("prose",pr(A("Одеська Академія «Аркадія»","The Odesa Academy “Arcadia”"),AR.ap.slice(3),`<p class="mx">${AR.af}</p>`),"akademiia");
mark("grand",A("Хто такий Гранд","Who is a Grandee"));
paper("prose",pr(A("Хто такий Гранд","Who is a Grandee"),X.gr.map(q=>q[N])),"grand");
mark("dzvin",KTX.dzvin.h[N]);
paper("kart vid kmax",`<div class="kt"><span class="ln">${KTX.dzvin.h[N]}</span></div>${VB("../assol.mp4","../assol.jpg",1280/720,"",KTX.dzvin.h[N],1)}<div class="kc"><small>${nw(KTX.film.c[N])}</small></div>`,"dzvin");
TP(KTX.dzvin,"dzvin");
mark("misiia",X.mis.h[N]);KP("thea","misiia",A("Храм мистецтва","A temple of art"));
paper("prose",pr(X.mis.h[N],[X.mis.p[N]],`<p>${X.mis.w[N]}</p>`+ul(X.mis.l)),"misiia");
mark("chesnoty",A("П'ять чеснот Гранда","Five virtues of a Grandee"));KP("stair","chesnoty",A("Сходи до величі","The stairs to greatness"));
paper("prose sym vv",`<h3>${A("П'ять чеснот Гранда","Five virtues of a Grandee")}</h3><i class="orn"></i><p class="first">${X.vi[N]}</p><dl>${G.virt.map(s=>`<dt><i></i>${s[N][0]}</dt><dd>${s[N][1]}</dd>`).join("")}</dl>`,"chesnoty");
mark("koho",X.who.h[N]);KP("n9f","koho",A("Гавань, відкрита світові","A harbour open to the world"));
paper("prose",pr(X.who.h[N],[X.who.p[N]],ul(X.who.l)),"koho");
mark("orden",A("Символіка Ордена","Symbols of the Order"));
paper("plate ordp",`<div class="sea oo"><span class="ln">${A("Одеса, відлита в металі","Odesa cast in metal")}</span>${medal}<b>${ORDER}</b></div>`,"orden");
paper("prose sym",`<h3>${A("Символіка Ордена","Symbols of the Order")}</h3><i class="orn"></i><p class="first">${X.sy[N]}</p><dl>${G.sym.slice(0,4).map(s=>`<dt>${s[2+N][0]}</dt><dd>${s[2+N][1]}</dd>`).join("")}</dl>`,"orden");
paper("prose sym",`<h3>${A("Серце знака","The heart of the insignia")}</h3><i class="orn"></i><dl>${G.sym.slice(4).map(s=>`<dt>${s[2+N][0]}</dt><dd>${s[2+N][1]}</dd>`).join("")}</dl><p class="mx">${X.sf[N]}</p>`,"orden");
mark("vidznaky",X.aw.h[N]);
paper("prose sym",`<h3>${X.aw.h[N]}</h3><i class="orn"></i><div class="aw2">${medal}<button type="button" class="dpl" data-pic="diplom.jpg" data-cap="${A("Диплом лауреата","The Laureate's Diploma")}"><img data-src="diplom.jpg" width="1240" height="1754" alt="${A("Диплом лауреата","The Laureate's Diploma")}"></button></div><p class="first">${X.aw.p[N]}</p><dl>${X.aw.l.map(q=>`<dt>${q[N][0]}</dt><dd>${q[N][1]}</dd>`).join("")}</dl>`,"vidznaky");
mark("nominatsii",A("Двадцять дві номінації","Twenty-two nominations"));
paper("prose",pr(A("Двадцять дві номінації","Twenty-two nominations"),A(["Кожна номінація є окремою брамою до пантеону Грандів. Їхні назви народилися з самої Одеси: з її моря, сцени, гавані та усмішки.","Двадцять дві брами відчинено для тих, хто пише, лікує, навчає, співає, будує й мріє, для юних обдарувань і для славетних родин.","Знайдіть серед них свою. Можливо, саме за нею вже засвічено вогонь для Вашого імені."],["Each nomination is a gate of its own to the pantheon of the Grandees. Their names were born of Odesa itself: of its sea, its stage, its harbour and its smile.","Twenty-two gates stand open to those who write, heal, teach, sing, build and dream, to young talents and to illustrious families.","Find your own among them. Perhaps a light is already burning there for your name."])),"nominatsii");
for(let i=0;i<G.noms.length;i+=2) paper("nom",[i,i+1].map(j=>`<div class="nn">${KART_NOMS[j]?`<button type="button" class="npb" data-pic="${GO.np(j)}.jpg" data-cap="${KART_NOMS[j][N]}" aria-label="${A("Збільшити картину","Enlarge the picture")}"><img class="npx" data-k="${GO.np(j)}" data-src="${KV.poster(GO.np(j))||`${GO.np(j)}.jpg`}" alt="${KART_NOMS[j][N]}"></button><small class="npc">${KART_NOMS[j][N]}</small>`:`<div class="ph">${GO.icon(j)}</div>`}<h3 class="ln">${G.noms[j][1+N][0]}</h3><p>${G.noms[j][1+N][1]}</p><p class="v">${G.noms[j][1+N][2]}</p></div>`).join('<i class="orn"></i>'),"nominatsii");
mark("medyky",A("Люди в білих халатах","The people in white coats"));KP("doc","medyky",A("Руки, що рятують","Healing hands"));
paper("prose",pr(X.me.h[N],X.me.p.map(q=>q[N])),"medyky");
mark("zasluhy",X.cr.h[N]);KP("lib","zasluhy",A("Скарбниця мудрості","A treasury of wisdom"));
paper("prose",pr(X.cr.h[N],[X.cr.p[N]],ul(G.crit)),"zasluhy");
mark("shliakh",A("Шлях до титулу","The voyage to the title"));KP("harb","shliakh",A("Під повними вітрилами","Under full sail"));
paper("prose sym",`<h3>${A("Шлях до титулу","The voyage to the title")}</h3><i class="orn"></i><dl>${G.path.map((q,i)=>`<dt>${i+1}. ${q[N][0]}</dt><dd>${q[N][1]}</dd>`).join("")}</dl>`,"shliakh");
mark("kuznetsov",A("Валерій Кузнецов","Valerii Kuznetsov"),"gramota.jpg");
const kz=L.length-1;
paper("dip cert",`<div class="eb">${A("Грамота Ордена · № 104","Certificate of the Order · No. 104")}</div><div class="pic vt cert"><button type="button" data-zoom="${kz}" style="aspect-ratio:1240/1754" aria-label="${A("Збільшити грамоту","Enlarge the certificate")}"><img data-src="gramota.jpg" alt="${A("Грамота Валерія Кузнецова","Certificate of Valerii Kuznetsov")}"><span class="zoom">⤢</span></button></div><div class="cap">${A("22 серпня 2024 року · м. Київ","22 August 2024 · Kyiv")}</div>`,"kuznetsov");
paper("lau",`${medal}<div class="eb"><span class="ln">${A("Кавалер Ордена «Гранди Одеси»","Holder of the Order “Grandees of Odessa”")}</span></div><h2><span class="ln">${A("Валерій","Valerii")}</span><span class="ln">${A("Кузнецов","Kuznetsov")}</span></h2><div class="ctry"><span class="ln">${A("Україна","Ukraine")}</span></div><i class="orn"></i><div class="body"><ul class="roles"><li>${A("Музикант, чиє серце б'ється в ритмі юних талантів України","A musician whose heart beats in time with the young talents of Ukraine")}</li></ul><h4>${A("За що нагороджено","Grounds for the award")}</h4><ol class="reasons">${A([
"За грандіозний внесок у музичне життя Одеси","За натхненну організацію міжнародних та всеукраїнських дитячих і юнацьких музичних конкурсів і фестивалів","За самовіддане служіння юним талантам, для яких сцена стала рідною гаванню"],["For a grandiose contribution to the musical life of Odesa","For the inspired organisation of international and all-Ukrainian children's and youth music competitions and festivals","For selfless service to young talents, for whom the stage has become a native harbour"]).map(x=>`<li>${x}</li>`).join("")}</ol><div class="meta">${A("Рішення <span class=nw><b>№ 104</b></span> · <span class=nw>22 серпня 2024 року</span> · <span class=nw>м. Київ</span>","Decision <span class=nw><b>No. 104</b></span> · <span class=nw>22 August 2024</span> · <span class=nw>Kyiv</span>")}</div></div>`,"kuznetsov");
mark("suziria",X.inv.h[N]);
paper("prose",pr(X.inv.h[N],[`<b>${X.inv.g[N]}</b>`,X.inv.p[0][N]]),"suziria");
paper("prose",pr(A("Світло великих людей","The light of great people"),[X.inv.p[1][N]],`<p class="mx">${X.inv.f[N]}</p>`),"suziria");
mark("kredo",A("Кредо Гранда","Credo of a Grandee"));
paper("prose crd",`<h3>${A("Кредо Гранда","Credo of a Grandee")}</h3><i class="orn"></i>${G.credo.map(c=>`<p>${c[N]}</p>`).join("")}`,"kredo");
mark("oda",A("Ода Грандам","Ode to the Grandees"));
paper("fin ode",`${medal}<h3><span class="ln">${A("Ода Грандам","Ode to the Grandees")}</span></h3><i class="orn"></i><div class="poem">${G.ode[N].map(st=>`<div class="st">${st.map(x=>`<span class="ln">${x}</span>`).join("")}</div>`).join("")}</div>`,"oda");
mark("zaproshennia",A("Сторінка для нового Гранда","A page for a new Grandee"));
paper("title you",`${medal}<h2 class="serif"><span class="ln">${A("Ця сторінка","This page")}</span><span class="ln">${A("чекає на Вас","awaits you")}</span></h2><div class="aw"><span class="ln">${A("Море ще пише","The sea is still writing")}</span><span class="ln">${A("нові імена","new names")}</span></div><p class="pt">${A("Подати кандидатуру:","To nominate a candidate:")}<br><span class="nw">Viber 068 755 94 35</span><br><span class="nw">grin_baron@ukr.net</span></p>`,"zaproshennia");
P.push({cls:"endp front",t:"Urbi et Mari",html:`<div class="ex">${medal}<b>Urbi et Mari</b><small>${A("Місту і Морю","For the City and the Sea")}</small></div>`});
P.push({cls:"cover back "+OBK.cls("grandees"),html:OBK.back("grandees",LANG,medal)});
P[TOC]={cls:"paper front",t:A("Зміст","Contents"),html:`<div class="pg toc many"><i class="frame"></i><h3>${A("Зміст","Contents")}</h3><i class="orn"></i><ol>${L.map(l=>`<li><a href="#" data-go="${l.slug}"><span class="nm">${l.name}</span><span class="dots"></span><span class="n">${l.page}</span></a></li>`).join("")}</ol>${wave}<div class="folio">${TOC}</div></div>`};
P.forEach((p,i)=>{if(/pg (kart|dip)/.test(p.html)&&!(i%2)) throw new Error("картина має стояти на лівій сторінці: "+i);});
if(P.length%2) throw new Error("непарна кількість сторінок");
const M=P.length, NL=M/2;

/* ================== 3D-ГОРТАННЯ (механіка з альманаху Ордена Золотої Зірки культурної дипломатії) ==================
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
      const f=P[i], cls=f.cls.replace(/\bback\b/,"front sgl"), bk=i===0?"cover back inner obk":"paper back blank";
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
  const T=Math.max(4,pw*(single&&!document.body.classList.contains("og")?.05:.045)), last=maxK();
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
  let RT=1.414;
  if(!og&&single){
    /* телефон: книга на весь екран — сторінка вища, ніж у друкованої (OBK.ratio) */
    const w1=(W-8)/1.055; if(W<=640&&$(".bar a.embl")){ if(H-bot-102>=w1*1.667) top=102; else icon=true; }
    const hh=H-top-bot-4; RT=OBK.ratio(w1,hh); ph=Math.min(hh,w1*RT);
  }else if(!og){
    const a=Math.min(avH,(W-12)/2.08*1.414), b=Math.min(H-26,(W-2*SIDE)/2*1.414);
    sides=b>a; ph=sides?b:a; if(sides) top=bot=0;
  }else if(single){ph=Math.min(avH-26,(avW-28)*1.414);}
  else{ph=Math.min(avH*.94,(avW/2)*1.414*.96,1100);}
  pw=Math.floor(ph/RT);ph=Math.floor(pw*RT);
  document.documentElement.style.setProperty("--u",(pw/100)+"px");document.documentElement.style.cssText+=";"+OBK.style("grandees");
  const side=(W-2*pw)/2;
  cl.toggle("sides",sides); cl.toggle("narrow",sides&&side<212); cl.toggle("slim",sides&&side-pw*.05<94); cl.toggle("emb-ico",icon);
  document.documentElement.style.setProperty("--side",Math.floor(Math.min(side-pw*.05,260))+"px");
  vp.style.marginLeft=!og&&single?-Math.round(pw*.05)+"px":"";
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
    const pr=pg.classList.contains("prose"),lst=pr&&[...pg.children].filter(e=>!e.matches("i,.folio")).pop();
    const over=()=>pr? (lst.offsetTop+Math.max(lst.scrollHeight,lst.offsetHeight) > fo.offsetTop-pw*.035) : poem? poem.offsetTop+poem.offsetHeight > fo.offsetTop-pw*.02 : body===pg? pg.scrollHeight>pg.clientHeight+1 : body.scrollHeight>body.clientHeight+1;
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

/* ---------- відео: йдуть самі по колу, щойно сторінка відкрита; без кнопки «пуск» ---------- */
const openFaces=()=>single?[sheets[k]&&sheets[k].children[0]]:[sheets[k-1]&&sheets[k-1].children[1],sheets[k]&&sheets[k].children[0]];
function liveVid(){
  const f=openFaces(), p0=pageOfK(k);
  sheets.forEach((lf,i)=>{ const near=Math.abs((single?i:2*i)-p0)<=3; lf.querySelectorAll("video.bv").forEach(v=>{
    if(near&&!v.src){v.muted=true;v.preload="auto";v.src=v.dataset.v;}
    if(!document.hidden&&f.some(x=>x&&x.contains(v))){if(v.paused){const p=v.play();p&&p.catch(()=>{if(!v.muted) quiet(v);});}}
    else if(!v.paused||!v.muted){v.pause();quiet(v);} }); });
}
function quiet(v){ v.muted=true; const b=v.parentNode.querySelector(".vsnd"); if(b){b.innerHTML=VSI(0);b.setAttribute("aria-pressed","false");} }
function stopVid(){ book.querySelectorAll("video.bv").forEach(v=>{if(!v.muted) quiet(v);}); }
book.addEventListener("click",e=>{const b=e.target.closest(".vsnd");if(!b) return;e.stopPropagation();const v=b.parentNode.querySelector("video"),on=v.muted;if(!on) return quiet(v);v.muted=false;b.innerHTML=VSI(1);b.setAttribute("aria-pressed","true");SND&&SND.stop(.4);liveVid();});
{const t=setInterval(liveVid,400);__S.signal.addEventListener("abort",()=>clearInterval(t));["pointerdown","touchend"].forEach(e=>addEventListener(e,liveVid,{passive:true,signal:__S.signal}));}
/* на аркуші, що гортається, — застиглий кадр відео */
function stillVid(a,b){ const o=a.querySelectorAll("video.bv"); b.querySelectorAll("video.bv").forEach((q,n)=>{const v=o[n];let c;if(v.readyState>=2){c=document.createElement("canvas");c.width=v.videoWidth;c.height=v.videoHeight;c.getContext("2d").drawImage(v,0,0);}else{c=new Image();c.src=v.poster;}q.replaceWith(c);}); }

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
      const cl=face.cloneNode(true);stillVid(face,cl);const c0=face.querySelectorAll(".kvc");cl.querySelectorAll(".kvc").forEach((q,n)=>{try{q.getContext("2d").drawImage(c0[n],0,0);}catch(e){q.remove();}});cl.style.width=pw+"px";cl.style.left=off+"px";c.appendChild(cl);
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
  stopVid();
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
function spreadUrl(){ return location.href.split("#")[0]+(spreadNo()>1?"#spread-"+spreadNo():""); }
function afterMove(){
  const sl=currentSlug();
  const url=spreadNo()>1?"#spread-"+spreadNo():"#spread-1";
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
  else {const a=single?P[k]:P[2*k-1],c=single?null:P[2*k];label=(a&&a.t)||(c&&c.t)||(l?l.name:"");}
  posEl.innerHTML=`<b>${esc(label).split(" ").map(w=>`<i style="font-style:inherit">${w}</i>`).join(" ")}</b>${single?(k===0||k===M-1?"":Q.page(k,M-2)):Q.spread(k+1,NL+1)}`;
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
$("#toc")&&$("#toc").addEventListener("click",()=>goPage(TOC));
$("#share")&&$("#share").addEventListener("click",async()=>{
  const url=spreadUrl(), sl=currentSlug(), l=sl&&L.find(x=>x.slug===sl);
  const title=TX.shareT(l);
  try{ await navigator.clipboard.writeText(url); toast(TX.copied); }catch(e){ toast(url); }
});
document.addEventListener("keydown",e=>{
  if($(".kgal.on")){ if(e.key==="Escape") closeLb(); return; }
  if(e.target.closest&&e.target.closest("input,select,textarea,video")) return;
  if(e.key==="ArrowRight"||e.key==="PageDown"){e.preventDefault();next();}
  else if(e.key==="ArrowLeft"||e.key==="PageUp"){e.preventDefault();prev();}
  else if(e.key==="Home"){goK(0);} else if(e.key==="End"){goK(maxK());}
});

/* ---------- палець і миша: свайп, дотик до краю, перетягування кутика ---------- */
let pd=null, drag=null, suppressClick=false;
stage.addEventListener("pointerdown",e=>{
  if(e.button>0||KV.isOn()) return;
  if(e.target.closest(".bar,.nav,video")) return;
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
  const a=e.target.closest("a[data-go]"); if(a){e.preventDefault();goSlug(a.dataset.go);return;}
  const c=e.target.closest("[data-kart]"); if(c){KV.show(KART[c.dataset.kart].src,KV.cap(c.dataset.kart));return;}
  const d=e.target.closest("[data-pic]"); if(d){KV.show(d.dataset.pic,d.dataset.cap);return;}
  const z=e.target.closest("[data-zoom]"); if(z){const l=L[+z.dataset.zoom];KV.show(l.img,TX.award(l));}
});
const closeLb=()=>KV.close();
__S.signal.addEventListener("abort",()=>{stopVid();closeLb();});
/* оживлення: лише картина на відкритій сторінці */
KV.run(()=>{ if(busy||drag) return undefined; const f=single?[sheets[k]&&sheets[k].children[0]]:[sheets[k-1]&&sheets[k-1].children[1],sheets[k]&&sheets[k].children[0]];
  return f.flatMap(x=>x?[...x.querySelectorAll(".kf img[src],.npb img[src]")]:[]); });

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
