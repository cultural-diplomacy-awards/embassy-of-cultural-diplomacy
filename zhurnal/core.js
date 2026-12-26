/* «РИТМ» — спільне для сайту й особистих сторінок: логотип, мова (та сама, що в журналі) */
"use strict";
window.RY=(()=>{
const LG=["uk","en","fr","de","nl","lt","no"];let L=0;
try{L=Math.max(0,LG.indexOf(localStorage.getItem("rytm-site-lang")||localStorage.getItem("rytm-lang")))}catch(e){}
const q=/[?&]lang=(uk|en|fr|de|nl|lt|no)/.exec(location.search);if(q)L=LG.indexOf(q[1]);
const R=(x,y,w,h)=>`M${x} ${y}h${w}v${h}h${-w}z`,P=R(-2,0,40,3)+R(-2,97,38,3)+R(4,0,24,100)+"M28 0H40C62 0 72 12 72 28S62 57 40 57H28V53.5H36C46 53.5 48 44 48 28S46 3.5 36 3.5H28Z";
const M="M0 0H34L62 70L88 0H116V3H110V97H116V100H80V97H86V14L56 92H53L14 8V97H24V100H0V97H10V3H0Z",T="M0 0H84V30H81.5C80 14 72 5 54 3.5V97H64V100H20V97H30V3.5C12 5 4 14 2.5 30H0Z";
const G={"Р":[74,P],"И":[96,R(0,0,36,3)+R(0,97,36,3)+R(60,0,36,3)+R(60,97,36,3)+R(6,0,24,100)+R(66,0,24,100)+"M30 82L66 8V17L30 91Z"],"Т":[84,T],"М":[116,M],R:[84,P+"M34 56H46C62 60 58 97 78 97H84V100H72C44 100 54 62 34 58Z"],Y:[94,"M0 0H40V3H33L57 50L76 3H66V0H94V3H80L58 58V97H68V100H24V97H34V60L6 3H0Z"],T:[84,T],M:[116,M]};
const logo=()=>{let x=2,s="";for(const c of L?"RYTM":"РИТМ"){s+=`<path transform="translate(${x} 0)" d="${G[c][1]}"/>`;x+=G[c][0]+9}return`<svg viewBox="0 0 ${x-7} 100" role="img" aria-label="${L?"RYTM":"РИТМ"}">${s}</svg>`};
const esc=s=>String(s==null?"":s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/"/g,"&quot;").replace(/[\p{L}]+(?:-[\p{L}]+)+/gu,m=>`<span class="nw">${m}</span>`);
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
document.addEventListener("click",e=>{const b=e.target.closest(".lng button");if(!b)return;L=LG.indexOf(b.dataset.l);try{localStorage.setItem("rytm-site-lang",LG[L]);if(L<3)localStorage.setItem("rytm-lang",LG[L])}catch(_){}run()});
return{get L(){return L},get lang(){return LG[L]},/* журнал поки має три мови: для решти відкриваємо англійську */get mag(){return L<3?LG[L]:"en"},miss,t,esc,on(f){subs.push(f)},run};
})();
