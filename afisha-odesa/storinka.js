/* АФІША ОДЕСИ — сторінка. Події: podii.js; що показувати: lohika.js. */
"use strict";{
const $=s=>document.querySelector(s),LG=["uk","en","fr"];let L=0;
try{L=Math.max(0,LG.indexOf(localStorage.getItem("grandy-zhurnal-lang")))}catch(e){}
{const q=/[?&]lang=(uk|en|fr)/.exec(location.search);if(q)L=LG.indexOf(q[1])}
const X={
 name:["Афіша Одеси","Odesa Programme","L’affiche d’Odesa"],pick:["Вибір Грандів","The Grandees’ Choice","Le choix des Grands"],back:["Гранди Одеси","Grandees of Odesa","Grands d’Odesa"],
 page:["Офіційна сторінка","Official page","Page officielle"],tix:["Квитки","Tickets","Billets"],till:["до","until","jusqu’au"],prem:["Прем’єра","Premiere","Première"],hrs:["вт–нд","Tue–Sun","mar.–dim."],
 waitP:["Ми вже обираємо найкращі вечори нового місяця й звіряємо кожну дату з організаторами. Завіса скоро підніметься!","We are already choosing the finest evenings of the new month and checking every date with the organisers. The curtain will soon rise!","Nous choisissons déjà les plus belles soirées du mois et vérifions chaque date auprès des organisateurs. Le rideau se lèvera bientôt !"],
 gm:["Гранд місяця","Grandee of the Month","Le Grand du mois"],gmH:["Тут звучатиме Ваш голос","Your voice will sound here","Ici résonnera votre voix"],
 gmP:["Ця сторінка чекає на артиста, режисера, диригента, музиканта чи художника. Велика розмова про шлях, сцену й світло, яке людина несе іншим.","This page awaits an actor, a director, a conductor, a musician or an artist. A grand conversation about the path, the stage and the light one person carries to others.","Cette page attend un comédien, un metteur en scène, un chef d’orchestre, un musicien ou un artiste. Une grande conversation sur le chemin, la scène et la lumière que l’on porte aux autres."],
 gmB:["Стати Грандом місяця","Become the Grandee of the Month","Devenir le Grand du mois"],cap:["Фото: Unsplash, CC0","Photo: Unsplash, CC0","Photo : Unsplash, CC0"],read:["Читати інтерв’ю","Read the interview","Lire l’interview"],
 thH:["Театрам, музеям і музикантам","To theatres, museums and musicians","Aux théâtres, musées et musiciens"],thP:["Надсилайте нам свої події до 25 числа. Найкращі увійдуть до «Вибору Грандів» наступного місяця.","Send us your events by the 25th. The finest will enter the Grandees’ Choice of the coming month.","Envoyez-nous vos événements avant le 25. Les plus beaux entreront dans le Choix des Grands du mois suivant."],
 upd:["Афішу оновлено","Programme updated","Affiche mise à jour le"],ask:["Перед візитом уточніть, будь ласка, час і наявність квитків у організатора: програма може змінитися.","Before your visit, please confirm the time and ticket availability with the organiser: the programme may change.","Avant votre visite, veuillez confirmer l’horaire et la disponibilité des billets auprès de l’organisateur : le programme peut changer."],
 ed:["Головний редактор: Роман Володимирович Каширін","Editor-in-Chief: Roman Kashyrin","Rédacteur en chef : Roman Kashyrin"],org:["ГО «Посольство культурної дипломатії»","NGO “Embassy of Cultural Diplomacy”","ONG « Ambassade de la diplomatie culturelle »"]};
const SEC=[["opera",["Опера і балет","Opera and Ballet","Opéra et ballet"]],["music",["Філармонія та концерти","Philharmonic and Concerts","Philharmonie et concerts"]],["theatre",["Театри","Theatres","Théâtres"]],["museum",["Музеї та виставки","Museums and Exhibitions","Musées et expositions"]],["kids",["Дітям","For Children","Pour les enfants"]],["fest",["Фестивалі та зустрічі","Festivals and Gatherings","Festivals et rencontres"]]];
const esc=s=>s.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/"/g,"&quot;").replace(/ (?=[:;?!»])/g,"\u00a0").replace(/« /g,"«\u00a0").replace(/[\p{L}\d]+(?:[-–][\p{L}\d]+)+/gu,m=>`<span class="nw">${m}</span>`);
const at=s=>s.replace(/&/g,"&amp;").replace(/"/g,"&quot;").replace(/</g,"&lt;");
const t=a=>a?esc(a[L]||a[1]||a[0]):"",x=k=>t(X[k]),ok=u=>/^https:\/\//.test(u||"");
const q=(s)=>L===0?`«${s}»`:L===1?`“${s}”`:`«\u00a0${s}\u00a0»`;
const btn=(u,k,c="")=>ok(u)?`<a class="b ${c}" href="${at(u)}" target="_blank" rel="noopener">${x(k)}</a>`:"";
const contact=`<div class="ct"><a class="b" href="viber://chat?number=%2B380687559435"><span class="nw">Viber 068 755 94 35</span></a><a class="b l" href="mailto:grin_baron@ukr.net">grin_baron@ukr.net</a></div>`;
const ev=e=>{const k=e.to||e.d,w=AF.dm(k,L),i=w.indexOf(" ");
 return`<article class="e${e.to?" v":""}"><div class="dt">${e.to?`<small>${x("till")}</small>`:""}<b>${w.slice(0,i)}</b><span>${w.slice(i+1)}</span><i>${e.to?x("hrs"):AF.day(k,L)}</i><time datetime="${k}${e.to?"":"T"+e.t}">${e.to?esc(e.hrs||""):e.t}</time></div>
<div class="tx">${e.prem?`<em class="pr">${x("prem")}</em>`:""}<h3>${t(e.ti)}</h3><p class="sb">${t(e.sub)}</p><p class="pl">${esc(AF.place(e,L))}</p><p class="wy">${t(e.why)}</p><div class="bs">${btn(e.tix,"tix")}${btn(e.url,"page",e.tix?"l":"")}</div></div></article>`};
const hero=h=>`<section class="gm"><figure><img src="${h&&h.img?at(h.img):"../zhurnal-grandy-odesy/img/f-artyst.jpg"}" alt="">${h?"":`<figcaption>${x("cap")}</figcaption>`}</figure><div><p class="tg">${x("gm")}</p><h2>${h?t(h.name):x("gmH")}</h2>${h?`<p class="sb">${t(h.role)}</p><p>${t(h.text)}</p>${btn(h.link,"read")}`:`<p>${x("gmP")}</p><p class="inv">${x("gmB")}</p>${contact}`}</div></section>`;
function draw(){const c=AF.current();document.documentElement.lang=LG[L];document.title=`${X.name[L]} · ${X.pick[L]}`;
 document.querySelectorAll("[data-t]").forEach(n=>n.textContent=X[n.dataset.t][L]);$(".back").href="../zhurnal-grandy-odesy/?lang="+LG[L];
 document.querySelectorAll(".lng button").forEach(b=>b.setAttribute("aria-pressed",+b.dataset.l===L));
 $("#mon").textContent=c?AF.month(c.m,L):"";
 $("#body").innerHTML=c?`<section class="in"><p class="lead">${t(c.intro)}</p><blockquote><p>${q(t(c.quote))}</p><cite>${t(c.by)}</cite></blockquote></section>
${SEC.map(([k,n])=>{const a=c.events.filter(e=>e.sec===k);return a.length?`<section class="s" id="${k}"><h2>${t(n)}</h2>${a.map(ev).join("")}</section>`:""}).join("")}${hero(c.hero)}`
 :`<section class="in wait"><h2>${t(AF.WAIT)}</h2><p class="lead">${x("waitP")}</p></section>${hero(null)}`;
 const u=window.AFISHA&&AFISHA.updated;
 $("#foot").innerHTML=`<h2>${x("thH")}</h2><p>${x("thP")}</p>${contact}<div class="nt">${c?`<p>${x("ask")}</p>`:""}${c&&u?`<p><b>${x("upd")} ${AF.dm(u,L)} ${u.slice(0,4)}</b></p>`:""}<p>${x("ed")}<br>${x("org")}</p></div>`}
draw();
$(".lng").onclick=e=>{const b=e.target.closest("button");if(!b)return;L=+b.dataset.l;try{localStorage.setItem("grandy-zhurnal-lang",LG[L])}catch(_){}const y=scrollY;draw();scrollTo(0,y)};
/* сторінка лишилася відкритою: минулі події зникають, щойно гість повертається */
document.addEventListener("visibilitychange",()=>{if(!document.hidden){draw();const v=$("video");v.play().catch(()=>{})}});
addEventListener("pointerdown",()=>{const v=$("video");v.paused&&v.play().catch(()=>{})},{once:true});
}
