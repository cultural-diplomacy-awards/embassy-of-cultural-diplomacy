/* Полиця «Журнали» на фасаді Посольства, одразу під альманахами (#mags). Обкладинки — zhurnaly/covers/<cv>-uk|en.webp.
   Новий журнал — додати рядок тут і в MAGS у zhurnaly/index.html. Назва литими літерами (assets/lyti) мовою сайту. */
(function(){
var M=[["mytsi","../mytsi-ukrainy/","«Митці України»","Artists of Ukraine"],["salon","../svitskyi-salon/","«Світський салон»","Society Salon"],["chas","../chas-nastav/","«Час настав»","The Time Has Come"],["grandy","../zhurnal-grandy-odesy/","«Гранди Одеси»","Grandees of Odesa"],["arkadiia","../akademiia/zhurnal/","«Академія Аркадія»","Academy Arcadia"],["kulturna","../kulturna-dyplomatiia/","«Культурна дипломатія»","Cultural Diplomacy"],["zlatotvir","../zlatotvir/","«Златотвір»","Zlatotvir"],["rytm","../rytm/","«Ритм»","Rytm"],["hippokrat","../hippokrat/","«Гіппократ»","Hippocrates"]];
var T={uk:"Журнали",crh:"Mecmualar",en:"Magazines",de:"Zeitschriften",fr:"Magazines",es:"Revistas",it:"Riviste",pt:"Revistas",pl:"Czasopisma",nl:"Tijdschriften",ro:"Reviste","ro-MD":"Reviste",cs:"Časopisy",tr:"Dergiler",ka:"ჟურნალები",hy:"Ամսագրեր",he:"מגזינים",ar:"المجلات",hi:"पत्रिकाएँ",zh:"杂志","zh-TW":"雜誌",ja:"雑誌",ko:"잡지",no:"Magasiner",fi:"Aikakauslehdet",sv:"Tidskrifter",bg:"Списания",hu:"Folyóiratok",az:"Jurnallar",lt:"Žurnalai",lv:"Žurnāli",et:"Ajakirjad",da:"Magasiner",sk:"Časopisy",el:"Περιοδικά",hr:"Časopisi",sl:"Revije",ga:"Irisí",mt:"Rivisti",lb:"Zäitschrëften",ca:"Revistes",is:"Tímarit",sq:"Revista",mk:"Списанија",bs:"Časopisi",cnr:"Časopisi"};
var box=document.getElementById("mags"),h=document.getElementById("magsH");if(!box||!h)return;
function upd(){
  var l=document.documentElement.lang||"uk",c=l==="uk"||l==="ru"?"uk":"en",t=T[l]||T[l.slice(0,2)]||T.en;
  if(window.Sky&&Sky.live)t=Sky.tr(t);
  if(h.textContent!==t)h.textContent=t;
  if(box.dataset.c===c)return;box.dataset.c=c;
  box.innerHTML=M.map(function(m){var n=c==="uk"?m[2]:m[3];return '<div class="mg"><a href="'+m[1]+'?lang='+c+'" aria-label="'+n+'"><span class="pp"><video class="lv" src="zhurnaly/covers/'+m[0]+'-'+c+'.mp4?v=4" poster="zhurnaly/covers/'+m[0]+'-'+c+'.webp?v=4" width="552" height="920" autoplay muted loop playsinline disablepictureinpicture preload="metadata" aria-label="'+n+'"></video><i></i></span></a></div>'}).join("");
}
upd();new MutationObserver(upd).observe(document.documentElement,{attributes:true,attributeFilter:["lang"]});
})();
