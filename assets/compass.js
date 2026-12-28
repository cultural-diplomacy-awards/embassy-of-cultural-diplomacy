/* Справжній електронний компас (картка «Паралелі й меридіани», сайт Ордена «Кредо»).
   Читає магнітний датчик телефону: циферблат обертається, рубіновий промінь дивиться на північ.
   Android — працює одразу; iPhone — після дотику (так вимагає система); без датчика чесно пише про це.
   compassMount(root, texts) — оживити в root усі .kompas; texts — необов’язкові підписи замість мовних. */
(function(){
"use strict";
const TX = {
  uk:{d:["Пн","Пн-Сх","Сх","Пд-Сх","Пд","Пд-Зх","Зх","Пн-Зх"], name:"Компас", wait:"Шукаємо північ…", live:"Рубіновий промінь вказує на північ", tap:"Увімкнути компас", deny:"Доступ до датчика не надано", none:"У цьому пристрої немає датчика компаса", desk:"Відкрийте сторінку на телефоні — і компас оживе", cal:"Для точності проведіть телефоном вісімку в повітрі"},
  de:{d:["N","NO","O","SO","S","SW","W","NW"], name:"Kompass", wait:"Norden wird gesucht…", live:"Der rubinrote Strahl zeigt nach Norden", tap:"Kompass einschalten", deny:"Kein Zugriff auf den Sensor", none:"Dieses Gerät hat keinen Kompass-Sensor", desk:"Öffnen Sie die Seite auf dem Handy — und der Kompass erwacht", cal:"Für mehr Genauigkeit mit dem Handy eine Acht in die Luft zeichnen"},
  en:{d:["N","NE","E","SE","S","SW","W","NW"], name:"Compass", wait:"Finding north…", live:"The ruby ray points north", tap:"Turn on the compass", deny:"Sensor access was not granted", none:"This device has no compass sensor", desk:"Open this page on a phone and the compass comes alive", cal:"For accuracy, trace a figure eight in the air with your phone"},
  fr:{d:["N","NE","E","SE","S","SO","O","NO"], name:"Boussole", wait:"Recherche du nord…", live:"Le rayon de rubis indique le nord", tap:"Activer la boussole", deny:"L’accès au capteur n’a pas été accordé", none:"Cet appareil n’a pas de capteur de boussole", desk:"Ouvrez cette page sur un téléphone et la boussole s’animera", cal:"Pour plus de précision, tracez un huit dans l’air avec le téléphone"}
};
const css = document.createElement("style");
css.textContent = `.kompas{display:flex;flex-direction:column;align-items:center;text-align:center;margin:0 0 20px}
.kompas svg{width:min(270px,100%);height:auto;display:block;overflow:visible;filter:drop-shadow(0 10px 22px rgba(0,0,0,.5))}
.kompas .kd{transform-origin:150px 150px;will-change:transform}
.kompas text{font-family:Montserrat,"Segoe UI",Arial,sans-serif;font-weight:600;text-anchor:middle;dominant-baseline:central}
.kompas .kr{font:600 1.75rem/1.2 var(--serif,Georgia,serif);color:#f0d696;margin-top:14px;min-height:1.2em;white-space:nowrap;font-variant-numeric:lining-nums tabular-nums}
.card .kompas .ks{font-size:.86rem;line-height:1.5;color:var(--mute,#a9b2c6);margin:2px 0 0;hyphens:none}
.kompas button{margin-top:12px;min-height:46px;padding:0 24px;border:0;border-radius:999px;background:linear-gradient(180deg,#f3d995,#c99a3e);color:#1a1405;font:600 15px Montserrat,Arial,sans-serif;cursor:pointer}
.kompas [hidden]{display:none}`;
document.head.append(css);

const R = Math.PI/180, pt = (a,r) => (150+Math.sin(a*R)*r).toFixed(1)+","+(150-Math.cos(a*R)*r).toFixed(1);
let uid = 0;
function face(t){
  const k = "km"+(++uid); let s = "";
  for (let a=0;a<360;a+=5){ const m = a%30===0, c = a%90===0;
    s += `<path d="M${pt(a,119)}L${pt(a,c?105:m?108:113)}" stroke="${m?"#f0d696":"#a88a4a"}" stroke-width="${m?2:1}"/>`; }
  /* паралелі й меридіани під зіркою */
  let g = `<circle cx="150" cy="150" r="72"/><path d="M78 150H222M150 78V222"/>`;
  [26,52].forEach(r => g += `<ellipse cx="150" cy="150" rx="${r}" ry="72"/>`);
  [[-38,61],[38,61]].forEach(([y,w]) => g += `<path d="M${150-w} ${150+y}Q150 ${150+y*1.35} ${150+w} ${150+y}"/>`);
  /* вісім променів, кожен з двох граней: світлої та тіньової */
  const ray = (a,len,w,l,d) => `<path d="M150,150L${pt(a-45,w)}L${pt(a,len)}Z" fill="${l}"/><path d="M150,150L${pt(a+45,w)}L${pt(a,len)}Z" fill="${d}"/>`;
  let st = "";
  [45,135,225,315].forEach(a => st += ray(a,54,13,"#d9b566","#8a6726"));
  [90,180,270].forEach(a => st += ray(a,78,17,"#fbe7b0","#b08434"));
  st += ray(0,82,17,"#ff5c8a","#a30f42");
  const lt = [0,2,4,6].map(i => { const [x,y] = pt(i*45,93).split(",");
    return `<text x="${x}" y="${y}" font-size="${i?17:19}" fill="${i?"#f6e6bd":"#ff7ea1"}" transform="rotate(${i*45} ${x} ${y})">${t.d[i]}</text>`; }).join("");
  return `<svg viewBox="0 0 300 300" role="img" aria-label="${t.name}"><defs>
<linearGradient id="${k}a" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff0c2"/><stop offset=".3" stop-color="#c99a3e"/><stop offset=".55" stop-color="#6f4f18"/><stop offset=".78" stop-color="#e8c678"/><stop offset="1" stop-color="#8a6726"/></linearGradient>
<linearGradient id="${k}b" x1="1" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#fff0c2"/><stop offset=".5" stop-color="#8a6726"/><stop offset="1" stop-color="#5a3f12"/></linearGradient>
<radialGradient id="${k}c"><stop offset="0" stop-color="#1f3170"/><stop offset=".7" stop-color="#0d1530"/><stop offset="1" stop-color="#050815"/></radialGradient>
<linearGradient id="${k}g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".2"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>
<circle cx="150" cy="150" r="143" fill="url(#${k}a)"/><circle cx="150" cy="150" r="130" fill="url(#${k}b)"/><circle cx="150" cy="150" r="125" fill="url(#${k}c)"/>
<g class="kd">${s}<g fill="none" stroke="#d4af5f" stroke-opacity=".38">${g}</g>${lt}${st}</g>
<circle cx="150" cy="150" r="8" fill="url(#${k}a)" stroke="#5a3f12"/>
<path d="M54 112A103 103 0 0 1 246 112Q150 66 54 112Z" fill="url(#${k}g)" pointer-events="none"/>
<path d="M150 33L141 10H159Z" fill="#fff6d8" stroke="#5a3f12" stroke-width="1.5" stroke-linejoin="round"/></svg>
<div class="kr"></div><p class="ks"></p><button type="button" hidden>${t.tap}</button>`;
}

let items = [], state = "wait", target = 0, cur = 0, raf = 0, last = 0, seen = false, timer = 0, good = true, shown = "", started = false, asked = false;
const askable = () => typeof DeviceOrientationEvent !== "undefined" && typeof DeviceOrientationEvent.requestPermission === "function";
const phone = () => matchMedia("(pointer:coarse)").matches;

/* куди дивиться верх екрана: працює і коли телефон лежить, і коли його тримають прямо */
function heading(a,b,g,scr){
  a*=R; b*=R; g*=R; scr*=R;
  const ca=Math.cos(a),sa=Math.sin(a),cb=Math.cos(b),sb=Math.sin(b),cg=Math.cos(g),sg=Math.sin(g),c=Math.cos(scr),s=Math.sin(scr);
  const ux=c*-sa*cb+s*(ca*cg-sa*sb*sg), uy=c*ca*cb+s*(sa*cg+ca*sb*sg), uz=c*sb-s*cb*sg;
  const zx=ca*sg+sa*sb*cg, zy=sa*sg-ca*sb*cg;
  let w=(Math.abs(uz)-.77)/.18; w=w<0?0:w>1?1:w; w=w*w*(3-2*w);
  const q=uz<0?-1:1;
  return (Math.atan2(ux*(1-w)-q*zx*w, uy*(1-w)-q*zy*w)/R+360)%360;
}
function onOri(e){
  const scr = (screen.orientation && screen.orientation.angle) || +window.orientation || 0;
  let h;
  if (typeof e.webkitCompassHeading === "number"){
    if (e.webkitCompassAccuracy < 0) return;
    h = e.webkitCompassHeading+scr; good = !(e.webkitCompassAccuracy > 25);
  } else if ((e.type === "deviceorientationabsolute" || e.absolute) && e.alpha != null) h = heading(e.alpha, e.beta||0, e.gamma||0, scr);
  else return;
  target += ((h-target)%360+540)%360-180;
  if (state !== "live"){ clearTimeout(timer); state = "live"; cur = target-40; text(); }
  wake();
}
function wake(){ if (!raf && seen){ last = 0; raf = requestAnimationFrame(tick); } }
function tick(now){
  const dt = last ? Math.min(.1,(now-last)/1000) : .016; last = now;
  cur += (target-cur)*(1-Math.exp(-dt*7));
  if (Math.abs(target-cur) < .05) cur = target;
  draw(); raf = cur === target ? 0 : requestAnimationFrame(tick);
}
function draw(){
  const h = ((cur%360)+360)%360, deg = Math.round(h)%360, dir = Math.round(h/45)%8;
  items.forEach(o => { o.dial.style.transform = `rotate(${-cur}deg)`;
    const v = `${deg}° ${o.t.d[dir]}`; if (state === "live" && o.v !== v) o.num.textContent = o.v = v; });
}
function text(){
  items.forEach(o => {
    o.btn.hidden = state !== "ask" && state !== "deny";
    o.msg.textContent = state === "live" ? o.t.live+". "+o.t.cal+"." : state === "ask" ? "" : o.t[state];
    if (state !== "live") o.num.textContent = o.v = "";
  });
}
function listen(){
  addEventListener("deviceorientationabsolute", onOri);
  addEventListener("deviceorientation", onOri);
  state = "wait"; text(); clearTimeout(timer);
  /* датчик мовчить: iPhone чекає дозволу (кнопка), комп’ютер датчика не має */
  const btn = !asked && phone() && askable();
  timer = setTimeout(() => { if (state === "wait"){ state = btn ? "ask" : phone() ? "none" : "desk"; text(); } }, btn ? 1200 : 3000);
}
function ask(){
  asked = true;
  DeviceOrientationEvent.requestPermission().then(r => { if (r === "granted") listen(); else { state = "deny"; text(); } }).catch(() => { state = "deny"; text(); });
}
const io = new IntersectionObserver(es => { es.forEach(e => seen = e.isIntersecting); if (seen){
  if (!started){ started = true; listen(); }
  if (state === "live") wake();
} else if (raf){ cancelAnimationFrame(raf); raf = 0; } });

window.compassMount = function(root, own){
  io.disconnect();
  items = [...root.querySelectorAll(".kompas")].map(el => {
    const t = own || TX[document.documentElement.lang] || TX.uk;
    el.innerHTML = face(t);
    const o = {t, v:"", dial:el.querySelector(".kd"), num:el.querySelector(".kr"), msg:el.querySelector(".ks"), btn:el.querySelector("button")};
    o.btn.addEventListener("click", ask); io.observe(el); return o;
  });
  text(); draw();
};
window.compassMount.heading = heading;
window.compassMount(document, typeof L !== "undefined" && L ? L.kompas : null);
})();
