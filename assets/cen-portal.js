/* Сузір’я Центавра виходить із порталу (сайт Ордена «Кредо»).
   Коло часу: портал розкривається → зорі одна за одною вилітають із глибини → лінії золотом з’єднують їх →
   останнім виходить рубін (Альфа Центавра) → сузір’я ширяє перед порталом → портал забирає його і все знову.
   Малює лише тоді, коли картка на екрані. cenPortal(root) — знайти в root усі canvas.cen-portal. */
(function(){
"use strict";
const TAU = Math.PI*2, CX = 470, CY = 477, U = 196;
const P = [[300,416,1],[338,423,1.1],[437,322,1.5],[543,370,1.15],[538,481,1.25],[592,513,1.1],[633,542,1.1],[571,614,1.2],[432,512,1.15],[415,468,1.1],[414,579,1.1],[348,604,0]]
  .map(p => ({x:(p[0]-CX)/U, y:(p[1]-CY)/U, s:p[2]}));
const RUBY = 11;
const E = [[1,2],[2,3],[0,1],[3,4],[9,1],[4,5],[8,9],[4,8],[5,6],[6,7],[8,10],[10,11]];
const ORDER = [2,3,1,0,4,9,5,8,6,7,10,11];
const T0 = .4, GAP = .085, FLY = 1, HOLD = 14, BACK = 1.2, LOOP = HOLD+BACK+.2;
P.forEach((p,i) => { p.t0 = T0 + ORDER.indexOf(i)*GAP + (i === RUBY ? .15 : 0); });
E.forEach(e => { e.t0 = Math.max(P[e[0]].t0, P[e[1]].t0) + FLY*.72; });
const DONE = Math.max(...E.map(e => e.t0)) + .35;

const cl = (v,a=0,b=1) => v<a?a:v>b?b:v;
const ss = (a,b,v) => { v = cl((v-a)/(b-a)); return v*v*(3-2*v); };
const eo = v => 1-Math.pow(1-v,3);

/* шум, замкнений по куту */
const rnd = (() => { let s = 7; return () => (s = (s*16807)%2147483647)/2147483647; })();
const H = Array.from({length:4096}, rnd);
function vn(x,y,per){
  const xi = Math.floor(x), yi = Math.floor(y); let fx = x-xi, fy = y-yi;
  fx = fx*fx*(3-2*fx); fy = fy*fy*(3-2*fy);
  const h = (a,b) => H[((((a%per)+per)%per)*57 + (b&63)*131) & 4095];
  const a = h(xi,yi), b = h(xi+1,yi), c = h(xi,yi+1), d = h(xi+1,yi+1);
  return a+(b-a)*fx+(c-a)*fy+(a-b-c+d)*fx*fy;
}
function tex(n, f){
  const c = document.createElement("canvas"); c.width = c.height = n;
  const g = c.getContext("2d"), im = g.createImageData(n,n), d = im.data, o = [0,0,0,0];
  for (let y=0,k=0;y<n;y++) for (let x=0;x<n;x++,k+=4){
    const u = (x+.5)/n*2-1, v = (y+.5)/n*2-1, r = Math.hypot(u,v);
    if (r >= 1) continue;
    f(r, (Math.atan2(v,u)/TAU+1)%1, o);
    d[k]=o[0]; d[k+1]=o[1]; d[k+2]=o[2]; d[k+3]=cl(o[3])*255;
  }
  g.putImageData(im,0,0); return c;
}
let TX;
function textures(){
  if (TX) return TX;
  /* вир: логарифмічна спіраль, синь — фіалка — золото */
  const swirl = tex(360, (r,a,o) => {
    const l = Math.log(r+.02), w = a+l*.42;
    let n = vn(w*6,l*2.2,6)*.55 + vn(w*14,l*4+9,14)*.3 + vn(w*30,l*8+21,30)*.15;
    n = cl((n-.34)*2.3);
    const hot = cl((n-.62)*2.6), v = vn(w*4+2,l*1.5+5,4);
    o[0] = 40+v*105+hot*170; o[1] = 48+hot*165-v*8; o[2] = 150+v*75-hot*20;
    o[3] = n*n*1.15*ss(1,.72,r)*ss(0,.12,r);
  });
  /* полум’яний обід: r=.8 — край порталу */
  const rim = tex(460, (r,a,o) => {
    const q = r-.8, w = a+q*.5;
    const n = vn(w*10,q*9+3,10)*.5 + vn(w*26,q*20+11,26)*.32 + vn(w*60,q*34,60)*.18;
    const out = q>0 ? Math.exp(-q*(26-n*21)) : Math.exp(q*(30-n*17));
    const h = cl(out*(.25+n*1.1)), core = Math.exp(-q*q*5200);
    const k = cl(h*1.25-.25);
    o[0] = 200+k*55; o[1] = 105+k*125+core*20; o[2] = 90+k*70+(q>0?55*(1-k):0);
    o[3] = (h*h*1.25+core*.55)*ss(1,.9,r);
  });
  const dot = (c0,c1) => { const c = document.createElement("canvas"); c.width=c.height=96; const g=c.getContext("2d"), q=g.createRadialGradient(48,48,0,48,48,48);
    q.addColorStop(0,c0); q.addColorStop(.18,c1+".55)"); q.addColorStop(.5,c1+".13)"); q.addColorStop(1,c1+"0)"); g.fillStyle=q; g.fillRect(0,0,96,96); return c; };
  return TX = {swirl, rim, white:dot("rgba(255,255,255,1)","rgba(185,208,255,"), gold:dot("rgba(255,244,210,1)","rgba(244,196,96,"), ruby:dot("rgba(255,190,214,1)","rgba(236,28,104,")};
}

function start(cv){
  if (cv._cen) return; cv._cen = 1;
  const g = cv.getContext("2d"), label = cv.parentElement.querySelector(".cen-name"), X = textures();
  let W = 0, R = 0, t = 0, last = 0, raf = 0, on = false, first = true;
  const sp = Array.from({length:46}, (_,i) => ({a:rnd()*TAU, p:rnd(), v:.1+rnd()*.16, k:rnd(), deep:i<26}));
  function size(){
    const w = cv.clientWidth, d = Math.min(devicePixelRatio||1, 2.5), n = Math.round(w*d);
    if (n && n !== W) { W = cv.width = cv.height = n; R = n*.385; }
  }
  const spr = (im,x,y,r,a) => { if (a<=.004||r<=0) return; g.globalAlpha = a>1?1:a; g.drawImage(im,x-r,y-r,r*2,r*2); };
  /* місце зорі в мить t: e — шлях із глибини назовні */
  function pos(p, t, sway){
    const f = cl((t-p.t0)/FLY), back = ss(0,1,(t-HOLD)/BACK);
    let e = eo(f)*(1-back*back);
    const tw = (1-eo(f))*3.4 + back*2.6, near = 1+.3*Math.sin(Math.PI*cl(f*1.02))*ss(.25,.7,f);
    const c = Math.cos(tw), s = Math.sin(tw), k = e*near*1.07;
    let x = (p.x*c-p.y*s)*k, y = (p.x*s+p.y*c)*k;
    const z = x*Math.sin(sway[0])+y*Math.sin(sway[1]), q = 1/(1-z*.4);
    return {x:(x*Math.cos(sway[0])*q+sway[2])*R, y:(y*Math.cos(sway[1])*q+sway[3])*R, k:e*near*q, f, e};
  }
  function star(q, s, tw, a){
    const r = R*.13*s*q.k*(.8+.3*tw);
    spr(X.white,q.x,q.y,r*1.25,a*(.55+.35*tw));
    const l = R*.125*s*q.k*(.7+.45*tw), w = l*.085;
    g.globalAlpha = a; g.fillStyle = "#fff"; g.beginPath();
    g.moveTo(q.x,q.y-l); g.lineTo(q.x+w,q.y-w); g.lineTo(q.x+l,q.y); g.lineTo(q.x+w,q.y+w); g.lineTo(q.x,q.y+l); g.lineTo(q.x-w,q.y+w); g.lineTo(q.x-l,q.y); g.lineTo(q.x-w,q.y-w); g.fill();
    g.beginPath(); g.arc(q.x,q.y,R*.022*Math.sqrt(s)*q.k,0,TAU); g.fill();
  }
  function draw(t, now){
    size(); if (!W) return;
    g.setTransform(1,0,0,1,0,0); g.globalCompositeOperation = "source-over"; g.globalAlpha = 1; g.clearRect(0,0,W,W);
    g.translate(W/2,W/2);
    const op = first ? cl(t/.6) : 1, oy = eo(cl(op*1.7)), ox = .03+.97*ss(.3,1,op);
    const calm = ss(DONE-.8,DONE+.4,t)*(1-ss(HOLD-.6,HOLD+.6,t));      /* портал стихає, коли сузір’я вийшло */
    const rush = 1-calm*.72, flash = Math.exp(-Math.pow((t-.5)/.16,2))*(first?1:.6) + Math.exp(-Math.pow((t-HOLD-BACK+.05)/.16,2))*.9;
    /* глибина */
    g.save(); g.scale(ox,oy);
    g.save(); g.beginPath(); g.arc(0,0,R,0,TAU); g.clip();
    let q = g.createRadialGradient(0,0,0,0,0,R);
    q.addColorStop(0,"#02030c"); q.addColorStop(.55,"#080c2a"); q.addColorStop(1,"#1b1548"); g.fillStyle = q; g.fillRect(-R,-R,2*R,2*R);
    g.globalCompositeOperation = "lighter";
    for (let i=0;i<4;i++){                                               /* нескінченний тунель назустріч */
      const z = (now*.085+i/4)%1, s = R*(.32+Math.pow(z,1.7)*2.5);
      g.save(); g.rotate(now*.16+i*1.9-z*1.3); spr(X.swirl,0,0,s,Math.sin(Math.PI*z)*(.95-calm*.5)); g.restore();
    }
    spr(X.gold,0,0,R*(.5+.06*Math.sin(now*2.1)),(.75-calm*.6)*op+flash*.6);
    spr(X.ruby,0,0,R*.85,.3*rush);
    g.globalCompositeOperation = "source-over";
    if (calm>0) { q = g.createRadialGradient(0,0,0,0,0,R); q.addColorStop(0,"rgba(4,6,22,.62)"); q.addColorStop(.75,"rgba(4,6,22,.4)"); q.addColorStop(1,"rgba(4,6,22,0)"); g.globalAlpha = calm; g.fillStyle = q; g.fillRect(-R,-R,2*R,2*R); }
    /* паралелі й меридіани, як на Ордені */
    const gr = ss(DONE-.9,DONE+.2,t)*(1-ss(HOLD,HOLD+.7,t));
    if (gr>0) {
      g.globalAlpha = gr*.42; g.strokeStyle = "#d4af5f"; g.lineWidth = R*.0065; g.beginPath();
      for (let i=0;i<4;i++){ const m = Math.sin(((i+now*.045)%4)/4*Math.PI-Math.PI/2)*R; g.moveTo(Math.abs(m),0); g.ellipse(0,0,Math.abs(m)+.01,R,0,0,TAU); }
      for (const h of [-.62,-.31,0,.31,.62]) { const w = Math.sqrt(1-h*h)*R; g.moveTo(-w,h*R); g.quadraticCurveTo(0,(h+h*.24)*R,w,h*R); }
      g.stroke();
    }
    g.restore();
    /* обід */
    g.globalCompositeOperation = "lighter";
    const br = 1+.012*Math.sin(now*1.7), rr = R/.8*br;
    g.save(); g.rotate(now*.23); spr(X.rim,0,0,rr,.95-calm*.5); g.restore();
    g.save(); g.rotate(-now*.15+2); g.scale(1,-1); spr(X.rim,0,0,rr*1.015,.7-calm*.45+flash*.3); g.restore();
    g.globalAlpha = .95; g.strokeStyle = "#f8dd98"; g.lineWidth = R*.012; g.beginPath(); g.arc(0,0,R,0,TAU); g.stroke();
    g.restore();
    /* іскри: з глибини назовні та навколо обода */
    g.globalCompositeOperation = "lighter";
    for (const s of sp){
      const p = (s.p+now*s.v*(s.deep?1:.6))%1;
      let r, a, al;
      if (s.deep) { r = R*Math.pow(p,1.8)*1.22; a = s.a+p*2.2; al = Math.sin(Math.PI*p)*rush; }
      else { r = R*(1+p*.24); a = s.a+now*.3+p*.7; al = (1-p)*ss(0,.12,p); }
      spr(s.k<.25?X.ruby:s.k<.7?X.gold:X.white, Math.cos(a)*r*ox, Math.sin(a)*r*oy, R*(.018+.03*s.k)*(s.deep?.4+p*1.3:1), al*op);
    }
    if (flash>.01) spr(X.gold,0,0,R*1.25,flash*.55);

    /* сузір’я: ширяє перед порталом */
    const sw = ss(DONE-1,DONE+2,t);
    const sway = [Math.sin(now*.55)*.3*sw, Math.sin(now*.43+1)*.2*sw, Math.sin(now*.55)*.022*sw, Math.sin(now*.8)*.02*sw];
    const Q = P.map(p => pos(p,t,sway)), fade = 1-ss(HOLD+BACK*.7,HOLD+BACK,t);
    g.lineCap = g.lineJoin = "round";
    for (const e of E){
      const k = ss(0,.35,t-e.t0); if (k<=0||fade<=0) continue;
      const a = Q[e[0]], b = Q[e[1]], x = a.x+(b.x-a.x)*k, y = a.y+(b.y-a.y)*k;
      g.beginPath(); g.moveTo(a.x,a.y); g.lineTo(x,y);
      g.globalCompositeOperation = "lighter"; g.globalAlpha = .2*fade; g.strokeStyle = "#f0c66a"; g.lineWidth = R*.055; g.stroke();
      g.globalCompositeOperation = "source-over"; g.globalAlpha = fade; g.strokeStyle = "#f3d68c"; g.lineWidth = R*.0165; g.stroke();
      g.globalCompositeOperation = "lighter";
      if (k<1) spr(X.gold,x,y,R*.1,1);
    }
    if (t>DONE && t<HOLD) {                                              /* світло біжить лініями */
      const u = ((t-DONE)*1.5)%(E.length+3), i = Math.floor(u), e = E[i];
      if (e) { const a = Q[e[0]], b = Q[e[1]], f = u-i; spr(X.gold,a.x+(b.x-a.x)*f,a.y+(b.y-a.y)*f,R*.1,Math.sin(Math.PI*f)); }
    }
    P.forEach((p,i) => {
      const a = Q[i]; if (t<p.t0||fade<=0) return;
      const vis = cl(a.f*5)*fade;
      if (a.f<1 || t>HOLD) for (let n=1;n<=12;n++){                      /* світловий слід */
        const b = pos(p,t-n*.02,sway); if (t-n*.02<p.t0) break;
        spr(i===RUBY?X.ruby:n<5?X.white:X.gold,b.x,b.y,R*.075*b.k*(1-n/14),(1-n/13)*.6*vis);
      }
      const tw = .5+.5*Math.sin(now*(1.5+i%3*.35)+i*2.1);
      const hit = Math.exp(-Math.pow((t-p.t0-FLY*.8)/.11,2));            /* спалах, коли зоря стала на місце */
      if (i!==RUBY) { if (hit>.02) spr(X.white,a.x,a.y,R*.34,hit*.8); star(a,p.s,tw,vis); return; }
      if (hit>.02) spr(X.ruby,a.x,a.y,R*.8,hit);
      spr(X.ruby,a.x,a.y,R*(.27+.07*tw)*a.k,vis*(.75+.25*tw));
      const l = R*.2*a.k*(.75+.35*tw), w = l*.06;
      g.globalAlpha = vis*.85; g.fillStyle = "#ffd3e1"; g.beginPath();
      g.moveTo(a.x,a.y-l); g.lineTo(a.x+w,a.y-w); g.lineTo(a.x+l,a.y); g.lineTo(a.x+w,a.y+w); g.lineTo(a.x,a.y+l); g.lineTo(a.x-w,a.y+w); g.lineTo(a.x-l,a.y); g.lineTo(a.x-w,a.y-w); g.fill();
      const r = R*.058*a.k; if (r<=0) return;
      g.globalCompositeOperation = "source-over"; g.globalAlpha = vis;
      const c = g.createRadialGradient(a.x-r*.3,a.y-r*.35,0,a.x,a.y,r); c.addColorStop(0,"#ffd0df"); c.addColorStop(.35,"#ee2a6d"); c.addColorStop(1,"#8d0638");
      g.fillStyle = c; g.beginPath(); g.arc(a.x,a.y,r,0,TAU); g.fill(); g.strokeStyle = "#ffe3ec"; g.lineWidth = R*.009; g.stroke();
      g.globalCompositeOperation = "lighter";
    });
    if (label) label.style.opacity = (ss(0,.4,t-P[RUBY].t0-FLY*.6)*(1-ss(HOLD,HOLD+.6,t))).toFixed(3);
  }
  function tick(ms){
    if (!cv.isConnected) { io.disconnect(); return; }
    if (!on) { raf = 0; return; }
    const dt = Math.min((ms-last)/1000,.05); last = ms; t += dt;
    if (t>LOOP) { t = T0-.1; first = false; }
    draw(t, ms/1000); raf = requestAnimationFrame(tick);
  }
  const io = new IntersectionObserver(es => {
    const v = es[es.length-1], r = v.intersectionRatio;
    if (r>=.4 && !on) { on = true; if (!raf) { last = performance.now(); raf = requestAnimationFrame(tick); } }
    else if (r<=0) { on = false; t = 0; first = true; if (label) label.style.opacity = 0; }   /* пішло з екрана — наступного разу вийде з порталу знову */
  }, {threshold:[0,.4]});
  io.observe(cv); draw(.02,0);
  cv._draw = (a,b,f) => { on = false; first = f!==false; draw(a,b); };     /* для перевірки кадрів */
}
/* DONE — мить, коли сузір’я зібране */
window.cenPortal = root => (root||document).querySelectorAll("canvas.cen-portal").forEach(start);
window.cenPortal();
})();
