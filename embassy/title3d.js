/* Назва Посольства литими золотими 3D-літерами. Текст бере з h1[data-t=h1] (усі мови, також після зміни мови), сам h1 лишається для читачів і пошуку.
   Малюнки літер: litery/cyr.webp, litery/lat.webp, карта litery/litery.json. Немає літери (ієрогліфи, іврит, грузинська…) — видно звичайний золотий h1.
   Літери стоять на місці, по золоту зрідка пробігає відблиск. Приліт по одній при вході вмикає атрибут data-fly на h1 (на сайті навмисно вимкнено). */
(function () {
"use strict";
var h = document.querySelector('.hero h1[data-t="h1"]'); if (!h || !window.fetch) return;
var V = (document.currentScript.src.split("?")[1] || ""), box = document.createElement("div"), map = null, ready = {}, first = h.hasAttribute("data-fly"), last = "", job = 0;
box.className = "t3d"; box.setAttribute("aria-hidden", "true"); h.parentNode.insertBefore(box, h.nextSibling);
function plain() { box.innerHTML = ""; last = ""; h.classList.remove("t3d-src"); }
function image(n) { return ready[n] || (ready[n] = new Promise(function (ok, no) { var i = new Image(); i.onload = function () { (i.decode ? i.decode() : Promise.resolve()).then(ok, ok); }; i.onerror = no; i.src = "litery/" + n + ".webp?" + V; })); }
function words() {
  var ln = [].map.call(h.querySelectorAll(".ln"), function (e) { return e.textContent; }); if (!ln.length) ln = [h.textContent];
  var lang = (document.documentElement.lang || "uk").slice(0, 2);
  return ln.map(function (t) { try { t = t.toLocaleUpperCase(lang); } catch (e) { t = t.toUpperCase(); } return t.trim().split(/\s+/); });
}
function wide(set, w) { var s = 0; for (var i = 0; i < w.length; i++) s += set.g[w[i]][3]; return s; }
function build() {
  var W = words(), all = W.map(function (w) { return w.join(""); }).join(""), id = ++job;
  if (!all) return; if (!map) return;
  var n = ["cyr", "lat"].find(function (k) { return [].every.call(all, function (c) { return map[k].g[c]; }); });
  if (!n) { plain(); return; }
  image(n).then(function () { if (id !== job) return; draw(W, n); }, plain);
}
function draw(W, n) {
  var set = map[n], room = Math.min(h.parentNode.clientWidth, 1000), SP = .3, L = [];
  // слова завжди цілі; довгий рядок ділиться лише між словами
  W.forEach(function (w) {
    var row = [w[0]];
    for (var i = 1; i < w.length; i++) {
      var t = row.concat(w[i]), len = t.reduce(function (a, x) { return a + wide(set, x) + SP; }, -SP);
      if (len > (room < 620 ? 8.4 : 17)) { L.push(row); row = [w[i]]; } else row = t;
    }
    L.push(row);
  });
  var max = Math.max.apply(0, L.map(function (r) { return r.reduce(function (a, x) { return a + wide(set, x) + SP; }, -SP); })) + .16;
  var em = Math.min(room / max, room < 620 ? 58 : 84), k = em / map.em, key = L.join("|") + em.toFixed(1); if (key === last) return; last = key;
  var fly = first, i = 0; first = false;
  box.style.fontSize = em + "px"; box.style.setProperty("--a", "url(litery/" + n + ".webp?" + V + ")"); box.style.setProperty("--s", set.s[0] * k + "px " + set.s[1] * k + "px");
  box.className = "t3d" + (fly ? " fly" : "");
  box.innerHTML = L.map(function (r) {
    return "<div>" + r.map(function (w) {
      return '<span class="wd">' + [].map.call(w, function (c) {
        var g = set.g[c], R = Math.random, s = "width:" + g[3].toFixed(3) + "em;--p:" + -g[0] * k + "px " + -g[1] * k + "px;--w:" + g[2] * k + "px;--d:" + (.25 + i++ * .055).toFixed(2) + "s" +
          (fly ? ";--x:" + (R() * 160 - 80 | 0) + "vw;--y:" + (-30 - R() * 60 | 0) + "vh;--rx:" + (R() * 500 - 250 | 0) + "deg;--ry:" + (R() * 500 - 250 | 0) + "deg;--rz:" + (R() * 300 - 150 | 0) + "deg" : "");
        return '<i style="' + s + '"><u></u></i>';
      }).join("") + "</span>";
    }).join("") + "</div>";
  }).join("");
  h.classList.add("t3d-src");
}
fetch("litery/litery.json?" + V).then(function (r) { return r.json(); }).then(function (m) {
  map = m; build();
  new MutationObserver(build).observe(h, { childList: true, subtree: true, characterData: true });
  var t; addEventListener("resize", function () { clearTimeout(t); t = setTimeout(function () { build(); }, 150); });
}).catch(function () {});
})();
