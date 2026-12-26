/* Шаблон особистої сторінки. Дані героїні лежать в її index.html (window.H). Кожен текст: [українською, English, français] або один рядок */
"use strict";{
const {esc}=RY,t=a=>esc(RY.t(a)),H=window.H,safe=u=>/^(https?:|mailto:)/.test(u)?esc(u):"#";
RY.on(L=>{const W=(...a)=>RY.t(a),page=()=>{const i=PAGES.findIndex(p=>p.type==="portrait"&&(!H.id||p.id===H.id));return i<0?1:i+1};
document.title=RY.t(H.name)+(L?" — RYTM":" — РИТМ");
document.getElementById("app").innerHTML=(H.sample?`<p class="sm">${W("Це зразок сторінки. Фото створено штучним інтелектом, на місці тексту буде Ваша історія.","This is a sample page. The photo was made with artificial intelligence; your story will take the place of the text.","Ceci est un exemple. La photo a été créée par intelligence artificielle ; votre histoire remplacera ce texte.")}</p>`:H.partner?`<p class="sm">${W("Партнерський матеріал","Partner content","Contenu partenaire")}</p>`:"")+
`<section class="hh"><img src="${esc(H.photo)}" alt="${t(H.name)}" style="object-position:${esc(H.pos||"50% 15%")}"><div class="w"><h1>${t(H.name)}</h1><p class="ro">${t(H.role)}</p><p class="qu">${t(H.motto)}</p></div></section>
<section class="st"><div class="w"><h2>${t(H.title)}</h2>${H.story.map(p=>`<p>${t(p)}</p>`).join("")}</div></section>
<section class="fa"><div class="w"><dl>${H.facts.map(f=>`<div><dt>${t(f[0])}</dt><dd>${t(f[1])}</dd></div>`).join("")}</dl></div></section>
<section class="ga"><h2 class="au">${W("Образи","The looks","Les tenues")}</h2><div class="row" tabindex="0" aria-label="${W("Галерея","Gallery","Galerie")}">${H.gallery.map(g=>`<img src="${esc(g)}" alt="" loading="lazy">`).join("")}</div></section>
<section class="wo"><blockquote>${t(H.word)}</blockquote><p>${t(H.name)}</p></section>
<section class="en"><div class="w"><h2>${W("Її сцена в журналі","Her stage in the magazine","Sa scène dans le magazine")}</h2><div class="bs"><a class="b" href="../../rytm/?lang=${RY.mag}#p${page()}">${W("Відкрити в журналі","Open in the magazine","Ouvrir dans le magazine")}</a><button class="b o" type="button" id="sh">${W("Поділитися сторінкою","Share this page","Partager la page")}</button></div>
<div class="so">${(H.links||[]).map(l=>H.sample?`<span class="b o">${esc(l[0])}</span>`:`<a class="b o" href="${safe(l[1])}" rel="noopener" target="_blank">${esc(l[0])}</a>`).join("")}</div>
<div class="bs"><a class="b g" href="../?lang=${RY.lang}#zaiavka">${W("Хочу таку сторінку","I want a page like this","Je veux une page comme celle-ci")}</a></div></div></section>`;
document.getElementById("home").href="../?lang="+RY.lang;
document.getElementById("sh").onclick=async e=>{const url=location.href.split(/[?#]/)[0]+"?lang="+RY.lang,b=e.currentTarget;if(navigator.share){try{await navigator.share({title:document.title,url})}catch(_){}return}try{await navigator.clipboard.writeText(url);b.textContent=W("Посилання скопійовано","Link copied","Lien copié")}catch(_){prompt("",url)}}});
RY.run();
}
