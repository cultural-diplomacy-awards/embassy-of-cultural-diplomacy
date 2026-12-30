/* Живі обкладинки: відео грає саме, без натискання, по колу й без звуку; поза екраном відпочиває */
(function(){
var io="IntersectionObserver"in window?new IntersectionObserver(function(l){l.forEach(function(x){x.target._on=x.isIntersecting;go(x.target)})},{rootMargin:"120% 0px"}):null;
function go(v){v.muted=true;if(!document.hidden&&(v._on||!io)){if(v.paused){var p=v.play();p&&p.catch(function(){})}}else v.pause()}
function all(){document.querySelectorAll("video.lv").forEach(function(v){if(!v._s){v._s=1;v.muted=true;v.loop=true;v.playsInline=true;io&&io.observe(v)}go(v)})}
all();new MutationObserver(all).observe(document.documentElement,{childList:true,subtree:true});
document.addEventListener("visibilitychange",all);["pointerdown","touchend"].forEach(function(e){addEventListener(e,all,true)});
var s=document.createElement("style");s.textContent="video.lv{pointer-events:none}video.lv::-webkit-media-controls,video.lv::-webkit-media-controls-start-playback-button{display:none!important}";document.head.appendChild(s);
})();
(function(){if(window.__ruh)return;var c=document.currentScript,s=document.createElement("script");s.src=new URL("../../assets/ruh.js?v=1",c.src).href;document.head.appendChild(s)})();
