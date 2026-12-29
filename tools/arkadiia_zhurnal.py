# Журнал «АКАДЕМІЯ АРКАДІЯ»: akademiia/zhurnal/ — механіка й стилі «ЗЛАТОТВОРУ», лауреати з усіх сайтів (tools/arkadiia_lau.py).
# Запуск з кореня: python3 tools/arkadiia_zhurnal.py . Статті — tools/arkadiia_zhurnal_tx.js (сторінок має бути парна кількість).
import json,os,sys,re,shutil
sys.path.insert(0,'tools')
from arkadiia_lau import collect,AW
S='zlatotvir/';D='akademiia/zhurnal/';V='10';U='https://cultural-diplomacy-awards.github.io/embassy-of-cultural-diplomacy/akademiia/zhurnal/'
rd=lambda p:open(p,encoding='utf8').read()
def wr(p,t): open(p,'w',encoding='utf8').write(t)
def sub(t,x,y): assert x in t,x[:80]; return t.replace(x,y)
L=[];first=set()
for l in collect():
    e=l['en'];n=len(L);tone=['ivory','navy','night'][n%3]
    o=dict(type='one',sec=l['grp'],tone=tone,img='../../'+l['img'],kind=l['kind'],ar=round(l['w']/l['h'],3),h=[l['name'],e['name']],c=[l['country'],e['country']],
      aw=[[' '.join(AW[a['k']][0]),' '.join(AW[a['k']][1])] for a in l['aw']],p=[[r,(e['roles']+['']*9)[i]] for i,r in enumerate(l['roles'][:3])],
      pull=[l['reasons'][0].rstrip(';.')+'.',e['reasons'][0].rstrip(';.')+'.'],link='laureates/%s/'%l['page'] if l['page'] else l['url'])
    if l['grp'] not in first: first.add(l['grp']);o['toc']=1
    L.append(o)
wr(D+'content.js','/* Збирає tools/arkadiia_zhurnal.py; тексти правити в tools/arkadiia_zhurnal_tx.js */\nwindow.LAU='+json.dumps(L,ensure_ascii=False)+';\n'+rd('tools/arkadiia_zhurnal_tx.js'))
j=rd(S+'zlatotvir.js')
j=j.replace('"ZLATOTVIR":"ЗЛАТОТВІР"','"ACADEMY ARCADIA":"АКАДЕМІЯ АРКАДІЯ"').replace('zlatotvir-lang','arkadiia-zh-lang').replace('«ЗЛАТОТВІР»','«АКАДЕМІЯ АРКАДІЯ»')
j=sub(j,'"Леонардо да Вінчі в синьому береті й оксамиті із золотою українською вишивкою","Leonardo da Vinci in a blue beret and velvet with golden Ukrainian embroidery"','"Платон на сходах мармурового храму Академії","Plato on the steps of the marble temple of the Academy"')
j=sub(j,'[[.13,.03,7],[.52,.025,8],[.9,.05,7],[.33,.05,6]]','[[.12,.05,7],[.5,.03,8],[.88,.05,7],[.5,.375,7]]')
j=sub(j,'<div class="o3d"','<div class="o3d${p.d3.includes("zasluzhenyi")?" kol":""}"')
j=sub(j,'laur:(p,i)=>','''one:(p,i)=>["tx on1 "+p.tone+" k-"+p.kind,`<div class="ph"><figure style="--ar:${p.ar}"><img src="${p.img}" alt="${t(p.h)}" draggable="false"></figure></div><div class="aws">${p.aw.map(a=>`<span>${t(a)}</span>`).join("")}</div><h2>${t(p.h)}</h2><p class="ct">${t(p.c)}</p><div class="bd"><div>${p.p.map(x=>`<p>${t(x)}</p>`).join("")}</div><div class="pull">${t(p.pull)}</div><div><a class="lk" draggable="false" href="../../${p.link}?lang=${L?"en":"uk"}">${["Сторінка лауреата","The laureate’s page"][L]}</a></div></div>`+fo(i)],
laur:(p,i)=>''')
j=sub(j,'(q.type==="art"||q.type==="star"||q.type==="laur"||q.type==="order")&&q.sec&&!q.skip&&!p.stars===!q.star','(q.type==="art"||q.type==="order"||q.toc)&&q.sec&&!q.skip')
j=sub(j,'${t(q.toc||q.h)}','${q.type==="one"?t(TOCL):t(q.toc||q.h)}')
j=sub(j,'href="../${p.link[0]}','href="../../${p.link[0]}')
j=sub(j,'(img\\/(?!medal|lytyi|cover)|\\.\\.\\/)','(img\\/(?!medal|lytyi|cover)|\\.\\.\\/)')
j=sub(j,'im=(p)=>`<img class="im" src="img/${p.img}" alt="" draggable="false" style="object-position:${p.pos||"50% 50%"}">`;','im=(p)=>p.video?`<video class="im live${p.up?" up":""}" src="img/${p.video}" poster="img/${p.img}" muted loop playsinline disablepictureinpicture preload="auto" style="object-position:${p.pos||"50% 50%"};${p.up?`top:-${p.up}%`:""}"></video>`:`<img class="im" src="img/${p.img}" alt="" draggable="false" style="object-position:${p.pos||"50% 50%"}">`;')
j=sub(j,'const v=a.querySelector("video"),k=c.querySelector("video");if(!k)return;','const v=a.querySelector("video"),k=c.querySelector("video");if(!k)return;const st=k.style.cssText;')
j=sub(j,'m.className=k.className;m.alt="";','m.className=k.className;m.style.cssText=st;m.alt="";')
j=sub(j,'n.className=k.className;n.getContext','n.className=k.className;n.style.cssText=st;n.getContext')
j=sub(j,'back:p=>["bk",rays+`${mast()}<div class="q"><span class="ln">${t(p.line)}</span></div><div class="ord">','back:p=>p.video?["bk vd",im(p)+`<div class="sh"></div>${mast()}<div class="q"><span class="ln">${t(p.line)}</span></div><div class="sm">${t(p.small)}</div>${ram}<div class="gl"></div>`]:["bk",rays+`${mast()}<div class="q"><span class="ln">${t(p.line)}</span></div><div class="ord">')
wr(D+'zhurnal.js',j)
wr(D+'zhurnal.css',rd(S+'zlatotvir.css').replace('img/velvet.jpg','../../zlatotvir/img/velvet.jpg').replace('img/promeni.jpg','../../zlatotvir/img/promeni.jpg')+'''
/* ---- «АКАДЕМІЯ АРКАДІЯ» ---- */
.cv .mast{left:9%;width:82%;top:calc(var(--u)*9)}.bk .mast{left:22%;width:56%;top:7%}.bk .q{top:calc(7% + var(--u)*27)}
.wide .cv .mast{left:20%;width:60%;top:calc(var(--u)*6.5)}
.wide .cv .wo{object-position:50% 0}
.cv .mot{display:none}
.st .o3d.kol{aspect-ratio:1260/2340;height:60%;width:auto;top:3.5%;left:50%;right:auto;translate:-50% 0}.st .o3d.kol img{width:100%;height:100%;object-fit:contain}
.bk .ord img{object-fit:contain}
.on1 .ph{flex:0 0 40%;min-height:0;display:flex;align-items:center;justify-content:center;margin-bottom:calc(var(--u)*3);container-type:size}
.on1 figure{height:min(100cqh,calc(100cqw / var(--ar)));aspect-ratio:var(--ar);padding:calc(var(--u)*.9);background:linear-gradient(135deg,#ffeab0,#b9812c 32%,#f8dc94 56%,#8a5a16 82%,#ffe6a6);box-shadow:0 calc(var(--u)*1.2) calc(var(--u)*3) #0006}
.on1 figure img{display:block;width:100%;height:100%;object-fit:cover}
.on1.k-star figure{background:none;box-shadow:none;padding:0}.on1.k-star figure img{object-fit:contain;filter:drop-shadow(0 calc(var(--u)*1.2) calc(var(--u)*2) #0007)}
.on1 h2{font-size:calc(var(--u)*7.6);margin-bottom:calc(var(--u)*1)}.on1 .ct{font-size:calc(var(--u)*3.4);font-weight:600;margin-bottom:calc(var(--u)*2);color:var(--ac)}
.on1 .aws{margin-bottom:calc(var(--u)*2);font-size:calc(var(--u)*3);font-weight:700;line-height:1.35;color:var(--ac)}.on1 .aws span{display:block}
.on1 .bd{font-size:calc(var(--u)*4.2*var(--fs,1));line-height:1.42}.on1 .bd p+p{margin-top:.45em}.on1 .pull{font-size:1.12em;padding:.45em 0;margin-top:.5em}.on1 .lk{margin-top:.4em;padding:.5em 1.3em}
.wide.single .on1 .ph{flex-basis:38%}
.toc .bd strong+*{font-size:.9em}
/* живе відео на сторінці, підняте над підписом (up у content.js) */
.pg:has(>.im.up){background:#060d2c}.im.up{-webkit-mask:linear-gradient(#000 80%,transparent);mask:linear-gradient(#000 80%,transparent)}

/* задня обкладинка з живим Платоном на всю сторінку */
.bk.vd{background:#060d2c}.bk.vd .sh{position:absolute;inset:0;background:linear-gradient(rgba(6,13,44,.92),rgba(6,13,44,.62) 17%,transparent 29%),linear-gradient(0deg,rgba(6,13,44,.96) 8%,rgba(6,13,44,.72) 24%,transparent 42%)}
.bk.vd .mast{left:13%;width:74%;top:6.5%;z-index:2}.bk.vd .q{top:auto;bottom:calc(var(--u)*30);z-index:2;text-shadow:0 1px calc(var(--u)*2) rgba(4,9,32,.9)}.bk.vd .sm{z-index:2;text-wrap:balance}.bk.vd .ram{z-index:3}
.wide .bk.vd .mast{left:27%;width:46%;top:5.5%}.wide .bk.vd .q{bottom:calc(var(--u)*20)}
''')
wr(D+'index.html',f'''<!DOCTYPE html>
<html lang="uk"><head><meta charset="utf-8"><title>АКАДЕМІЯ АРКАДІЯ</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Журнал «Академія Аркадія»: Платон, дев’ять напрямів, сузір’я Орденів і {len(L)} сторінок лауреатів. Українською й англійською.">
<meta property="og:title" content="Журнал «АКАДЕМІЯ АРКАДІЯ»"><meta property="og:description" content="Істина, Добро і Краса. Гортайте сторінки зі звуком."><meta property="og:type" content="website"><meta property="og:url" content="{U}">
<meta property="og:image" content="{U.replace('zhurnal/','og.jpg')}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="img/icon.png"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700&family=Playfair+Display:ital,wght@0,500;0,700;0,800;1,500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="zhurnal.css?v={V}"></head><body>
'''+re.search(r'<header>.*?</main>',rd(S+'index.html'),re.S)[0]+f'''
<script src="content.js?v={V}"></script><script src="../../assets/jewel3d.js?v=202612280500"></script><script src="zhurnal.js?v={V}"></script></body></html>
''')
print(len(L),'лауреатів')
