/* Рух одразу: щойно жива картинка потрапляє на екран, камера плавно від'їжджає від неї, а перші миті йдуть жвавіше,
   щоб рух було видно навіть під час гортання. Щоразу, коли гість повертається до картинки, рух повторюється.
   Підключається сам із live.js, autovideo.js і журналів; для окремої картинки: <video data-ruh>. */
(function(){
if(window.__ruh||!("IntersectionObserver"in window)||matchMedia("(prefers-reduced-motion:reduce)").matches)return;window.__ruh=1;
var SEL="video.lv,video.live,video.lvv,video[data-auto],video[data-ruh]",LIVE="video.lv,video.live,video.lvv,video[data-ruh]",Z=1.2,T=2600,
VB=!!(window.CSS&&CSS.supports&&CSS.supports("object-view-box","inset(1%)"));
/* найжвавіша мить короткого відео, секунди */
var PEAK={"rytm":2,"zlatotvir":1,"arkadiia":1.5};
function cam(el){
  if(!el.animate)return;if(el._ra)el._ra.cancel();
  var ox=.5,oy=.35,fr=[],r=parseFloat(getComputedStyle(el).borderTopLeftRadius)||0,i,s,k,ins;
  for(i=0;i<=8;i++){s=1+(Z-1)*(1-i/8);k=(1-1/s)*100;ins="inset("+[k*oy,k*(1-ox),k*(1-oy),k*ox].map(function(n){return n.toFixed(3)+"%"}).join(" ");
    fr.push(VB?{objectViewBox:ins+")"}:{scale:String(s),transformOrigin:"50% 35%",clipPath:ins+" round "+(r/s).toFixed(2)+"px)"})}
  el._ra=el.animate(fr,{duration:T,easing:"cubic-bezier(.22,.5,.3,1)"})}
function peak(v){
  if(v._pk)return;var m=/covers\/([a-z]+)-/.exec(v.currentSrc||""),t=m&&PEAK[m[1]];if(!t)return;v._pk=1;
  for(var b=v.buffered,i=0;i<b.length;i++)if(b.start(i)<=t&&b.end(i)>t+1&&v.currentTime<t){v.currentTime=t;return}}
function come(v){
  cam(v);var p=v.previousElementSibling;if(p&&p.tagName==="PICTURE")p=p.querySelector("img");if(v.readyState<2&&p&&p.tagName==="IMG")cam(p);
  if(v.matches(LIVE)&&v.muted){peak(v);v.playbackRate=1.6;clearTimeout(v._rt);v._rt=setTimeout(function(){v.playbackRate=1},T+400)}}
var th=[];for(var i=0;i<=20;i++)th.push(i/20);
var io=new IntersectionObserver(function(l){l.forEach(function(e){var v=e.target;
  if(!e.isIntersecting){v._in=0;return}
  if(!v._in&&(e.intersectionRatio>=.35||e.intersectionRect.height>=innerHeight*.35)){v._in=1;come(v)}})},{threshold:th});
function all(){document.querySelectorAll(SEL).forEach(function(v){if(!v._ru){v._ru=1;/* у журналах сторінка оживає, коли її перегорнуто */if(v.matches("video.live")){v.addEventListener("play",function(){come(v)});if(!v.paused)come(v)}else io.observe(v)}})}
all();new MutationObserver(all).observe(document.documentElement,{childList:true,subtree:true});
})();
