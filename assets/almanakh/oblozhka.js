/* Обкладинки альманахів: шкіра з тисненням, лита золота рама, литі золоті літери, золотий обріз, живі камені.
   Підключати ПЕРЕД book.js. У книзі: OBK.front("hip",LANG,medal) і OBK.back("hip",LANG,medal).
   Матеріали assets/oblozhka/ робить tools/oblozhka/khudozhnyk.py; нову обкладинку — запис у K тут і рядок у TXT там.
   Книга більша: на телефоні сторінка вища (OBK.ratio), тож альманах займає весь екран. */
(function(){
"use strict";
var S=document.currentScript.src,D=S.replace(/almanakh\/oblozhka\.js.*$/,"oblozhka/"),V="?"+(S.split("?")[1]||"");
/* s — шкіра, r — рама (кут, % ширини малюнка), o — прикраса внизу [ширина], c — корінець [темний, світлий], st — камені на шкірі [x%,y%,"r" рубін], kadr — портретна рамка */
var K={
hip:{art:1,v:"202612302130",c:["#2c050b","#8a1a2a"],w:[64,58,50],org:93},
star:{art:1,v:"202612302155",c:["#061226","#1d4377"],w:[62,56,46]},
velich:{art:1,v:"202612302045",c:["#35060e","#93202e"],w:[66,54,44]},
vorder:{art:1,v:"202612302",c:["#1c0719","#5b1a4e"],w:[55,40,44]},
cd:{art:1,v:"202612302235",c:["#0a1a33","#1f4a80"],w:[54,54,46],km:37},
credo:{art:1,v:"202612302225",c:["#07080c","#2b2d3a"],w:[64,56,46]},
grandees:{art:1,v:"202612301530",c:["#02252b","#136a72"],w:[60,42,50]},
ecoart:{art:1,v:"202612302205",c:["#0a2415","#1d5a35"],w:[60,42,50]},
mytets:{art:1,v:"202612310020",c:["#2a1606","#8a5524"],w:[64,50,52],org:89.6,og:1,y2:68.5},
akademiia:{zh:"../../akademiia/platon-vkhid",v:"202612301605",y:[16.6,50,81.5],w:[54,48,50],r:"hip",o:["lavr",46],c:["#330f04","#a34a27"],m:49},
muses:{art:1,v:"202612301540",c:["#0a0626","#33246e"],w:[64,40,46]}};
var COR={hip:25.6,star:28.4,velich:24.2,vorder:38.5};
/* справжні кольори зірок: блакитні (Ригель), білі (Вега), кремові (Процион), жовті (Сонце), помаранчеві (Арктур), червоні (Бетельгейзе) */
var ZIR=["#7ea6ff","#a9c6ff","#e8f0ff","#ffffff","#fff3cf","#ffe27a","#ffb04d","#ff6f52"];
var css=
".cover.obk.art{background:linear-gradient(90deg,var(--c1),var(--c2) 60%)}.cover.obk.art::before{background:none!important}"+
".obk .artv{position:absolute;z-index:2;left:calc(var(--u)*6.6);right:0;top:0;bottom:0;background:var(--sk) center/100% 100% no-repeat}"+
".obk .artv::before{content:'';position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.42),transparent 5%)}"+
".cover.back.obk .artv{left:0;right:calc(var(--u)*6.6)}.cover.back.obk .artv::before{transform:scaleX(-1)}"+
".obk .artv>.lt,.obk .artv>.nest{position:absolute!important;left:50%;top:var(--y);transform:translate(-50%,-50%)}"+
".obk .zz{position:absolute;width:calc(var(--u)*2.7*var(--k));height:calc(var(--u)*2.7*var(--k));margin:calc(var(--u)*-1.35*var(--k));background:radial-gradient(circle,#fff 0 10%,var(--z) 20%,transparent 46%),linear-gradient(0deg,transparent 45%,var(--z) 48%,#fff 50%,var(--z) 52%,transparent 55%),linear-gradient(90deg,transparent 45%,var(--z) 48%,#fff 50%,var(--z) 52%,transparent 55%);-webkit-mask:radial-gradient(circle,#000 14%,transparent 70%);mask:radial-gradient(circle,#000 14%,transparent 70%);animation:obkZz var(--t) ease-in-out infinite}"+
".obk .zz.b::after{content:'';position:absolute;inset:-60%;background:radial-gradient(circle,var(--z),transparent 60%);opacity:.35}"+
"@keyframes obkZz{0%,100%{opacity:.08;transform:scale(.4)}38%{opacity:1;transform:scale(1.12) rotate(12deg)}52%{opacity:.55;transform:scale(.8) rotate(16deg)}66%{opacity:1;transform:scale(1) rotate(22deg)}}"+
".cover.obk{background:var(--c1);color:#f0d38a;overflow:hidden}"+
".cover.obk::before{opacity:1!important;inset:0!important;background:linear-gradient(90deg,rgba(0,0,0,.25),transparent 16%,transparent 90%,rgba(0,0,0,.28)),var(--sk) center/100% 100% no-repeat!important}"+
".obk .spine{background:linear-gradient(180deg,transparent 0 15%,rgba(0,0,0,.55) 15%,#8a5c1c 15.6%,#ffe9a8 16.6%,#c9973f 17.8%,#6a4412 18.8%,rgba(0,0,0,.5) 19.4%,transparent 19.4% 33%,rgba(0,0,0,.55) 33%,#8a5c1c 33.6%,#ffe9a8 34.6%,#c9973f 35.8%,#6a4412 36.8%,rgba(0,0,0,.5) 37.4%,transparent 37.4% 62.6%,rgba(0,0,0,.55) 62.6%,#8a5c1c 63.2%,#ffe9a8 64.2%,#c9973f 65.4%,#6a4412 66.4%,rgba(0,0,0,.5) 67%,transparent 67% 80.6%,rgba(0,0,0,.55) 80.6%,#8a5c1c 81.2%,#ffe9a8 82.2%,#c9973f 83.4%,#6a4412 84.4%,rgba(0,0,0,.5) 85%,transparent 85%),linear-gradient(90deg,var(--c1),var(--c2) 42%,var(--c1) 100%)!important}"+
".obk .ram{position:absolute;z-index:2;left:calc(var(--u)*8.4);right:calc(var(--u)*1.2);top:calc(var(--u)*1.2);bottom:calc(var(--u)*1.2);border:calc(var(--u)*var(--cw)) solid transparent;border-image:var(--rm) var(--cs) stretch;filter:drop-shadow(0 calc(var(--u)*.7) calc(var(--u)*.8) rgba(0,0,0,.6));pointer-events:none}"+
".cover.back.obk .ram{left:calc(var(--u)*1.2);right:calc(var(--u)*8.4)}"+
".obk .okv{position:absolute;z-index:3;left:calc(var(--u)*8.4);right:calc(var(--u)*1.2);top:0;bottom:0}"+
".obk .okv>*{position:absolute!important;left:50%;top:var(--y);transform:translate(-50%,-50%)}"+
".cover.back.obk .okv{left:calc(var(--u)*1.2);right:calc(var(--u)*8.4)}"+
".obk .lt{display:block;height:auto;width:calc(var(--u)*var(--w));filter:drop-shadow(0 calc(var(--u)*.5) calc(var(--u)*.6) rgba(0,0,0,.65))}"+
".obk .orn2{display:block;height:auto;width:calc(var(--u)*var(--w));filter:drop-shadow(0 calc(var(--u)*.45) calc(var(--u)*.5) rgba(0,0,0,.6))}"+
".obk .nest{display:grid;place-items:center;padding:0!important;margin:0!important;background:none!important;box-shadow:none!important;border-radius:0!important}"+
".cover.obk .nest .medal{width:calc(var(--u)*var(--mw))!important;margin:0!important}"+
".cover.obk .nest .medal.star,.cover.obk .nest .medal.gs{height:auto!important}"+
".cover.obk .nest .medal.star img{filter:drop-shadow(0 calc(var(--u)*1) calc(var(--u)*1.3) rgba(0,0,0,.75))}"+
".cover.obk .nest .medal.star::after{display:none}"+
/* портретна рамка: диплом або грамота всередині */
".cover.obk .kadr{position:relative;width:calc(var(--u)*(var(--mw) + 5.6));aspect-ratio:688/937}"+
".cover.obk .kadr>.kr{position:absolute;inset:0;width:100%;height:100%;z-index:2;filter:drop-shadow(0 calc(var(--u)*.6) calc(var(--u)*.8) rgba(0,0,0,.65))}"+
".cover.obk .kadr .medal{position:absolute!important;left:5%;top:5.4%;width:89.8%!important;height:89.6%!important;max-width:none;transform:none!important;border-radius:0!important;box-shadow:none!important;aspect-ratio:auto!important;overflow:hidden}"+
".cover.obk .kadr .medal img{display:block;width:100%!important;height:100%!important;max-width:none;object-fit:fill!important;border-radius:0;transform:none!important;filter:none!important;clip-path:none!important}"+
/* камені на шкірі, перли й відблиск литих літер */
".obk .kam{position:absolute;z-index:2;width:calc(var(--u)*2.6);height:calc(var(--u)*2.6);margin:calc(var(--u)*-1.3);border-radius:50%;background:radial-gradient(circle,#fff 0 9%,rgba(255,130,150,.95) 20%,rgba(255,30,70,.4) 44%,transparent 70%);animation:obkKam 2.6s ease-in-out infinite}"+
".obk .ikr{position:absolute;z-index:5;width:calc(var(--u)*9);height:calc(var(--u)*9);margin:calc(var(--u)*-4.5);pointer-events:none;opacity:0;background:radial-gradient(circle,#fff 0 4%,rgba(255,236,180,.9) 9%,transparent 24%),linear-gradient(0deg,transparent 48.4%,#fff6d2 50%,transparent 51.6%),linear-gradient(90deg,transparent 48.4%,#fff6d2 50%,transparent 51.6%);-webkit-mask:radial-gradient(circle,#000 12%,transparent 68%);mask:radial-gradient(circle,#000 12%,transparent 68%);animation:obkIkr 5.6s ease-in-out infinite}"+
/* литі літери спалахують одна за одною, по золотій рамі перебігають іскри */
".obk .lt{animation:obkLt 6s ease-in-out infinite}.obk .lt+.lt,.obk .nest+.lt{animation-delay:1.1s}"+
"@keyframes obkLt{0%,58%,100%{filter:drop-shadow(0 calc(var(--u)*.5) calc(var(--u)*.6) rgba(0,0,0,.65)) brightness(1)}72%{filter:drop-shadow(0 calc(var(--u)*.5) calc(var(--u)*.6) rgba(0,0,0,.65)) brightness(1.45)}}"+
".obk .ikr.sm{width:calc(var(--u)*6);height:calc(var(--u)*6);margin:calc(var(--u)*-3);animation-duration:4.4s}"+
"@keyframes obkKam{0%,100%{opacity:.12;transform:scale(.55)}50%{opacity:1;transform:scale(1.05)}}"+
"@keyframes obkIkr{0%,100%{opacity:0;transform:scale(.15) rotate(0)}9%{opacity:1;transform:scale(1) rotate(28deg)}22%{opacity:0;transform:scale(.25) rotate(50deg)}}"+
/* мерехтіння каменів на Орденах у книзі — яскравіше */
".obk .medal .gem{filter:drop-shadow(0 0 calc(var(--u)*.9) #fff)}"+
/* золоті краї книги */
".block .gilt{background:linear-gradient(180deg,#fff1b8,#f3c95f 12%,#d9992f 30%,#ffe89e 48%,#e0a43a 66%,#fff0b4 80%,#c98a28)!important;box-shadow:inset 0 0 0 1px rgba(255,240,180,.5)!important;filter:none!important;opacity:1!important}"+
".block .gilt::before{mix-blend-mode:normal!important;opacity:1!important;background:repeating-linear-gradient(90deg,rgba(255,252,220,.4) 0 calc(var(--u)*.22),rgba(158,98,16,.34) calc(var(--u)*.4) calc(var(--u)*.55),rgba(255,252,220,.4) calc(var(--u)*.72))!important}"+
".block .base{box-shadow:none!important}.board{box-shadow:0 calc(var(--u)*3) calc(var(--u)*7) rgba(0,0,8,.6)!important;background:linear-gradient(180deg,var(--c2),var(--c1))!important}.tilt .board.r{box-shadow:calc(var(--u)*4) calc(var(--u)*8) calc(var(--u)*11) rgba(0,0,8,.65)!important}"+
".block .gilt::after{background:linear-gradient(115deg,transparent 38%,rgba(255,255,240,.95) 49%,transparent 60%);background-size:300% 100%;opacity:1!important}"+
/* золота кромка на кожній сторінці всередині */
".face.paper .pg::after,.sf .paper .pg::after,.face.endp>.zk,.endp .zk{content:'';position:absolute;z-index:6;pointer-events:none;inset:0;border:0 solid transparent;border-image:linear-gradient(180deg,#fff1b8,#e2a93f 14%,#b87a20 34%,#ffe89e 52%,#cf9030 72%,#fff0b4 88%,#c98a28) 1;filter:drop-shadow(0 0 calc(var(--u)*.35) rgba(150,95,20,.55))}"+
".paper.front .pg::after{border-width:calc(var(--u)*.9) calc(var(--u)*1.15) calc(var(--u)*.9) 0}.paper.back .pg::after{border-width:calc(var(--u)*.9) 0 calc(var(--u)*.9) calc(var(--u)*1.15)}.single .paper .pg::after{border-width:calc(var(--u)*.9) calc(var(--u)*1.2) calc(var(--u)*.9) 0}"+
/* шапка: усі кнопки вміщуються на вузькому телефоні */
"@media(max-width:430px){body.emb-ico .bar{gap:4px;padding-left:8px;padding-right:8px}body.emb-ico .bar .ib{min-width:0;width:40px;padding:0}body.emb-ico .bar .lng button{min-width:38px;padding:0 6px}body.emb-ico .bar a.back{padding-right:0;gap:0}body.emb-ico .bar a.embl{margin:0;width:40px}.bar .sp{min-width:0}}"+
/* книга на весь екран: менший нахил — більша книга */
"body:not(.og).single.tilt .viewport{transform:rotateX(8deg) rotateZ(-2deg) scale(.95)!important}body:not(.og).tilt .viewport{transform:translateY(calc(var(--u)*-.6)) rotateX(12deg) rotateZ(-4deg) scale(.97)!important}"+
/* підказка — внизу, над кнопками, і напису обкладинки не закриває */
".hint{top:auto!important;bottom:calc(56px + env(safe-area-inset-bottom))!important;width:max-content;max-width:calc(100vw - 8px);white-space:nowrap;font-size:clamp(9.5px,2.95vw,13px)!important;padding:6px 12px!important}";
/* книга Дев'яти Муз має власні назви частин (f…): ті самі золоті краї; обкладинка — шар .obkm поверх сторінки */
css+=css.split("}").filter(function(r){return /^\.(block|tilt \.board|board)/.test(r)}).join("}").replace(/\.block/g,".fblock").replace(/\.board/g,".fboard")+"}"+
 ".obkm{position:absolute!important;inset:0;z-index:5!important;--u:4.6px;overflow:hidden;background:linear-gradient(90deg,var(--c1),var(--c2) 60%)}.obkm .spine{position:absolute;top:0;bottom:0;left:0;width:calc(var(--u)*7);z-index:1}"+
 ".obkm .nest{width:calc(var(--u)*var(--mw))}.obkm .nest .medal{display:block;width:100%}.fb .obkm .nest .orb{width:100%!important;margin:0!important;max-width:none}.fb .obkm .rays{display:none}"+
 ".fb .paperf .page{box-shadow:inset 0 0 0 4px #dba544,inset 0 0 0 5px rgba(140,90,24,.35),inset 0 0 7px 3px rgba(255,226,140,.8)}"+
 "@media(max-width:400px){.compact .alang button{width:29px!important;font-size:10.5px!important}.compact .fbar{padding-left:6px!important;padding-right:6px!important}.compact .fbar .fib,.compact .fbar #lyre{width:34px!important;height:40px!important;flex:none!important}.compact .fbar a.tosite,.compact .fbar a.embl,.compact .fbar select{width:38px!important;min-width:38px!important;flex:none!important}}"+
 ".fb .bcover{background:var(--sk) center/100% 100% no-repeat!important}"+
 "@media screen{.fvp.tilt{transform:translateY(calc(var(--u)*-.6)) rotateX(12deg) rotateZ(-4deg) scale(.97)!important}.single .fvp.tilt{transform:rotateX(8deg) rotateZ(-2deg) scale(.95)!important}}"+
 ".fhint{top:auto!important;bottom:calc(56px + env(safe-area-inset-bottom))!important;width:max-content;max-width:calc(100vw - 8px)!important;white-space:normal;text-align:center;text-wrap:balance;line-height:1.25!important;font-size:clamp(9.5px,2.95vw,13px)!important;padding:6px 12px!important}";
css+=".obk .artv>.obv{position:absolute;inset:0;width:100%;height:100%;object-fit:fill;pointer-events:none;background:none}.obk .artv>.obv::-webkit-media-controls{display:none!important}.obk .artv>.obs,.obk .artv>.obb{position:absolute;pointer-events:none;mix-blend-mode:screen;transition:opacity 1.2s}.obk .artv>.obs{left:0;right:0;height:46%;top:var(--sy);margin-top:-39%;background:radial-gradient(closest-side,rgba(255,190,90,.75),rgba(230,130,50,.35) 55%,transparent);animation:obkSia 4.5s ease-in-out infinite}.obk .artv>.obb{inset:0;background:linear-gradient(115deg,transparent 42%,rgba(255,220,140,.3) 50%,transparent 58%) no-repeat;background-size:300% 100%;display:none}.obk .artv.ide>.obs,.obk .artv.ide>.obb{opacity:0!important;animation:none}@keyframes obkSia{0%,100%{opacity:.1}50%{opacity:1}}@keyframes obkBl{from{background-position:110% 0}to{background-position:-10% 0}}";
/* жива обкладинка (поле v у K → assets/oblozhka/art-<ключ>.mp4): сама запускається й іде по колу; без відео лишається малюнок */
/* поки відео вантажиться, обкладинка вже живе: сяйво (.obs) і відблиск (.obb) без завантаження; якщо телефон забороняє відео — рухомий малюнок zhyva-<ключ>.webp, його заборонити не можна */
function zapas(v){if(v._z)return;v._z=1;var i=new Image();i.className="obv";i.alt="";i.onload=function(){if(v.parentNode&&v.paused)v.parentNode.insertBefore(i,v.nextSibling).parentNode.classList.add("ide")};i.src=v.getAttribute("data-z")}
function hraj(){document.querySelectorAll("video.obv").forEach(function(v){v.muted=true;
 if(!v.paused&&v.currentTime>.2){v.parentNode.classList.add("ide");var n=v.nextElementSibling;if(n&&n.tagName==="IMG")n.remove();return}
 if(v.paused&&!document.hidden){var p=v.play();if(p&&p.catch)p.catch(function(e){if(e&&(e.name==="NotAllowedError"||e.name==="NotSupportedError"))zapas(v)})}})}
setInterval(hraj,700);["touchstart","click","visibilitychange"].forEach(function(e){document.addEventListener(e,hraj,{passive:true})});
css+=".cover.obk .zhy{background:linear-gradient(#35567d,#35567d) 0 0/100% 12% no-repeat,#5a4634;overflow:hidden}.cover.obk .zhy>.obv{top:5.5%;object-fit:cover;object-position:50% 0;background:var(--sk) 50% 0/cover no-repeat}.cover.obk .zhy::after{content:'';position:absolute;inset:0;background:linear-gradient(rgba(30,10,4,.62),rgba(30,10,4,.34) 20%,transparent 29%,transparent 66%,rgba(30,10,4,.62) 80%,rgba(30,10,4,.8))}";
css+=".obk .artv>.nest+.lt[src*='hip-']{padding:calc(var(--u)*3) calc(var(--u)*4);box-sizing:content-box;background:radial-gradient(closest-side,rgba(28,2,6,.92),rgba(28,2,6,.72) 60%,transparent)}";
var st=document.createElement("style");st.textContent=css;document.head.appendChild(st);
function u(n){return D+n+".webp"+V}
function img(n,c,w,y){return '<img class="'+c+'" style="--w:'+w+';--y:'+y+'%" src="'+u(n)+'" alt="">'}
var RAM=[[5,31],[95,24],[33,3.6],[95.4,52],[4.6,58],[66,3.4],[5,78],[95,73],[37,96.6],[68,96.4]];
function art(k,l,m,bk){
 var q=K[k],o=window.OBKM[k],e=q.w||[62,56,46],B=function(b,n,w,y){return b?img(n,"lt",w,y||(b[2]+b[3])/2):""};
 var mw=o.m[2]*.934,med=o.kadr?'<div class="kadr">'+m+'<img class="kr" src="'+u("kadr-velich")+'" alt=""></div>':m;
 if(o.kadr)mw=q.km||43;
 return '<i class="spine"></i><div class="artv">'+(q.v&&!bk?'<video class="obv" data-z="'+D+'zhyva-'+k+'.webp?v='+q.v+'" autoplay muted loop playsinline webkit-playsinline preload="auto" disablepictureinpicture aria-hidden="true"><source src="'+D+'art-'+k+'.webm?v='+q.v+'" type="video/webm; codecs=av01.0.05M.08"><source src="'+D+'art-'+k+'.mp4?v='+q.v+'" type="video/mp4"></video><i class="obs" style="--sy:'+o.m[1]+'%"></i><i class="obb"></i>':'')+
  (o.zir||[]).map(function(z,i){return '<i class="zz'+(z[3]>.9?" b":"")+'" style="left:'+z[0]+'%;top:'+z[1]+'%;--z:'+ZIR[z[2]]+';--k:'+z[3]+';--t:'+(2.2+(i*37%29)/10).toFixed(1)+'s;animation-delay:-'+(i*53%47/10).toFixed(1)+'s"></i>'}).join("")+
  (bk?"":B(o.t1,k+"-"+l+"-1",e[0]))+'<div class="nest" style="--mw:'+mw.toFixed(1)+';--y:'+o.m[1]+'%">'+med+"</div>"+(bk?"":B(o.t2,k+"-"+l+"-2",e[1],q.y2))+
  (o.org||q.org?img((q.og?k+"-":"")+"org-"+l,"lt",e[2],o.org?(o.org[2]+o.org[3])/2:q.org):"")+
  (o.kam||[]).map(function(p,i){return k==="velich"?'<i class="kam" style="left:'+p[0]+'%;top:'+p[1]+'%;animation-delay:'+(-i*.71).toFixed(2)+'s"></i>':'<i class="ikr" style="left:'+p[0]+'%;top:'+p[1]+'%;animation-delay:'+(i*.83%5.6).toFixed(2)+'s"></i>'}).join("")+RAM.map(function(p,i){return '<i class="ikr sm" style="left:'+p[0]+'%;top:'+p[1]+'%;animation-delay:'+(i*1.7%4.4).toFixed(2)+'s"></i>'}).join("")+"</div>";
}
/* zh — відео на всю обкладинку (без круглого вікна): золота рама поверх, назва на небі й фронтоні, обличчя відкрите */
function zhy(k,l,q){var y=q.y,w=q.w,b=D+q.zh.replace("../../","../../");
 return '<i class="spine"></i><div class="artv zhy ide" style="--sk:url('+D+'art-'+k+'.webp?v='+q.v+')"><video class="obv" data-z="'+D+'zhyva-'+k+'.webp?v='+q.v+'" src="'+b+'.mp4?v=1" autoplay muted loop playsinline webkit-playsinline preload="auto" disablepictureinpicture aria-hidden="true"></video></div><i class="ram"></i><div class="okv">'+img(k+"-"+l+"-1","lt",w[0],y[0])+img(k+"-"+l+"-2","lt",w[1],y[2])+"</div>"+ikr([[15,7.5],[92.5,7.5],[92.5,92.5],[15,92.5]])}
function vars(k,q){if(q.art)return "--sk:url("+u("art-"+k)+");--c1:"+q.c[0]+";--c2:"+q.c[1];return "--sk:url("+u("shkira-"+k)+");--rm:url("+u("rama-"+q.r)+");--cs:"+Math.round(COR[q.r]*12.4)+";--cw:"+(COR[q.r]*.904).toFixed(2)+";--c1:"+q.c[0]+";--c2:"+q.c[1]+";--mw:"+q.m}
function ikr(a){return a.map(function(p,i){return '<i class="ikr" style="left:'+p[0]+'%;top:'+p[1]+'%;animation-delay:'+(i*1.3+.6)+'s"></i>'}).join("")}
function mdl(q,m){return q.kadr?'<div class="kadr">'+m+'<img class="kr" src="'+u("kadr-velich")+'" alt=""></div>':m}
window.OBK={
 K:K,
 cls:function(k){return "obk"+(K[k].art?" art":"")},
 style:function(k){return vars(k,K[k])},
 front:function(k,l,m){if(K[k].art)return art(k,l,m);var q=K[k],y=q.y||[20,50,73.5,83.5,91],w=q.w||[62,48,50];if(q.zh)return zhy(k,l,q);return '<i class="spine"></i><i class="ram"></i>'+(q.st||[]).map(function(p,i){return '<i class="kam" style="left:'+p[0]+'%;top:'+p[1]+'%;animation-delay:'+(-i*.71).toFixed(2)+'s"></i>'}).join("")+
  '<div class="okv">'+img(k+"-"+l+"-1","lt",w[0],y[0])+'<div class="nest" style="--y:'+y[1]+'%">'+mdl(q,m)+"</div>"+img(k+"-"+l+"-2","lt",w[1],y[2])+(q.o?img("orn-"+q.o[0],"orn2",q.o[1],y[3]):"")+(k==="akademiia"?"":img("org-"+l,"lt",w[2],y[4]))+"</div>"+ikr([[15,7.5],[92.5,7.5],[92.5,92.5],[15,92.5]].concat(q.kr?[[50,82],[57.5,81.500]]:[]))},
 back:function(k,l,m){if(K[k].art)return art(k,l,m,1);var q=K[k],a=k==="akademiia";return '<i class="spine"></i><i class="ram"></i><div class="okv">'+(q.o?img("orn-"+q.o[0],"orn2",q.o[1]*1.15,46):"")+(a?"":img("org-"+l,"lt",56,q.o?60:0))+"</div>"},
 /* пропорція сторінки: на вузькому екрані вища, щоб книга була якомога більшою */
 ratio:function(w,h){return Math.max(1.414,Math.min(1.667,h/w))}
};
})();
