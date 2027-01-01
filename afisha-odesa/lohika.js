/* АФІША ОДЕСИ — спільна логіка сторінки й розвороту журналу: який місяць показати, що вже минуло. Події лежать у podii.js. */
"use strict";
window.AF=(()=>{
const PLACES={
 opera:["Одеський національний академічний театр опери та балету","Odesa National Academic Opera and Ballet Theatre","Opéra et ballet national académique d’Odesa"],
 phil:["Одеська обласна філармонія імені Давида Ойстраха","David Oistrakh Odesa Regional Philharmonic","Philharmonie régionale d’Odesa David Oïstrakh"],
 ukr:["Одеський академічний український музично-драматичний театр імені Василя Василька","Vasyl Vasylko Odesa Academic Ukrainian Music and Drama Theatre","Théâtre académique ukrainien de musique et d’art dramatique Vassyl Vassylko d’Odesa"],
 muzkom:["Одеський академічний театр музичної комедії імені Михайла Водяного","Mykhailo Vodianyi Odesa Academic Theatre of Musical Comedy","Théâtre académique de comédie musicale Mykhaïlo Vodianyi d’Odesa"],
 tyuh:["Одеський академічний театр юного глядача імені Юрія Олеші","Yurii Olesha Odesa Academic Theatre for Young Audiences","Théâtre académique du jeune public Iouri Olecha d’Odesa"],
 lialky:["Одеський академічний обласний театр ляльок","Odesa Academic Regional Puppet Theatre","Théâtre académique régional de marionnettes d’Odesa"],
 msmo:["Музей сучасного мистецтва Одеси","Odesa Museum of Modern Art","Musée d’art moderne d’Odesa"],
 onhm:["Одеський національний художній музей","Odesa National Fine Arts Museum","Musée national des beaux-arts d’Odesa"],
 zahid:["Одеський музей західного і східного мистецтва","Odesa Museum of Western and Eastern Art","Musée d’art occidental et oriental d’Odesa"]};
/* коротко, для журналу */
const SHORT={opera:["Оперний театр","Opera House","Opéra"],phil:["Філармонія","Philharmonic","Philharmonie"],ukr:["Український театр","Ukrainian Theatre","Théâtre ukrainien"],muzkom:["Театр музичної комедії","Theatre of Musical Comedy","Théâtre de comédie musicale"],tyuh:["Театр юного глядача","Theatre for Young Audiences","Théâtre du jeune public"],lialky:["Театр ляльок","Puppet Theatre","Théâtre de marionnettes"],msmo:["Музей сучасного мистецтва","Museum of Modern Art","Musée d’art moderne"],onhm:["Художній музей","Fine Arts Museum","Musée des beaux-arts"],zahid:["Музей західного і східного мистецтва","Museum of Western and Eastern Art","Musée d’art occidental et oriental"]};
const MON=[["Січень","Лютий","Березень","Квітень","Травень","Червень","Липень","Серпень","Вересень","Жовтень","Листопад","Грудень"],["January","February","March","April","May","June","July","August","September","October","November","December"],["Janvier","Février","Mars","Avril","Mai","Juin","Juillet","Août","Septembre","Octobre","Novembre","Décembre"]];
const GEN=["січня","лютого","березня","квітня","травня","червня","липня","серпня","вересня","жовтня","листопада","грудня"];
const DAY=[["неділя","понеділок","вівторок","середа","четвер","п’ятниця","субота"],["Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"],["dimanche","lundi","mardi","mercredi","jeudi","vendredi","samedi"]];
const WAIT=["Нова афіша готується","A new programme is on its way","Une nouvelle affiche se prépare"];
const num=d=>d.split("-").map(Number);
/* зараз в Одесі, звідки б не дивився гість: «2027-01-07T17:00» */
const now=()=>{const p={};new Intl.DateTimeFormat("en-GB",{timeZone:"Europe/Kiev",year:"numeric",month:"2-digit",day:"2-digit",hour:"2-digit",minute:"2-digit",hourCycle:"h23"}).formatToParts(new Date()).forEach(x=>p[x.type]=x.value);return`${p.year}-${p.month}-${p.day}T${p.hour}:${p.minute}`};
const pl=e=>PLACES[e.place]||(Array.isArray(e.place)?e.place:["","",""]);
return{WAIT,now,
 place:(e,L)=>pl(e)[L],short:(e,L)=>(SHORT[e.place]||pl(e))[L],
 /* поточний місяць і події, що ще попереду; null — афіша застаріла */
 current(){const n=now(),day=n.slice(0,10),A=window.AFISHA;if(!A||!Array.isArray(A.months))return null;
  for(const m of[...A.months].sort((a,b)=>a.m<b.m?-1:1)){if(m.m<day.slice(0,7))continue;
   const ev=(m.events||[]).filter(e=>e.to?e.to>=day:e.d+"T"+(e.t||"23:59")>n).sort((a,b)=>a.to&&!b.to?1:b.to&&!a.to?-1:(a.to||a.d+a.t)<(b.to||b.d+b.t)?-1:1);
   if(ev.length)return{...m,events:ev,updated:A.updated}}
  return null},
 top(c,n){const a=c.events.filter(e=>e.top);for(const e of c.events)if(a.length<n&&!a.includes(e))a.push(e);return c.events.filter(e=>a.slice(0,n).includes(e))},
 month:(m,L)=>{const[y,k]=num(m);return`${MON[L][k-1]} ${y}`},
 dm:(d,L)=>{const[,m,k]=num(d);return L===0?`${k} ${GEN[m-1]}`:L===1?`${k} ${MON[1][m-1]}`:`${k===1?"1ᵉʳ":k} ${MON[2][m-1].toLowerCase()}`},
 day:(d,L)=>DAY[L][new Date(d+"T12:00:00Z").getUTCDay()]}
})();
