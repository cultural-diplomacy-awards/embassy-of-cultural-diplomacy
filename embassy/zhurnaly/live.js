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
/* На полиці під відео лежить картинка обкладинки, а відео проступає лише з першим справжнім кадром: чорних обкладинок не буває */
(function(){
var c=document.createElement("canvas");c.width=c.height=8;var g=c.getContext("2d",{willReadFrequently:true});
function vydno(v){if(v.readyState<2||v.paused||v.currentTime<.05)return false;try{g.drawImage(v,0,0,8,8);for(var d=g.getImageData(0,0,8,8).data,i=0;i<256;i+=4)if(d[i]+d[i+1]+d[i+2]>60)return true}catch(e){}return false}
function pid(){document.querySelectorAll(".pp>video.lv[poster]").forEach(function(v){
 if(!v._pid){v._pid=1;var i=new Image();i.alt="";i.src=v.getAttribute("poster");v.parentNode.insertBefore(i,v);v.style.opacity=0}
 var o=vydno(v)?"1":"0";if(v.style.opacity!==o)v.style.opacity=o})}
pid();setInterval(pid,400);
})();
