/* «ГІППОКРАТ» — спільне для сайту й особистих сторінок: логотип, мова (та сама, що в журналі) */
"use strict";
window.RY=(()=>{
const LG=["uk","en","fr","de","nl","lt","no"];let L=0;
try{L=Math.max(0,LG.indexOf(localStorage.getItem("hippokrat-site-lang")||localStorage.getItem("hippokrat-lang")))}catch(e){}
const q=/[?&]lang=(uk|en|fr|de|nl|lt|no)/.exec(location.search);if(q)L=LG.indexOf(q[1]);
const logo=()=>HIPPO.logo(L);
const esc=s=>String(s==null?"":s).replace(/ (?=[:;?!»])/g,"\u00a0").replace(/« /g,"«\u00a0").replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/"/g,"&quot;").replace(/[\p{L}]+(?:-[\p{L}]+)+/gu,m=>`<span class="nw">${m}</span>`);
/* мови: код, назва, прапор */
const r=(x,y,w,h,f)=>`<path fill="${f}" d="M${x} ${y}h${w}v${h}h-${w}z"/>`,h3=(a,b,d)=>r(0,0,30,20/3,a)+r(0,20/3,30,20/3,b)+r(0,40/3,30,20/3,d);
const FL=[["УКР","Українська",r(0,0,30,10,"#0057b7")+r(0,10,30,10,"#ffd700")],
["ENG","English",r(0,0,30,20,"#012169")+'<path d="M0 0l30 20M30 0L0 20" stroke="#fff" stroke-width="4"/><path d="M0 0l30 20M30 0L0 20" stroke="#c8102e" stroke-width="1.6"/><path d="M15 0v20M0 10h30" stroke="#fff" stroke-width="6.6"/><path d="M15 0v20M0 10h30" stroke="#c8102e" stroke-width="4"/>'],
["FRA","Français",r(0,0,10,20,"#0055a4")+r(10,0,10,20,"#fff")+r(20,0,10,20,"#ef4135")],["DEU","Deutsch",h3("#000","#d00","#ffce00")],["NLD","Nederlands",h3("#ae1c28","#fff","#21468b")],["LTU","Lietuvių",h3("#fdb913","#006a44","#c1272d")],
["NOR","Norsk",r(0,0,30,20,"#ba0c2f")+'<path d="M10.5 0v20M0 10h30" stroke="#fff" stroke-width="5"/><path d="M10.5 0v20M0 10h30" stroke="#00205b" stroke-width="2.5"/>']];
const bar=()=>document.querySelectorAll(".lng").forEach(e=>e.innerHTML=FL.map((f,i)=>`<button type="button" data-l="${LG[i]}" lang="${LG[i]}" aria-label="${f[1]}" title="${f[1]}"><svg viewBox="0 0 30 20" aria-hidden="true">${f[2]}</svg>${f[0]}</button>`).join(""));
/* текст: [укр, англ, франц]; інші чотири мови — у словнику lang.js за англійським текстом */
const miss=new Set(),t=a=>{if(!Array.isArray(a))return a;if(L<3)return a[L]||a[0];const x=(window.RX||{})[a[1]];if(!x)miss.add(a[1]);return x&&x[L-3]||a[1]};
const subs=[];const run=()=>{if(!document.querySelector(".lng button"))bar();document.documentElement.lang=LG[L];document.querySelectorAll("[data-logo]").forEach(e=>e.innerHTML=logo());document.querySelectorAll(".lng button").forEach(b=>b.setAttribute("aria-pressed",b.dataset.l===LG[L]));subs.forEach(f=>f(L))};
document.addEventListener("click",e=>{const b=e.target.closest(".lng button");if(!b)return;L=LG.indexOf(b.dataset.l);try{localStorage.setItem("hippokrat-site-lang",LG[L]);if(L<3)localStorage.setItem("hippokrat-lang",LG[L])}catch(_){}run()});
return{get L(){return L},get lang(){return LG[L]},/* журнал поки має три мови: для решти відкриваємо англійську */get mag(){return L<3?LG[L]:"en"},miss,t,esc,on(f){subs.push(f)},run};
})();
