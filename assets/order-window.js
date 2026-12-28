/* «Віконце Ордена»: у круглому оксамитовому віконці біля імені кавалера стоїть 3D-Орден (assets/jewel3d.js);
   коли картка на екрані, він вилітає, збільшується й стає на місце — так само, як у стрічці «Наші нагороди».
   Розмітка:  <… data-ow-card> <span class="ow" data-ow="3d/" data-ow-img="фото.webp"></span> <span data-ow-dim>текст</span> </…>
   data-ow — тека 3D-ордена, data-ow-img — кругле фото на випадок, коли 3D недоступне. Підключати ПЕРЕД jewel3d.js. */
(function () {
"use strict";
var BIG = 216, FLY = 3400, PAUSE = 4600; // розмір у польоті (px), тривалість, перерва (мс)
var css = document.createElement("style");
css.textContent =
  ".ow{position:relative;display:block;flex:none;width:88px;height:88px;border-radius:50%;background:radial-gradient(circle at 50% 40%,#6d1424,#22060d 78%);box-shadow:0 0 0 3px #c9a45c,0 0 0 5px rgba(240,214,150,.35),inset 0 4px 14px rgba(0,0,0,.6)}" +
  ".ow-f{position:absolute;left:50%;top:50%;width:" + BIG + "px;height:" + BIG + "px;margin:-" + BIG / 2 + "px 0 0 -" + BIG / 2 + "px;scale:.375;pointer-events:none}" +
  ".ow-m{position:relative;display:block;width:100%;height:100%}.ow-m>img{display:block;width:100%;height:100%;border-radius:50%;object-fit:cover}" +
  "[data-ow-card]{position:relative}[data-ow-card].ow-go{z-index:5}" +
  ".ow-go .ow-f{z-index:2;animation:owFly " + FLY + "ms cubic-bezier(.45,.05,.25,1) both}" +
  "@keyframes owFly{0%,100%{scale:.375;translate:0 0;filter:drop-shadow(0 0 0 rgba(0,0,0,0))}36%,66%{scale:1;translate:var(--ox,0) var(--oy,0);filter:drop-shadow(0 14px 16px rgba(40,10,10,.45))}}" +
  ".ow-go [data-ow-dim]{animation:owDim " + FLY + "ms ease both}@keyframes owDim{0%,100%{opacity:1}30%,70%{opacity:.2}}" +
  ".ow-go .ow{animation:owGlow " + FLY + "ms ease both}@keyframes owGlow{0%,100%{box-shadow:0 0 0 3px #c9a45c,0 0 0 5px rgba(240,214,150,.35),inset 0 4px 14px rgba(0,0,0,.6)}30%,70%{box-shadow:0 0 0 3px #e7c777,0 0 26px 8px rgba(231,199,119,.65),inset 0 4px 14px rgba(0,0,0,.6)}}";
document.head.appendChild(css);

function start(card) {
  var w = card.querySelector(".ow"), seen = false, timer = 0, busy = false;
  if (!w || card.__ow) return; card.__ow = 1;
  w.innerHTML = '<span class="ow-f"><span class="ow-m" data-jewel3d="' + w.getAttribute("data-ow") + '" data-jewel3d-touch="off"><img src="' + w.getAttribute("data-ow-img") + '" alt=""></span></span>';
  function next(d) { clearTimeout(timer); if (seen) timer = setTimeout(fly, d); }
  function fly() {
    if (busy) return;
    if (document.hidden) { next(1500); return; }
    var c = card.getBoundingClientRect(), k = w.getBoundingClientRect(), half = BIG / 2 + 6, vw = document.documentElement.clientWidth;
    var x = Math.max(half, Math.min(vw - half, c.left + c.width / 2)); // середина картки, але не за край екрана
    card.style.setProperty("--ox", x - (k.left + k.width / 2) + "px");
    card.style.setProperty("--oy", c.top + c.height / 2 - (k.top + k.height / 2) + "px");
    busy = true; card.classList.add("ow-go");
    setTimeout(function () { card.classList.remove("ow-go"); busy = false; next(PAUSE); }, FLY + 50);
  }
  if (!window.IntersectionObserver) return;
  new IntersectionObserver(function (es) { var v = es[es.length - 1].isIntersecting; if (v === seen) return; seen = v; next(500); }, { threshold: .6 }).observe(card);
}
/* orderWindow(корінь) — для карток, які сторінка перемальовує (зміна мови) */
window.orderWindow = function (root) { [].forEach.call((root || document).querySelectorAll("[data-ow-card]"), start); };
window.orderWindow();
})();
