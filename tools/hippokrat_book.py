# Альманах кавалерів Ордена Гіппократа «Гранд Доктор»: order-hippocrates/knyha/
# Запуск з кореня: python3 tools/hippokrat_book.py  → потім (сервер 8765)
#   python3 tools/almanac_cards.py covers cards meta only=order-hippocrates/knyha/
# Механіка — з order-golden-star/knyha/book.js, стилі — з order-credo/knyha/ (синя шкіра).
# Новий кавалер: запис у LAU (нижче) → обидві команди. Файли в knyha/ вручну не правити.
import json, os, re, shutil
from PIL import Image
S='order-golden-star/knyha/'; C='order-credo/knyha/'; D='order-hippocrates/knyha/'
SITE='https://cultural-diplomacy-awards.github.io/embassy-of-cultural-diplomacy/'
V='202612261830'
rd=lambda p:open(p,encoding='utf8').read()
def wr(p,t):
    os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w',encoding='utf8').write(t)

LAU=[
 dict(slug='yevhen-markin',page='yevhen-markin',name='Євген Маркін',lines=['Євген','Маркін'],g='m',country='Україна',no='009',date='22 вересня 2026 року',city='Київ',
  roles=['Невролог, дитячий невролог, епілептолог','10 років плідної медичної практики','Основний напрямок: епілептологія та високоточна діагностика, електроенцефалографія (ЕЕГ)','Професійні консультації щодо захворювань нервової системи для дітей та дорослих'],
  reasons=['За високий професіоналізм і вагомий внесок у неврологію та епілептологію;','За впровадження високоточної діагностики (ЕЕГ) на благо пацієнтів;','За турботу про здоров’я нервової системи дітей і дорослих;','За 10 років сумлінного служіння медицині та вірність клятві «Primum non nocere».'],
  en=dict(name='Yevhen Markin',lines=['Yevhen','Markin'],country='Ukraine',date='September 22, 2026',
   roles=['Neurologist, paediatric neurologist, epileptologist','10 years of fruitful medical practice','Main field: epileptology and high-precision diagnostics, electroencephalography (EEG)','Professional consultations on nervous system disorders for children and adults'],
   reasons=['For high professionalism and a significant contribution to neurology and epileptology;','For introducing high-precision diagnostics (EEG) for the benefit of patients;','For caring for the nervous-system health of children and adults;','For 10 years of conscientious service to medicine and fidelity to the oath “Primum non nocere”.']),
  ph=[('award-set.jpg','Диплом, Орден і посвідчення','Diploma, Order and certificate'),('photo.jpg','Кавалер Ордена','Holder of the Order'),('diploma-web.jpg','Диплом кавалера Ордена','Diploma of the holder of the Order')]),
 dict(slug='nazarii-melnyk',page='nazarii-melnyk',name='Назарій Мельник',lines=['Назарій','Мельник'],g='m',country='Україна · Канада',no='006',date='7 липня 2026 року',city='Київ',
  roles=['Лікар-реабілітолог, висококваліфікований фахівець у сфері неврології та нейрореабілітації','Відновлення здоров’я, функціонального руху та покращення якості життя людей','Повертає людям силу, рухливість, впевненість у собі та віру у краще майбутнє','Продовжує професійний шлях у Торонто, Канада'],
  reasons=['За сумлінну працю, високий професіоналізм і вагомий внесок у сферу неврологічної реабілітації;','За щире служіння людям, доброту, людяність і професійну гідність;','За поєднання глибоких знань у неврології та реабілітації з турботою, що дає людям підтримку, надію та відновлення;','За гідне представлення високого рівня фаховості та культури праці в Торонто, Канада, і незламну відданість своєму покликанню.'],
  en=dict(name='Nazarii Melnyk',lines=['Nazarii','Melnyk'],country='Ukraine · Canada',date='July 7, 2026',
   roles=['Rehabilitologist, highly qualified specialist in neurology and neurorehabilitation','Restoring health and functional movement, improving people’s quality of life','Gives people back strength, mobility, self-confidence and faith in a better future','Continues his professional path in Toronto, Canada'],
   reasons=['For conscientious work, high professionalism and a significant contribution to neurological rehabilitation;','For sincere service to people, kindness, humanity and professional dignity;','For combining deep knowledge of neurology and rehabilitation with care that gives people support, hope and recovery;','For worthily representing a high level of expertise and work culture in Toronto, Canada, and unwavering devotion to his calling.']),
  ph=[('award-set.jpg','Диплом, Орден і посвідчення','Diploma, Order and certificate'),('order.jpg','Знак Ордена Гіппократа','Insignia of the Order of Hippocrates'),('diploma-web.jpg','Диплом кавалера Ордена','Diploma of the holder of the Order')]),
]
for l in LAU:
    ph=[]
    for f,u,e in l.pop('ph'):
        p=f'laureates/{l["page"]}/{f}'; w,h=Image.open(p).size
        ph.append(dict(src='../../'+p,w=w,h=h,cap=u,cap_en=e))
    l.update(joint=False,kind='set',img=ph[0]['src'],w=ph[0]['w'],h=ph[0]['h'],photos=ph)

os.makedirs(D+'img',exist_ok=True); os.makedirs(D+'fx',exist_ok=True)
# знак Ордена без тла — з 3D-знімка анфас, контур із карти висот
c=Image.open('order-hippocrates/3d/c.webp').convert('RGB'); a=Image.open('order-hippocrates/3d/h.webp').convert('RGB').split()[1]
a=a.point(lambda v:max(0,min(255,int((v-70)*2.6)))); o=c.convert('RGBA'); o.putalpha(a); o=o.crop(a.getbbox())
o.resize((760,round(760*o.height/o.width)),Image.LANCZOS).save(D+'img/order-star.webp',quality=90,method=6)
i=o.copy(); i.thumbnail((128,128),Image.LANCZOS); i.save(D+'img/star-icon.png')
W,H=o.size; bx=a.getbbox()
gems=[[round((x*884-bx[0])/W*100,1),round((y*884-bx[1])/H*100,1)] for x,y in ((.4937,.2193),(.7786,.4944),(.5015,.7794),(.2178,.4951))]

wr(D+'data.js','window.BOOK='+json.dumps(dict(site=SITE,root=SITE+D,root_en=SITE+D+'en/',laureates=LAU),ensure_ascii=False)+';\n')

css=rd(C+'book.css').replace('Альманах кавалерів Всесвітнього Ордена Золотої Зірки «Кредо»','Альманах кавалерів Ордена Гіппократа «Гранд Доктор»')
css+='''
/* розвороти Ордена Гіппократа: символіка, місія, девіз */
.hp-l{list-style:none;flex:1;display:flex;flex-direction:column;justify-content:space-evenly;margin-top:calc(var(--u)*2)}
.hp-l b{display:block;font:700 calc(var(--u)*4.7)/1.1 "Cormorant Garamond","FreeSerif",serif;color:var(--blue)}
.hp-l li>span{display:block;margin-top:calc(var(--u)*.8);font:500 calc(var(--u)*3.65)/1.28 "Cormorant Garamond","FreeSerif",serif;color:var(--ink)}
.hp-l.go b{font-size:calc(var(--u)*4.3)}.hp-l.go li>span{font-size:calc(var(--u)*3.45)}
.pg.prose p{font-size:calc(var(--u)*3.25)!important;line-height:1.32;margin-top:calc(var(--u)*1.7)}
.hp h3{font:700 calc(var(--u)*6.6)/1.1 "Cormorant Garamond","FreeSerif",serif;color:var(--blue);text-align:center}
.hp-w{margin-top:calc(var(--u)*5);font:italic 500 calc(var(--u)*4)/1.38 "Cormorant Garamond","FreeSerif",serif;color:var(--ink);text-align:center;text-wrap:balance}
.toc.short ol{flex:none;justify-content:flex-start;gap:calc(var(--u)*3.4);margin-top:calc(var(--u)*7)}.toc.short .medal{width:calc(var(--u)*42);height:calc(var(--u)*42);margin:auto}
.toc.short li a{font-size:calc(var(--u)*4.6)}
'''
wr(D+'book.css',css)
shutil.copy(C+'fx/fx.css',D+'fx/fx.css'); shutil.copy(S+'fx/starsky.js',D+'fx/starsky.js')
fx=rd(S+'fx/fx.js'); fx=re.sub(r'const STAR=.*?;','const STAR='+json.dumps(gems)+', PHOTO=STAR;',fx).replace('Ордена Золотої Зірки культурної дипломатії','Ордена Гіппократа «Гранд Доктор»').replace('двох діамантів','чотирьох каменів')
wr(D+'fx/fx.js',fx)

# ---------- book.js ----------
b=rd(S+'book.js')
TX=rd('tools/hippokrat_book_tx.js').strip()
i0=b.index('const TX={'); i1=b.index('}}[LANG];')+len('}}[LANG];')
b=b[:i0]+TX+b[i1:]
b=b.replace('кавалерів Всесвітнього Ордена Золотої Зірки культурної дипломатії','кавалерів Ордена Гіппократа «Гранд Доктор»',1)
b=b.replace('const FIRST_L=7;','const FIRST_L=9;')
j0=b.index('const HALF='); j1=b.index('L.forEach((l,i)=>{\n')
b=b[:j0]+'''const secLi=([t,n])=>`<li><a href="#spread-${Math.floor((n+1)/2)+1}" data-pg="${n}"><span class="nm fit">${t}</span><span class="dots"></span><span class="n">${n}</span></a></li>`;
const hp=(cls,n,h)=>P.push({cls:"paper "+(n%2?"back":"front"),html:`<div class="pg ${cls}"><i class="frame"></i>${h}<div class="folio">${n}</div></div>`});
hp("toc short",4,`<h3>${TX.toc}</h3><i class="orn"></i><ol>${TX.secs.map(secLi).join("")}${L.map(tocLi).join("")}${secLi([TX.odeT,lauLeft(L.length)])}</ol>${medal}`);
hp("title motto",5,`${medal}<div class="aw">${ORDER}</div><h2 class="serif mh">${TX.mh}</h2><div class="tm">${TX.motto}</div>`);
hp("hp",6,`<h3>${TX.symH}</h3><i class="orn"></i><ul class="hp-l">${TX.sym.map(([h,p])=>`<li><b>${h}</b><span>${nw(p)}</span></li>`).join("")}</ul>`);
hp("hp",7,`<h3>${TX.goalH}</h3><i class="orn"></i><ul class="hp-l go">${TX.goals.map(([h,p])=>`<li><b>${h}</b><span>${p}</span></li>`).join("")}</ul>`);
hp("title motto",8,`${medal}<h2 class="serif mh">Primum non nocere</h2><div class="tm">${TX.oathT}</div><p class="hp-w">${TX.oathP}</p>`);
'''+b[j1:]
b=b.replace('const a=e.target.closest("a[data-go]");','const pgA=e.target.closest("a[data-pg]"); if(pgA){e.preventDefault();goPage(+pgA.dataset.pg);return;}\n  const a=e.target.closest("a[data-go]");')
b=b.replace('else if(s===3) label=Q.s3;','else if(s===3) label=Q.s3; else if(s===4) label=Q.s4;')
assert 'data-pg]' in b and 'Q.s4' in b
wr(D+'book.js',b)

# ---------- шапка ----------
def names(t):
    for x,y in [('order-golden-star/en/','order-hippocrates/?lang=en'),('order-golden-star/knyha','order-hippocrates/knyha'),('order-golden-star/','order-hippocrates/'),
      ('Орден Золотої Зірки<','Орден Гіппократа<'),('Order of the Golden Star<','Order of Hippocrates<')]: t=t.replace(x,y)
    return t
ch=names(rd(S+'chrome.js')).replace('order-hippocrates/\\"','order-hippocrates/?lang=uk\\"'); wr(D+'chrome.js',ch)
shutil.copy(S+'lang.js',D+'lang.js')

# ---------- сторінки ----------
UA='Всесвітнього Ордена Золотої Зірки Гіппократа «Гранд Доктор»'; EN='World Order of the Golden Star of Hippocrates “Grand Doctor”'
def page(lang,slug=None):
    e=lang=='en'; t=names(rd(S+('en/' if e else '')+'index.html'))
    t=re.sub(r'<script type="application/ld\+json">.*?</script>\n?','',t,flags=re.S)
    t=re.sub(r'<meta name="claude:search"[^>]*>\n?','',t)
    title=(f'Almanac of the Holders — {EN}' if e else f'Альманах кавалерів — Всесвітній Орден Золотої Зірки Гіппократа «Гранд Доктор»')
    if slug:
        l=next(x for x in LAU if x['slug']==slug); title=(l['en']['name'] if e else l['name'])+' — '+title
    t=re.sub(r'<meta (?:property="og:|name="twitter:)[^>]*>\n?','',t)  # усі og:/twitter: пише almanac_cards.py meta
    t=re.sub(r'<title>.*?</title>',f'<title>{title}</title>',t,flags=re.S)
    d=(f'The golden book of honour of the holders of the {EN}.' if e else f'Золота книга шани кавалерів {UA}: дипломи, знаки Ордена та підстави нагородження.')
    t=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{d}">',t)
    up=('../' if e else '')+('../' if slug else '')
    t=re.sub(r'<base href="[^"]*">',f'<base href="{up or "./"}">',t)
    t=re.sub(r'\?v=\d+"',f'?v={V}"',t)
    if slug:
        t=re.sub(r'window\.START=[^;]*;',f'window.START="{slug}";',t)
        t=re.sub(r'<link rel="alternate"[^>]*>\n?','',t)
    wr(D+('en/' if e else '')+(slug+'/' if slug else '')+'index.html',t)
for lg in('uk','en'):
    page(lg)
    for l in LAU: page(lg,l['slug'])
