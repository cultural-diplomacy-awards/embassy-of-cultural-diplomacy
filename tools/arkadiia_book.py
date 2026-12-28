# Альманах Академії Аркадія: akademiia/knyha/ — усі лауреати всіх сайтів (tools/arkadiia_lau.py). Запуск з кореня: python3 tools/arkadiia_book.py
# Механіка — з zasluzhenyi/knyha/, тексти — tools/arkadiia_book_tx.js. Файли в knyha/ вручну не правити.
import json,os,re,shutil,sys
sys.path.insert(0,'tools')
from arkadiia_lau import collect,AW
S='zasluzhenyi/knyha/';D='akademiia/knyha/';SITE='https://cultural-diplomacy-awards.github.io/embassy-of-cultural-diplomacy/';V='202612282000'
rd=lambda p:open(p,encoding='utf8').read()
def wr(p,t): os.makedirs(os.path.dirname(p),exist_ok=True);open(p,'w',encoding='utf8').write(t)
def sub(t,x,y): assert x in t,x[:80]; return t.replace(x,y)
L=collect()
for l in L:
    l['img']='../../'+l['img'];l['med']='../../'+l['med'];l['joint']=False;l['no']=None;l['date']=None;l['en']['date']=None
wr(D+'data.js','window.BOOK='+json.dumps(dict(site=SITE,root=SITE+D,root_en=SITE+D+'en/',aw={k:[a[0],a[1]] for k,a in AW.items()},laureates=L),ensure_ascii=False)+';\n')
css=rd(S+'book.css')+'''
/* Академія Аркадія */
.platon{padding:0!important}.platon img{position:absolute;inset:calc(var(--u)*5);width:calc(100% - var(--u)*10);height:calc(100% - var(--u)*10);object-fit:cover;object-position:52% 50%}
.toc.names{padding-bottom:calc(var(--u)*11)}.toc.names ol{justify-content:space-between}.toc.names li a{font-size:calc(var(--u)*3.75)}
.hp-l.nine{gap:calc(var(--u)*1.6)}.hp-l.nine b{font-size:calc(var(--u)*4.1)}.hp-l.nine li>span{font-size:calc(var(--u)*3.5)}
.ords{flex:1;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));align-content:space-evenly;gap:calc(var(--u)*2)}.ords div{text-align:center;font:600 calc(var(--u)*3)/1.15 "Cormorant Garamond","FreeSerif",serif;color:var(--blue)}.ords img{display:block;width:calc(var(--u)*23);height:calc(var(--u)*23);object-fit:contain;margin:0 auto calc(var(--u)*1.4);filter:drop-shadow(0 calc(var(--u)*.8) calc(var(--u)*1.2) rgba(28,20,0,.4))}
.dip .pic.vt.star img{background:radial-gradient(circle at 50% 45%,#2a479f,#0a1440 78%);padding:8%}
.dip .pic.vt.photo button,.dip .pic.vt.cert button{aspect-ratio:var(--ar,.7071)}
.lau .medal img[src*=kolo],.dip .medal img[src*=kolo]{border-radius:50%}.lau .eb .ln{white-space:nowrap}.lau.multi .eb{line-height:1.4}
'''
wr(D+'book.css',css)
shutil.copy(S+'fx/fx.css',D+'fx/fx.css') if os.path.isdir(D+'fx') else shutil.copytree(S+'fx',D+'fx')
wr(D+'fx/fx.js',re.sub(r'const STAR=.*?;','const STAR=[[50,3],[96,45],[82,88],[18,88],[4,45]], PHOTO=STAR;',rd(S+'fx/fx.js')))
b=rd(S+'book.js')
i0=b.index('const TX={');i1=b.index('}}[LANG];')+len('}}[LANG];');b=b[:i0]+rd('tools/arkadiia_book_tx.js').strip()+b[i1:]
b=sub(b,'«Заслужені митці України»','Академії Аркадія')
b=sub(b,'const metaLine=l=> l.no ? TX.meta(l) : "";','const metaLine=l=> l.aw.length===1&&l.aw[0].no ? TX.meta(l.aw[0]) : "";')
b=sub(b,'const EB=TX.EB, ALT=TX.ALT;','''const EB=TX.EB, ALT=TX.ALT;
const medL=l=>`<span class="medal star"><img data-src="${l.med}" alt=""></span>`, awName=l=>AWL(l.aw[0].k).map(x=>`<span class="ln">${x}</span>`).join("");''')
b=sub(b,'P.push({cls:"paper back",html:`<div class="pg prose"><i class="frame"></i>${TX.prose}\n </div>`});','')
j0=b.index('hp("toc short",4');j1=b.index('L.forEach((l,i)=>{\n')
OR=['gold','credo','velichO','hip','muz','eco','go','dip','zas']
ORD=[('order-golden-star/knyha/img/order-star.webp','Золота Зірка культурної дипломатії','Golden Star of Cultural Diplomacy'),('order-credo/knyha/img/order-star.webp','«Кредо»','“Credo”'),('velich-zhinky-ukrainy/orden-knyha/img/order-star.webp','«Велич Жінки України»','“Greatness of the Woman of Ukraine”'),
('order-hippocrates/knyha/img/order-star.webp','Гіппократа «Гранд Доктор»','of Hippocrates “Grand Doctor”'),('akademiia-arkadiia/o-m.webp','Дев’яти Муз','of the Nine Muses'),('order-ecoart/order.webp','EcoArt','EcoArt'),('grandy-odesy/order.webp','«Гранди Одеси»','“Grandees of Odessa”'),('cultural-diplomat/znak-3d.webp','«Культурний дипломат»','“Cultural Diplomat”'),('zasluzhenyi/medal-disk.webp','«Заслужений митець України»','“Honoured Artist of Ukraine”')]
for o in ORD: assert os.path.exists(o[0]),o
b=b[:j0]+'''hp("platon",3,`<img src="../plato.webp" alt="${TX.plA}">`);
hp("prose",4,TX.prose);
{const per=Math.ceil(L.length/4),H=[0,1,2,3];H.forEach(q=>hp("toc names",5+q,`<h3>${q?TX.tocN:TX.toc}</h3><i class="orn"></i><ol>${q?"":TX.secs.map(secLi).join("")}${L.slice(q*per,(q+1)*per).map((l,i)=>tocLi(l,q*per+i)).join("")}${q<3?"":secLi([TX.odeT,lauLeft(L.length)])}</ol>`));}
hp("hp",9,`<h3>${TX.dirH}</h3><i class="orn"></i><ul class="hp-l nine">${TX.dirs.map(([t,p])=>`<li><b>${t}</b><span>${nw(p)}</span></li>`).join("")}</ul>`);
hp("hp",10,`<h3>${TX.ordH}</h3><i class="orn"></i><div class="ords">${ORDS.map(o=>`<div><img data-src="../../${o[0]}" alt="">${o[EN?2:1]}</div>`).join("")}</div>`);
'''.replace('ORDS',json.dumps(ORD,ensure_ascii=False))+b[j1:]
b=sub(b,'${EB[l.kind](l)}' if '${EB[l.kind](l)}' in b else ':EB[l.kind](l)}',':EB[l.kind]}')
b=sub(b,'<div class="sig">${medal}<div class="on">${ORDER}</div></div>','<div class="sig">${medL(l)}<div class="on">${awName(l)}</div></div>')
b=sub(b,'<div class="pg lau ${l.g}"><i class="frame"></i>${medal}','<div class="pg lau ${l.g}${l.aw.length>1?" multi":""}"><i class="frame"></i>${medL(l)}')
b=sub(b,'<span class="ln">${TX.eyeb(l)}</span>','${l.aw.map(a=>`<span class="ln">${AWL(a.k).join(" ")}</span>`).join("")}')
b=sub(b,'<div><a class="more" href="${TX.lauUrl(l)}" target="_blank" rel="noopener">${TX.more(l)}</a></div>','<div><a class="more" href="${l.page?`${SITE}laureates/${l.page}/?lang=${LANG}`:`${SITE}grandy-odesy/?lang=${LANG}`}" target="_blank" rel="noopener">${TX.more(l)}</a></div>')
wr(D+'book.js',b)
def names(t):
    for x,y in[('/zasluzhenyi/','/akademiia/'),('Сайт звання<','Сайт Академії<'),('Title website<','Academy website<'),('«Заслужені митці України»','Академії Аркадія'),('“Honoured Artists of Ukraine”','of Academy Arcadia')]: t=t.replace(x,y)
    return t
wr(D+'chrome.js',names(rd(S+'chrome.js')));shutil.copy(S+'lang.js',D+'lang.js')
def page(lang,l=None):
    e=lang=='en';t=names(rd(S+('en/' if e else '')+'index.html'))
    T='Almanac of Academy Arcadia' if e else 'Альманах Академії Аркадія'
    if l: T=(l['en']['name'] if e else l['name'])+' — '+T
    d=f'A golden book of {len(L)} laureates of awards, Orders and distinctions: singers, artists, scholars, physicians and the great women of Ukraine.' if e else f'Золота книга шани: {len(L)} розвороти лауреатів премій, Орденів і відзнак. Митці, вчені, лікарі та величні жінки України.'
    t=re.sub(r'<meta (?:property="og:|name="twitter:)[^>]*>\n?','',t);t=re.sub(r'<title>.*?</title>',f'<title>{T}</title>',t,flags=re.S)
    t=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{d}">',t)
    url=SITE+D+('en/' if e else '')+(l['slug']+'/' if l else '')
    t=re.sub(r'<link rel="canonical"[^>]*>',f'<link rel="canonical" href="{url}">',t)
    og=''.join(f'<meta property="og:{k}" content="{v}">\n' for k,v in[('type','book'),('url',url),('title',T),('description',d),('image',SITE+'akademiia/og.jpg'),('image:width','1200'),('image:height','630')])+'<meta name="twitter:card" content="summary_large_image">\n'
    t=t.replace('</head>',og+'</head>',1)
    up=('../' if e else '')+('../' if l else '');t=re.sub(r'<base href="[^"]*">',f'<base href="{up or "./"}">',t);t=re.sub(r'\?v=\d+"',f'?v={V}"',t)
    if l: t=re.sub(r'window\.START=[^;]*;',f'window.START="{l["slug"]}";',t);t=re.sub(r'<link rel="alternate"[^>]*>\n?','',t)
    wr(D+('en/' if e else '')+(l['slug']+'/' if l else '')+'index.html',t)
for g in('uk','en'):
    page(g)
    for l in L: page(g,l)
print(len(L),'лауреатів')
