// невеликий трасувальник шляхів: мармур, пісковик, золото; світло двома групами
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <pthread.h>
typedef struct{float x,y,z;}V;
static inline V v(float x,float y,float z){V r={x,y,z};return r;}
static inline V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);}static inline V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V mul(V a,float s){return v(a.x*s,a.y*s,a.z*s);}static inline V had(V a,V b){return v(a.x*b.x,a.y*b.y,a.z*b.z);}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}static inline V crs(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline V nrm(V a){float l=sqrtf(dot(a,a));return l>0?mul(a,1/l):a;}static inline float mx(float a,float b){return a>b?a:b;}static inline float mn(float a,float b){return a<b?a:b;}
typedef struct{float lo[3];int a;float hi[3];int n;}N;
static N*nd;static int nn;static int*id;static const float*P;static const float*Nr;static const int*Mt;static int nt;
static const float*Tex;static int Tw,Th;static const float*L;static int nL;static float Sky[3];
static float*cb;static float *tb;
static void bounds(int s,int e,float*lo,float*hi,float*cl,float*ch){for(int k=0;k<3;k++){lo[k]=cl[k]=1e9;hi[k]=ch[k]=-1e9;}for(int i=s;i<e;i++){float*b=tb+id[i]*6,*c=cb+id[i]*3;for(int k=0;k<3;k++){lo[k]=mn(lo[k],b[k]);hi[k]=mx(hi[k],b[k+3]);cl[k]=mn(cl[k],c[k]);ch[k]=mx(ch[k],c[k]);}}}
static float area(float*l,float*h){float a=h[0]-l[0],b=h[1]-l[1],c=h[2]-l[2];return a<0?0:a*b+b*c+c*a;}
static void build(int n,int s,int e){float cl[3],ch[3];bounds(s,e,nd[n].lo,nd[n].hi,cl,ch);nd[n].a=s;nd[n].n=e-s;if(e-s<=4)return;
 float best=1e30;int ba=-1,bs=0;enum{Q=16};for(int k=0;k<3;k++){float w=ch[k]-cl[k];if(w<1e-7)continue;float bl[Q][3],bh[Q][3];int c[Q]={0};for(int i=0;i<Q;i++)for(int q=0;q<3;q++){bl[i][q]=1e9;bh[i][q]=-1e9;}
  for(int i=s;i<e;i++){int q=(int)((cb[id[i]*3+k]-cl[k])/w*Q*.9999f);c[q]++;float*b=tb+id[i]*6;for(int z=0;z<3;z++){bl[q][z]=mn(bl[q][z],b[z]);bh[q][z]=mx(bh[q][z],b[z+3]);}}
  float ra[Q];int rc[Q];float l[3]={1e9,1e9,1e9},h[3]={-1e9,-1e9,-1e9};int cc=0;for(int i=Q-1;i>0;i--){for(int z=0;z<3;z++){l[z]=mn(l[z],bl[i][z]);h[z]=mx(h[z],bh[i][z]);}cc+=c[i];ra[i]=area(l,h);rc[i]=cc;}
  for(int z=0;z<3;z++){l[z]=1e9;h[z]=-1e9;}cc=0;for(int i=0;i<Q-1;i++){for(int z=0;z<3;z++){l[z]=mn(l[z],bl[i][z]);h[z]=mx(h[z],bh[i][z]);}cc+=c[i];if(!cc||!rc[i+1])continue;float co=area(l,h)*cc+ra[i+1]*rc[i+1];if(co<best){best=co;ba=k;bs=i;}}}
 int m;if(ba<0)m=(s+e)/2;else{float w=ch[ba]-cl[ba];int i=s,j=e-1;while(i<=j){int q=(int)((cb[id[i]*3+ba]-cl[ba])/w*Q*.9999f);if(q<=bs)i++;else{int t=id[i];id[i]=id[j];id[j]=t;j--;}}m=i;if(m==s||m==e)m=(s+e)/2;}
 int l=nn;nn+=2;nd[n].a=l;nd[n].n=0;build(l,s,m);build(l+1,m,e);}
void scene(int n,const float*p,const float*nr,const int*mt,const float*tex,int tw,int th){nt=n;P=p;Nr=nr;Mt=mt;Tex=tex;Tw=tw;Th=th;free(nd);free(id);nd=malloc(sizeof(N)*(2*n+2));id=malloc(4*n);tb=malloc(24*n);cb=malloc(12*n);
 for(int i=0;i<n;i++){id[i]=i;for(int k=0;k<3;k++){float a=p[i*9+k],b=p[i*9+3+k],c=p[i*9+6+k];tb[i*6+k]=mn(a,mn(b,c));tb[i*6+3+k]=mx(a,mx(b,c));cb[i*3+k]=(tb[i*6+k]+tb[i*6+3+k])/2;}}nn=1;build(0,0,n);free(tb);free(cb);}
typedef struct{float t,u,v;int i;}H;
static int hit(V o,V d,float tm,H*h,int any){V iv=v(1/d.x,1/d.y,1/d.z);int st[64],sp=0;st[sp++]=0;h->t=tm;h->i=-1;while(sp){N*q=nd+st[--sp];
  float a=(q->lo[0]-o.x)*iv.x,b=(q->hi[0]-o.x)*iv.x,t0=mn(a,b),t1=mx(a,b);a=(q->lo[1]-o.y)*iv.y;b=(q->hi[1]-o.y)*iv.y;t0=mx(t0,mn(a,b));t1=mn(t1,mx(a,b));a=(q->lo[2]-o.z)*iv.z;b=(q->hi[2]-o.z)*iv.z;t0=mx(t0,mn(a,b));t1=mn(t1,mx(a,b));
  if(t1<mx(t0,0)||t0>h->t)continue;
  if(!q->n){N*l=nd+q->a;float dl=0;dl=(l[1].lo[0]+l[1].hi[0]-l[0].lo[0]-l[0].hi[0])*d.x+(l[1].lo[1]+l[1].hi[1]-l[0].lo[1]-l[0].hi[1])*d.y+(l[1].lo[2]+l[1].hi[2]-l[0].lo[2]-l[0].hi[2])*d.z;if(dl>0){st[sp++]=q->a+1;st[sp++]=q->a;}else{st[sp++]=q->a;st[sp++]=q->a+1;}continue;}
  for(int k=0;k<q->n;k++){int i=id[q->a+k];const float*p=P+i*9;V A=v(p[0],p[1],p[2]),e1=v(p[3]-p[0],p[4]-p[1],p[5]-p[2]),e2=v(p[6]-p[0],p[7]-p[1],p[8]-p[2]);V pv=crs(d,e2);float de=dot(e1,pv);if(fabsf(de)<1e-14f)continue;float id_=1/de;V tv=sub(o,A);float u=dot(tv,pv)*id_;if(u<0||u>1)continue;V qv=crs(tv,e1);float w=dot(d,qv)*id_;if(w<0||u+w>1)continue;float t=dot(e2,qv)*id_;if(t>1e-5f&&t<h->t){h->t=t;h->u=u;h->v=w;h->i=i;if(any)return 1;}}}
 return h->i>=0;}
static inline unsigned rn(unsigned*s){unsigned x=*s;x^=x<<13;x^=x>>17;x^=x<<5;return *s=x;}static inline float rf(unsigned*s){return (rn(s)>>8)*(1.f/16777216.f);}
static float h3(int x,int y,int z){unsigned n=x*73856093u^y*19349663u^z*83492791u;n=(n^(n>>13))*1274126177u;n^=n>>16;return (n&0xffff)/65535.f;}
static float ns(V p){int x=floorf(p.x),y=floorf(p.y),z=floorf(p.z);float a=p.x-x,b=p.y-y,c=p.z-z;a=a*a*(3-2*a);b=b*b*(3-2*b);c=c*c*(3-2*c);
#define M_(A,B,T) ((A)+((B)-(A))*(T))
 return M_(M_(M_(h3(x,y,z),h3(x+1,y,z),a),M_(h3(x,y+1,z),h3(x+1,y+1,z),a),b),M_(M_(h3(x,y,z+1),h3(x+1,y,z+1),a),M_(h3(x,y+1,z+1),h3(x+1,y+1,z+1),a),b),c);}
static float fb(V p){float s=0,a=.5;for(int i=0;i<5;i++){s+=a*ns(p);p=v(p.x*2.03f+7,p.y*2.03f+3,p.z*2.03f+1);a*=.5;}return s;}
static V tex(float x,float y){x=fmodf(fabsf(x),2);if(x>1)x=2-x;y=fmodf(fabsf(y),2);if(y>1)y=2-y;float X=x*(Tw-1),Y=y*(Th-1);int i=X,j=Y;float a=X-i,b=Y-j;int i1=i+1<Tw?i+1:i,j1=j+1<Th?j+1:j;const float*p=Tex+(j*Tw+i)*3,*q=Tex+(j*Tw+i1)*3,*r=Tex+(j1*Tw+i)*3,*s=Tex+(j1*Tw+i1)*3;float o[3];for(int k=0;k<3;k++)o[k]=(p[k]*(1-a)+q[k]*a)*(1-b)+(r[k]*(1-a)+s[k]*a)*b;return v(o[0],o[1],o[2]);}
/* матеріал: колір, частка блиску F0, шорсткість, метал */
static void mat(int m,V p,V*n,V*c,V*f0,float*ro,int*met){*met=0;*f0=v(.04,.04,.04);*ro=.35;
 if(m==0){float q=fb(mul(p,5)),w=fabsf(sinf(p.x*7+p.y*4.3f+q*9));float vn=powf(1-w,9)*.30f;float g=fb(mul(p,38));*c=v(.86,.82,.75);*c=mul(*c,1-.5f*vn-.10f*(g-.5f));*ro=.34;*f0=v(.035,.035,.035);float gr=ns(mul(p,420))-.5f;*n=nrm(add(*n,mul(v(gr,ns(mul(p,431))-.5f,ns(mul(p,413))-.5f),.05)));}
 else if(m==1||m==6){V a=v(fabsf(n->x),fabsf(n->y),fabsf(n->z));float s=.62f;V t=a.y>.8f?tex(p.x*s+.13f,p.z*s+.4f):a.x>.8f?tex(p.z*s+.31f,p.y*s*.93f):tex(p.x*s+.5f,1.6f-p.y*s*.93f);if(m==6){float g=fb(mul(p,9));t=v(.60f+.16f*g,.49f+.15f*g,.35f+.13f*g);}*c=t;*ro=.7;*f0=v(.02,.02,.02);float e=.35f;V q=mul(p,60);*n=nrm(add(*n,mul(v(ns(q)-.5f,ns(add(q,v(9,3,1)))-.5f,ns(add(q,v(2,8,5)))-.5f),e*.6f)));}
 else if(m==2||m==3){*met=1;float g=fb(mul(p,m==2?22:30));*f0=m==2?v(1.0,.70,.30):v(.62,.40,.20);*f0=mul(*f0,.72f+.5f*g);*ro=m==2?.20f:.32f;*c=v(0,0,0);V q=mul(p,90);*n=nrm(add(*n,mul(v(ns(q)-.5f,ns(add(q,v(9,3,1)))-.5f,ns(add(q,v(2,8,5)))-.5f),.10f)));}
 else if(m==4){float q=fb(mul(p,2.2f)),w=powf(1-fabsf(sinf(p.x*2.1f+p.z*1.3f+q*8)),10);int ck=((int)floorf(p.x/.6f+100)+(int)floorf(p.z/.6f+100))&1;V a=ck?v(.42,.33,.24):v(.13,.075,.045);*c=add(a,mul(v(.4,.3,.18),w*.35f));*ro=.12;*f0=v(.05,.05,.05);float gx=fabsf(fmodf(p.x/.6f+100,1)-.5f),gz=fabsf(fmodf(p.z/.6f+100,1)-.5f);if(gx>.488f||gz>.488f)*c=mul(*c,.3f);}
 else if(m==5){*c=v(.92,.80,.58);*ro=.5;}
 else if(m==9){float g=ns(mul(p,3.1f)),h=ns(mul(p,31));*c=v(.17f+.10f*h,.22f+.09f*h,.12f+.07f*h);*c=mul(*c,.75f+.6f*g);*ro=.42;}
 else if(m==10){float g=fb(v(p.x*14,p.y*3.5f,p.z*14)),w=fb(mul(p,30));*c=mul(v(.34,.27,.20),.35f+1.2f*g*w*1.9f);*ro=.85;V q=v(p.x*40,p.y*9,p.z*40);*n=nrm(add(*n,mul(v(ns(q)-.5f,(ns(add(q,v(9,3,1)))-.5f)*.4f,ns(add(q,v(2,8,5)))-.5f),1.1f)));}
 else if(m==11){float g=fb(mul(p,1.7f)),h=ns(mul(p,17));*c=v(.13f+.10f*g,.16f+.09f*g,.06f+.04f*g);*c=mul(*c,.7f+.6f*h);*ro=.8;}
 else if(m==8){float g=fb(mul(p,40));*c=v(.80f,.47f,.15f);*c=mul(*c,.75f+.5f*g);*f0=v(.22,.13,.05);*ro=.42;}
 else if(m==7){*c=v(.22,.12,.06);*ro=.4;}
 else *c=v(.5,.5,.5);}
static V fromhemi(V n,float r1,float r2){float a=6.2831853f*r1,s=sqrtf(r2);V t=fabsf(n.x)>.5f?v(0,1,0):v(1,0,0);V b=nrm(crs(n,t));t=crs(b,n);return nrm(add(add(mul(t,cosf(a)*s),mul(b,sinf(a)*s)),mul(n,sqrtf(1-r2))));}
static float ggx(float nh,float a){float a2=a*a,d=nh*nh*(a2-1)+1;return a2/(3.14159265f*d*d);}static float g1(float x,float a){float k=a*.5f;return x/(x*(1-k)+k);}
/* джерела: x y z radius r g b group */
static void trace(V o,V d,unsigned*s,V*out,int maxb,float*al){V th=v(1,1,1);float lastro=0;int spec=1;*al=1;
 for(int b=0;b<maxb;b++){H h;hit(o,d,1e9,&h,0);
  if(h.i<0){if(!b)*al=0;out[0]=add(out[0],mul(had(th,v(Sky[0],Sky[1],Sky[2])),.6f+.4f*d.y));return;}
  const float*p=P+h.i*9,*q=Nr+h.i*9;V x=add(o,mul(d,h.t));float w=1-h.u-h.v;V n=nrm(v(q[0]*w+q[3]*h.u+q[6]*h.v,q[1]*w+q[4]*h.u+q[7]*h.v,q[2]*w+q[5]*h.u+q[8]*h.v));V ng=nrm(crs(v(p[3]-p[0],p[4]-p[1],p[5]-p[2]),v(p[6]-p[0],p[7]-p[1],p[8]-p[2])));if(dot(ng,d)>0)ng=mul(ng,-1);if(dot(n,ng)<0)n=mul(n,-1);
  V c,f0;float ro;int me;mat(Mt[h.i],x,&n,&c,&f0,&ro,&me);if(dot(n,d)>-.02f)n=nrm(add(n,mul(d,-(dot(n,d)+.03f))));if(b>0&&ro<.3f)ro=.3f;float a=ro*ro;V V_=mul(d,-1);float nv=mx(dot(n,V_),1e-3f);V xo=add(x,mul(ng,2e-4f));
  /* усі джерела */
  int nq=(b&&nL>4)?3:nL;float wq=(float)nL/nq;for(int iq=0;iq<nq;iq++){int i=nq==nL?iq:(int)(rf(s)*nL*.9999f);const float*l=L+i*8;V c0=v(l[0],l[1],l[2]);float z=1-2*rf(s),ph=6.2831853f*rf(s),r=sqrtf(1-z*z);V lp=add(c0,mul(v(r*cosf(ph),z,r*sinf(ph)),l[3]));V dl=sub(lp,xo);float d2=dot(dl,dl),D=sqrtf(d2);dl=mul(dl,1/D);float nl=dot(n,dl);if(nl<=0||dot(ng,dl)<=0)continue;V I=mul(v(l[4],l[5],l[6]),nl/d2);
   V hh=nrm(add(dl,V_));float nh=mx(dot(n,hh),0),vh=mx(dot(V_,hh),0),fr=powf(1-vh,5);V F=v(f0.x+(1-f0.x)*fr,f0.y+(1-f0.y)*fr,f0.z+(1-f0.z)*fr);float sp=ggx(nh,a)*g1(nl,a)*g1(nv,a)/(4*nl*nv);if(sp>14)sp=14;
   V fv=mul(F,sp);if(!me)fv=add(fv,mul(had(c,v(1-F.x,1-F.y,1-F.z)),.31831f));H sh;if(hit(xo,dl,D-1e-3f,&sh,1))continue;V e=mul(had(had(th,I),fv),wq);float mq=mx(e.x,mx(e.y,e.z));if(b&&mq>3)e=mul(e,3/mq);int g=(int)l[7];out[g]=add(out[g],e);}
  /* відбиття */
  float fr=powf(1-nv,5),Fm=f0.y+(1-f0.y)*fr,ps=me?1:mn(.6f,mx(.08f,Fm));
  if(rf(s)<ps){float r1=rf(s),r2=rf(s),ct=sqrtf((1-r2)/(1+(a*a-1)*r2)),st=sqrtf(mx(0,1-ct*ct));V t=fabsf(n.x)>.5f?v(0,1,0):v(1,0,0);V bb=nrm(crs(n,t));t=crs(bb,n);V hh=nrm(add(add(mul(t,cosf(6.2831853f*r1)*st),mul(bb,sinf(6.2831853f*r1)*st)),mul(n,ct)));V r=sub(mul(hh,2*dot(V_,hh)),V_);if(dot(r,ng)<=0)return;float vh=mx(dot(V_,hh),0),f5=powf(1-vh,5);V F=v(f0.x+(1-f0.x)*f5,f0.y+(1-f0.y)*f5,f0.z+(1-f0.z)*f5);float g=g1(mx(dot(n,r),1e-3f),a)*g1(nv,a)*vh/mx(1e-3f,nv*ct);th=mul(had(th,F),mn(g,1.5f)/ps);d=r;}
  else{th=mul(had(th,c),(1-Fm)/(1-ps));d=fromhemi(n,rf(s),rf(s));if(dot(d,ng)<=0)return;}
  o=xo;float m=mx(th.x,mx(th.y,th.z));if(b>1){if(rf(s)>m)return;if(m<1)th=mul(th,1/m);}if(m<1e-3f)return;}}
typedef struct{int w,h,spp,t,n,mb;const float*cam;float*o0,*o1,*nb;}J;static volatile int row;
/* cam: eye3 right3 up3 fwd3 (right/up уже з масштабом), sx sy */
static void*run(void*q){J*j=q;for(;;){int y=__sync_fetch_and_add(&row,1);if(y>=j->h)return 0;for(int x=0;x<j->w;x++){unsigned s=(y*7919u+x*104729u+13u)*2654435761u|1u;for(int i=0;i<5;i++)rn(&s);V a=v(0,0,0),b=a;float A=0;const float*c=j->cam;int n=(int)sqrtf(j->spp);for(int i=0;i<n*n;i++){float X=(x+(i%n+rf(&s))/n)/j->w*2-1,Y=1-(y+(i/n+rf(&s))/n)/j->h*2;V d=nrm(v(c[9]+c[3]*X+c[6]*Y,c[10]+c[4]*X+c[7]*Y,c[11]+c[5]*X+c[8]*Y));V o[2]={v(0,0,0),v(0,0,0)};float al;trace(v(c[0],c[1],c[2]),d,&s,o,j->mb,&al);A+=al;float m=mx(o[0].x,mx(o[0].y,o[0].z));if(m>8)o[0]=mul(o[0],8/m);m=mx(o[1].x,mx(o[1].y,o[1].z));if(m>8)o[1]=mul(o[1],8/m);a=add(a,o[0]);b=add(b,o[1]);}
  int k=(y*j->w+x);float iv=1.f/(n*n);j->o0[k*4]=a.x*iv;j->o0[k*4+1]=a.y*iv;j->o0[k*4+2]=a.z*iv;j->o0[k*4+3]=A*iv;j->o1[k*3]=b.x*iv;j->o1[k*3+1]=b.y*iv;j->o1[k*3+2]=b.z*iv;
  float X=(x+.5f)/j->w*2-1,Y=1-(y+.5f)/j->h*2;V d=nrm(v(c[9]+c[3]*X+c[6]*Y,c[10]+c[4]*X+c[7]*Y,c[11]+c[5]*X+c[8]*Y));H h;hit(v(c[0],c[1],c[2]),d,1e9,&h,0);if(h.i>=0){const float*q=Nr+h.i*9;float w=1-h.u-h.v;V N_=nrm(v(q[0]*w+q[3]*h.u+q[6]*h.v,q[1]*w+q[4]*h.u+q[7]*h.v,q[2]*w+q[5]*h.u+q[8]*h.v));j->nb[k*4]=N_.x;j->nb[k*4+1]=N_.y;j->nb[k*4+2]=N_.z;j->nb[k*4+3]=h.t;}}}}
void render(int w,int h,int spp,int mb,const float*cam,const float*li,int nl,const float*sky,float*o0,float*o1,float*nb){L=li;nL=nl;memcpy(Sky,sky,12);row=0;J j={w,h,spp,0,0,mb,cam,o0,o1,nb};pthread_t t[4];for(int i=0;i<2;i++)pthread_create(t+i,0,run,&j);for(int i=0;i<2;i++)pthread_join(t[i],0);}
