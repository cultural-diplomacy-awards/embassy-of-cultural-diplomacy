window.OV_T={uk:{title:"Всесвітній Орден Зірки «Велич Жінки України»",name:"Вкажіть ім’я та прізвище кандидатки.",contact:"Вкажіть телефон або email для зв’язку.",ok:"Підтвердьте згоду на публікацію даних і фото.",wait:"Надсилаємо…",done:"Дякуємо! Кандидатуру надіслано організаторам.",fail:"Не вдалося надіслати автоматично. Скопіюйте текст нижче й надішліть на grin_baron@ukr.net."},
en:{title:"World Order of the Star “Greatness of the Woman of Ukraine”",name:"Please enter the candidate’s first name and surname.",contact:"Please enter a phone number or email for contact.",ok:"Please confirm consent to the publication of data and photographs.",wait:"Sending…",done:"Thank you! The nomination has been sent to the organizers.",fail:"It could not be sent automatically. Please copy the text below and send it to grin_baron@ukr.net."}};
{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],root=document.documentElement;
let lang='uk',tab=0;
// ---- номінації (nominations.js)
function noms(){const D=OV_NOM[lang];
  $('#tabs').innerHTML=D.C.map((c,i)=>`<button role="tab" aria-selected="${i===tab}">${c[0]}</button>`).join('');
  $('#noms').innerHTML=D.C[tab][1].map(n=>`<li><b>${n[0]}</b><span>${n[1]}</span></li>`).join('')}
function lists(){const D=OV_NOM[lang],open=$$('#spec details').map(d=>d.open),k=$('#f-nom').selectedIndex;
  $('#spec').innerHTML=D.S.map((g,i)=>`<details${open[i]?' open':''}><summary>${g[0]}</summary><ul>${g[1].map(x=>`<li>${x}</li>`).join('')}</ul></details>`).join('');
  $('#f-nom').innerHTML=D.C.map(c=>[c[0],c[1].map(n=>n[0])]).concat(D.S).map(g=>`<optgroup label="${g[0]}">${g[1].map(x=>`<option>${x}</option>`).join('')}</optgroup>`).join('');if(k>0)$('#f-nom').selectedIndex=k}
$('#tabs').onclick=e=>{const b=e.target.closest('button');if(b){tab=[...b.parentNode.children].indexOf(b);noms();$('#tabs').children[tab].focus({preventScroll:true})}};
// ---- журнал «РИТМ»: вантажиться, коли до нього догортали; мова змінюється на тій самій сторінці
const mf=$('#mag');let mu='uk',near=false;
function mag(u){mu=u;$('[data-mag]').href='../rytm/?lang='+u;if(!near)return;
  const b=mf.contentDocument&&mf.contentDocument.querySelector('.lng [data-l='+u+']');if(b)b.click();else mf.src='../rytm/?lang='+u}
{const o=new IntersectionObserver(e=>{if(e.some(x=>x.isIntersecting)){o.disconnect();near=true;mf.src='../rytm/?lang='+mu}},{rootMargin:'900px 0px'});o.observe(mf)}
// ---- мова: перемикається на місці
function setLang(l){lang=l;const en=l==='en',u=en?'en':'uk';root.dataset.lang=l;mag(u);root.lang=u;document.title=OV_T[l].title;
  $$('[data-alm]').forEach(a=>a.href='../velich-zhinky-ukrainy/orden-knyha/?lang='+u);$('[data-cv]').src='../embassy/biblioteka/covers/velich-order-'+u+'.webp?v=7';
  $$('[data-emb]').forEach(a=>a.href='../embassy/'+(en?'?lang=en':''));$$('[data-prize]').forEach(a=>a.href='../velich-zhinky-ukrainy/'+(en?'?lang=en':''));
  $$('[data-q]').forEach(a=>a.href=a.getAttribute('href').split('?')[0]+(en?'?lang=en':''));
  $$('[data-set]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.set===u));$('#msg').textContent='';noms();lists();
  if(l!=='sky')try{localStorage.setItem('kd-lang',l)}catch{}}
$$('[data-set]').forEach(b=>b.onclick=()=>setLang(b.dataset.set));
// ---- промені розходяться з-за Ордена; з кожною новою таємницею спалах і свій колір
{const c=$('#rays'),x=c.getContext('2d'),arts=$$('.steps article');let act=-1,on=false,last=0,t=0,col=[255,226,160],to=col.slice(),burst=0,S=0;
const look=()=>{const m=innerHeight*(innerWidth>860?.55:.78);let k=-1;arts.forEach((a,i)=>{if(a.getBoundingClientRect().top<m)k=i});if(k!==act){act=k;to=(k<0?'255,226,160':arts[k].dataset.ray).split(',').map(Number);burst=1}};
addEventListener('scroll',look,{passive:true});look();
const size=()=>{S=c.width=c.height=Math.min(900,Math.round(c.clientWidth*Math.min(1.5,devicePixelRatio||1)))};size();addEventListener('resize',size);
const N=44,B=Array.from({length:N},(_,i)=>({a:(i+Math.random()*.7)/N*Math.PI*2,w:.012+Math.random()*.03,v:.16+Math.random()*.2,p:Math.random(),l:.42+Math.random()*.38}));
const P=Array.from({length:60},()=>({a:Math.random()*6.283,p:Math.random(),v:.1+Math.random()*.22,z:.6+Math.random()*1.5}));
const wedge=(a,w,r0,r1,o)=>{if(r1<=r0||o<=0)return;const g=x.createRadialGradient(0,0,r0,0,0,r1),k=col.map(Math.round).join();g.addColorStop(0,`rgba(${k},0)`);g.addColorStop(.35,`rgba(${k},${o})`);g.addColorStop(1,`rgba(${k},0)`);x.fillStyle=g;x.beginPath();x.moveTo(Math.cos(a-w*.35)*r0,Math.sin(a-w*.35)*r0);x.lineTo(Math.cos(a-w)*r1,Math.sin(a-w)*r1);x.lineTo(Math.cos(a+w)*r1,Math.sin(a+w)*r1);x.lineTo(Math.cos(a+w*.35)*r0,Math.sin(a+w*.35)*r0);x.fill()};
const draw=dt=>{t+=dt;burst=Math.max(0,burst-dt*.55);col=col.map((v,i)=>v+(to[i]-v)*Math.min(1,dt*2.2));const R=S/2,sp=1+burst*1.6;
  x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,S,S);x.translate(R,R);x.globalCompositeOperation='lighter';
  const k=col.map(Math.round).join(),g=x.createRadialGradient(0,0,0,0,0,R*.75);g.addColorStop(0,`rgba(${k},${.42+.3*burst})`);g.addColorStop(.5,`rgba(${k},.13)`);g.addColorStop(1,`rgba(${k},0)`);x.fillStyle=g;x.fillRect(-R,-R,S,S);
  for(let i=0;i<16;i++){const a=i*Math.PI/8+t*.07;wedge(a,i%2?.03:.055,R*.12,R*(i%2?.78:.96)*(.88+.12*Math.sin(t*1.1+i*2)),.2+.16*burst)}
  for(const b of B){b.p+=dt*b.v*sp;if(b.p>1)b.p-=1;const q=b.p,r=R*(.16+.84*q);wedge(b.a+t*.03,b.w,r,Math.min(R,r+R*b.l),Math.sin(Math.PI*q)*(.62+.35*burst))}
  x.fillStyle=`rgb(${k})`;for(const p of P){p.p+=dt*p.v*sp;if(p.p>1){p.p-=1;p.a=Math.random()*6.283}const r=R*(.2+.78*p.p);x.globalAlpha=Math.sin(Math.PI*p.p);x.beginPath();x.arc(Math.cos(p.a)*r,Math.sin(p.a)*r,p.z*S/620,0,7);x.fill()}x.globalAlpha=1};
new IntersectionObserver(e=>on=e[e.length-1].isIntersecting).observe(c);
(function f(n){requestAnimationFrame(f);if(!on||n-last<30)return;const dt=Math.min(.06,(n-last)/1000);last=n;draw(dt)})(0)}
// ---- іскри на обкладинці
[[7,30,34],[16,62,22],[44,17,26],[53,72,30],[93,24,30],[88,70,40],[72,12,24],[97,50,20],[30,88,26]].forEach(([x,y,z],i)=>{const g=document.createElement('i');g.className='gem';g.style.cssText=`left:${x}%;top:${y}%;--z:${z}px;--d:${3.6+i%4*.9}s;--l:${-i*1.3}s`;$('#top').append(g)});
// ---- рубіновий глянцевий шовк
{const c=$('#silk'),g=c.getContext('webgl',{alpha:false,antialias:false,powerPreference:'low-power'});
if(g){const sh=(t,s)=>{const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);return o},p=g.createProgram();
g.attachShader(p,sh(g.VERTEX_SHADER,'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}'));
g.attachShader(p,sh(g.FRAGMENT_SHADER,`precision highp float;uniform vec2 R;uniform float t;
float h(vec2 p){p=mat2(.82,-.57,.57,.82)*p;float w=0.;for(int i=0;i<4;i++){float f=float(i);p+=vec2(.42*sin(p.y*1.35+t*.21+f*1.7),.34*cos(p.x*1.15-t*.17+f*2.3));}
w=sin(p.x*2.1+.6*sin(p.y*.9))*.5+.28*sin(p.x*4.3+p.y*1.2+t*.12)+.1*sin(p.x*9.-p.y*2.);return w;}
void main(){vec2 u=(gl_FragCoord.xy-.5*R)/min(R.x,R.y)*1.75;float e=.012,a=h(u);vec3 n=normalize(vec3((a-h(u+vec2(e,0.)))/e,(a-h(u+vec2(0.,e)))/e,2.3));
vec3 l=normalize(vec3(-.45,.7,.75)),l2=normalize(vec3(.8,-.15,.55));float d=max(dot(n,l),0.),s=pow(max(dot(reflect(-l,n),vec3(0.,0.,1.)),0.),26.),s2=pow(max(dot(reflect(-l2,n),vec3(0.,0.,1.)),0.),12.),fr=pow(1.-n.z,2.5);
vec3 c=mix(vec3(.10,.0,.035),vec3(.72,.03,.19),d*d*1.2);c+=vec3(1.,.52,.60)*s*.85+vec3(.75,.08,.30)*s2*.5+vec3(.55,.10,.24)*fr*.35;c*=1.-.22*length(u)*.5;
gl_FragColor=vec4(pow(c,vec3(.92)),1.);}`));
g.linkProgram(p);if(g.getProgramParameter(p,g.LINK_STATUS)){g.useProgram(p);g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);g.enableVertexAttribArray(0);g.bindAttribLocation(p,0,'a');const loc=g.getAttribLocation(p,'a');g.enableVertexAttribArray(loc);g.vertexAttribPointer(loc,2,g.FLOAT,false,0,0);
const uR=g.getUniformLocation(p,'R'),uT=g.getUniformLocation(p,'t');let on=true,last=-99;
const size=()=>{const k=Math.min(1,900/Math.max(c.clientWidth,c.clientHeight));c.width=c.clientWidth*k;c.height=c.clientHeight*k;g.viewport(0,0,c.width,c.height);last=-99};size();addEventListener('resize',size);
new IntersectionObserver(e=>on=e[e.length-1].isIntersecting).observe(c);
(function f(n){requestAnimationFrame(f);if(!on||n-last<32)return;last=n;g.uniform2f(uR,c.width,c.height);g.uniform1f(uT,n/1000+8);g.drawArrays(g.TRIANGLES,0,3)})(0)}else c.remove()}else c.remove()}
// ---- кандидатура
$('#form').onsubmit=async e=>{e.preventDefault();const t=OV_T[lang],m=$('#msg'),v=i=>$('#f-'+i).value.trim(),b=$('#send');
  for(const i of['name','contact'])if(!v(i)){m.textContent=t[i];$('#f-'+i).focus();return}
  if(!$('#f-ok').checked){m.textContent=t.ok;return}
  const o=$('#f-nom').selectedIndex,all=OV_NOM.uk.C.flatMap(c=>c[1].map(n=>c[0]+': '+n[0])).concat(OV_NOM.uk.S.flatMap(g=>g[1]));
  const d={_subject:'Кандидатура на Орден Зірки «Велич Жінки України»: '+v('name'),_template:'table',_captcha:'false','Кандидатка':v('name'),'Місто, країна':v('city')||'не вказано','Номінація':all[o],'Досягнення':v('about')||'не вказано','Контакт':v('contact'),'Згода на публікацію даних і фото':'Так, надано '+new Date().toLocaleString('uk-UA')};
  $('#out').hidden=true;b.disabled=true;m.textContent=t.wait;
  try{const r=await fetch('https://formsubmit.co/ajax/grin_baron@ukr.net',{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify(d)});if(!r.ok)throw 0;m.textContent=t.done;e.target.reset()}
  catch{m.textContent=t.fail;$('#out').textContent=Object.entries(d).filter(x=>x[0][0]!=='_').map(x=>x.join(': ')).join('\n');$('#out').hidden=false}
  b.disabled=false};
let s;try{s=localStorage.getItem('kd-lang')}catch{}const q=new URLSearchParams(location.search).get('lang');if(q)s=q==='uk'?'uk':'en';
setLang(s==='en'?'en':'uk');
starTap({mark:'#top .order',key:'ovSky',base:'sky',file:'ad-astra.js?v=202612280330',ready:()=>window.AD_ASTRA?AD_ASTRA():false,langs:'.lang',get:()=>lang,set:setLang});
}
