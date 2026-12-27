/* «Гранди Одеси»: салют навколо диплома у «Відзнаках лауреата» та навколо відкритого диплома. Малює в canvas.fw, що видно на екрані. */
(function(){
const COL=[["#ffe9a8","#ffc94a"],["#fff6d8","#f4d68c"],["#8fe9ff","#2fb4e8"],["#ffb0a0","#ff5a4d"],["#c9b6ff","#8f6bff"],["#b8ffd9","#38d69a"]];
const R=(a,b)=>a+Math.random()*(b-a),S=new WeakMap();
const boom=(s,x,y,k)=>{const c=COL[Math.random()*COL.length|0],n=Math.round(R(46,64)),two=Math.random()<.4?COL[0]:c;
for(let i=0;i<n;i++){const a=i/n*6.283+R(-.05,.05),v=(i%3?R(.86,1):R(.4,.62))*k;s.p.push({x,y,a:x,b:y,u:Math.cos(a)*v,v:Math.sin(a)*v,l:1,d:R(.5,.72),c:(i%3?c:two)[i&1],w:R(1.3,2.2),t:Math.random()<.35})}
s.f.push({x,y,l:1,r:k*.42,c:c[0]})};
const step=(c,now)=>{let s=S.get(c);if(!s)S.set(c,s={p:[],r:[],f:[],n:0,t:now,W:0});
const W=c.clientWidth,H=c.clientHeight,d=Math.min(2,devicePixelRatio||1),x=c.getContext("2d");if(!W||!H)return;
if(s.W!==W||s.H!==H){s.W=W;s.H=H;c.width=W*d;c.height=H*d;x.setTransform(d,0,0,d,0,0)}
let dt=(now-s.t)/1000;s.t=now;if(dt>.4){s.p=[];s.r=[];s.f=[];s.n=0}dt=Math.min(dt,.04);
/* новий залп: по черзі ліворуч, праворуч і вгорі, щоб диплом не закривав вогнів */
if(now>s.n){s.n=now+R(420,900);s.i=(s.i||0)+1;const q=s.i%3,big=c.dataset.fw==="full",
X=q===0?R(.1,.22):q===1?R(.78,.9):R(.25,.75),Y=q===2?R(.1,.17):big?(Math.random()<.5?R(.09,.24):R(.76,.88)):R(.2,.66);
const tx=X*W,ty=Y*H,x0=tx+(W/2-tx)*.45;s.r.push({x0,y0:H*.97,tx,ty,l:0,d:R(.55,.8),k:Math.min(W,H)*R(.3,.46),a:x0,b:H*.97})}
x.globalCompositeOperation="destination-out";x.globalAlpha=1;x.fillStyle=`rgba(0,0,0,${1-Math.pow(.0012,dt)})`;x.fillRect(0,0,W,H);
x.globalCompositeOperation="lighter";x.lineCap="round";
s.r=s.r.filter(r=>{r.l+=dt/r.d;const e=1-(1-Math.min(1,r.l))**2,X=r.x0+(r.tx-r.x0)*e,Y=r.y0+(r.ty-r.y0)*e;x.globalAlpha=.8;x.strokeStyle="#ffe3a0";x.lineWidth=2;x.beginPath();x.moveTo(r.a,r.b);x.lineTo(X,Y);x.stroke();r.a=X;r.b=Y;if(r.l<1)return true;boom(s,r.tx,r.ty,r.k);return false});
s.f=s.f.filter(f=>{f.l-=dt*4;if(f.l<=0)return false;const g=x.createRadialGradient(f.x,f.y,0,f.x,f.y,f.r);g.addColorStop(0,"#fff");g.addColorStop(.25,f.c);g.addColorStop(1,"transparent");x.globalAlpha=f.l*.38;x.fillStyle=g;x.fillRect(f.x-f.r,f.y-f.r,f.r*2,f.r*2);return true});
const dr=Math.pow(.16,dt);
s.p=s.p.filter(p=>{p.l-=dt*p.d;if(p.l<=0)return false;p.u*=dr;p.v=p.v*dr+42*dt;p.a=p.x;p.b=p.y;p.x+=p.u*dt*1.7;p.y+=p.v*dt*1.7;x.globalAlpha=Math.min(1,p.l*1.7)*(p.t&&p.l<.5?Math.random():1);x.strokeStyle=p.c;x.lineWidth=p.w*(.5+p.l*.6);x.beginPath();x.moveTo(p.a,p.b);x.lineTo(p.x+.01,p.y);x.stroke();return true});
x.globalAlpha=1};
const loop=now=>{const full=document.querySelector("#dlg.fest[open] canvas.fw");
if(full)step(full,now);else document.querySelectorAll("#awl canvas.fw").forEach(c=>{const r=c.getBoundingClientRect();if(r.bottom>0&&r.top<innerHeight)step(c,now)});
requestAnimationFrame(loop)};requestAnimationFrame(loop);
})();
