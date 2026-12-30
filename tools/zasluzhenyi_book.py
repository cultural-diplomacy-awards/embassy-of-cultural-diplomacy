# Альманах «Заслужений митець України»: zasluzhenyi/knyha/
# Запуск з кореня: python3 tools/zasluzhenyi_book.py  → потім (сервер 8765)
#   python3 tools/almanac_cards.py covers cards meta only=zasluzhenyi/knyha/
# Механіка й стилі — з order-hippocrates/knyha/. Тексти — tools/zasluzhenyi_book_tx.js.
# Новий лауреат: запис у LAU (нижче) → обидві команди. Файли в knyha/ вручну не правити.
import json, os, re, shutil
from PIL import Image
S='order-hippocrates/knyha/'; D='zasluzhenyi/knyha/'
SITE='https://cultural-diplomacy-awards.github.io/embassy-of-cultural-diplomacy/'
V='202612281700'
rd=lambda p:open(p,encoding='utf8').read()
def wr(p,t):
    os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w',encoding='utf8').write(t)
def sub(t,x,y):
    assert x in t,x[:70]; return t.replace(x,y)

# ph: (шлях від кореня, підпис укр., підпис англ.); перша світлина — на лівій сторінці розвороту
LAU=[
 dict(slug='hanna-andriushchenko',page='hanna-andriushchenko',name='Ганна Валеріївна Андрющенко',lines=['Ганна Валеріївна','Андрющенко'],g='f',country='Україна · Велика Британія',no='141',date='14 грудня 2026 року',city='Київ',
  roles=['Артистка балету, викладачка, балетмейстерка-репетиторка Українського муніципального академічного фольклорно-етнографічного ансамблю пісні та танцю «Калина» до 2022 року','Керівниця-хореографиня танцювальних колективів «Balamuty & Zorya» (Редінг, Велика Британія)','Директорка громадської організації «Soul’s ARK» (арттерапія через рух)','Викладачка українського танцю та хореографиня в українському клубі в Гринвічі (Лондон), викладачка української мови й танцю в українській школі «Родина»'],
  reasons=['За осяйний танцювальний дар і натхненну майстерність, віддані сцені та вихованню артистів;','За вірність українській культурі: рідний танець і рідне слово, що звучать завдяки їй у серцях дітей і дорослих далеко від дому;','За гідне представлення українського мистецтва у Великій Британії;','За світло для людей: проєкт «Танці для душі», що дарує емігрантам у Дідкоті підтримку, надію і радість руху.'],
  en=dict(name='Hanna Andriushchenko',lines=['Hanna','Andriushchenko'],country='Ukraine · United Kingdom',date='December 14, 2026',
   roles=['Ballet dancer, teacher and ballet master-repetiteur of the Ukrainian Municipal Academic Folklore and Ethnographic Song and Dance Ensemble “Kalyna” (until 2022)','Director and choreographer of the dance groups “Balamuty & Zorya” (Reading, United Kingdom)','Director of the public organization “Soul’s ARK” (art therapy through movement)','Teacher of Ukrainian dance and choreographer at the Ukrainian club in Greenwich (London), teacher of Ukrainian language and dance at the Ukrainian school “Rodyna”'],
   reasons=['For a radiant gift of dance and inspired mastery devoted to the stage and to the nurturing of performers;','For devotion to Ukrainian culture: thanks to her, native dance and the native word resound in the hearts of children and adults far from home;','For worthily representing Ukrainian art in the United Kingdom;','For light given to people: the project “Dances for the Soul”, which brings emigrants in Didcot support, hope and the joy of movement.']),
  ph=[('zasluzhenyi/nabir.jpg','Грамота, медаль і посвідчення','Diploma, medal and certificate')]),
]
for l in LAU:
    ph=[]
    for p,u,e in l.pop('ph'):
        w,h=Image.open(p).size; ph.append(dict(src='../../'+p,w=w,h=h,cap=u,cap_en=e))
    l.update(joint=False,kind='set',img=ph[0]['src'],w=ph[0]['w'],h=ph[0]['h'],photos=ph)

for x in('img','fx'): os.makedirs(D+x,exist_ok=True)
o=Image.open('zasluzhenyi/medal-disk.webp').convert('RGBA'); o=o.crop(o.split()[3].getbbox())
m=o.resize((760,760),Image.LANCZOS); m.save(D+'img/order-star.webp',quality=92,method=6)
o.resize((128,128),Image.LANCZOS).save(D+'img/star-icon.png')
gems=[[19.5,14.5],[89.5,22.8],[96,67.8],[7.5,70.8],[51,2.8]]

wr(D+'data.js','window.BOOK='+json.dumps(dict(site=SITE,root=SITE+D,root_en=SITE+D+'en/',laureates=LAU),ensure_ascii=False)+';\n')

css=sub(rd(S+'book.css'),'aspect-ratio:887/878','aspect-ratio:1')
css+='''
/* «Заслужений митець України»: медаль на колодці, грамота й посвідчення, шлях до звання */
.cover .cv .award{width:100%}.cover .cv .award .ln{font:700 calc(var(--u)*8.4)/1.15 "Cormorant Garamond","FreeSerif",serif;letter-spacing:0}
.title .aw .ln{font:700 calc(var(--u)*6.4)/1.2 "Cormorant Garamond","FreeSerif",serif}
.hp h3{text-wrap:balance}
.cover .sub{font-size:calc(var(--u)*4.6)!important}
.cover .nest .medal.star{width:calc(var(--u)*52)}
.toc.short ol{gap:calc(var(--u)*2.5);margin-top:calc(var(--u)*5)}.toc.short .medal.star{width:calc(var(--u)*36)}
.medp{display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.medp>img{height:calc(var(--u)*96);width:auto;filter:drop-shadow(0 calc(var(--u)*1.4) calc(var(--u)*2) rgba(28,20,0,.45))}
.medp .aw{margin-top:calc(var(--u)*4);width:100%;font:600 calc(var(--u)*5)/1.25 "Cormorant Garamond","FreeSerif",serif;color:var(--blue)}
.hp-l.six b{font-size:calc(var(--u)*4.4)}.hp-l.six li>span{font-size:calc(var(--u)*3.6)}
.docs{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;gap:calc(var(--u)*4)}
.docs figure{margin:0;flex:1 1 0;text-align:center}.docs img{width:100%;height:auto;display:block;box-shadow:0 calc(var(--u)*1) calc(var(--u)*2.6) rgba(20,20,50,.45)}
.docs figcaption{margin-top:calc(var(--u)*2.4);font:600 calc(var(--u)*4)/1.2 "Cormorant Garamond","FreeSerif",serif;color:var(--blue)}
.docw{margin:0 0 calc(var(--u)*6);font:italic 500 calc(var(--u)*4)/1.36 "Cormorant Garamond","FreeSerif",serif;color:var(--ink);text-align:center;text-wrap:balance}
.mailw{text-align:center;margin-bottom:calc(var(--u)*4)}.mailw a{font:700 calc(var(--u)*4.6)/1.4 "Cormorant Garamond","FreeSerif",serif;color:var(--blue)}
.civic{font:500 calc(var(--u)*2.9)/1.35 "Cormorant Garamond","FreeSerif",serif;color:var(--ink);text-align:center;text-wrap:balance;margin-top:calc(var(--u)*3)}
'''
wr(D+'book.css',css)
shutil.copy(S+'fx/fx.css',D+'fx/fx.css'); shutil.copy(S+'fx/starsky.js',D+'fx/starsky.js')
fx=re.sub(r'const STAR=.*?;','const STAR='+json.dumps(gems)+', PHOTO=STAR;',rd(S+'fx/fx.js'))
wr(D+'fx/fx.js',fx.replace('Ордена Гіппократа «Гранд Доктор»','«Заслужений митець України»').replace('чотирьох каменів на кожному знаку','золотих відблисків на кожній медалі').replace('за Орденом','за медаллю'))

b=rd(S+'book.js'); TX=rd('tools/zasluzhenyi_book_tx.js').strip()
b=sub(b,'Книга-альманах кавалерів Ордена Гіппократа «Гранд Доктор»','Книга-альманах «Заслужений митець України»')
i0=b.index('const HU='); i1=b.index('}}[LANG];')+len('}}[LANG];'); b=b[:i0]+TX+b[i1:]
b=sub(b,'const FIRST_L=9;','const FIRST_L=11;')
b=sub(b,'<div class="tm">${TX.tm}</div></div>`});','<div class="tm">${TX.tm}</div><p class="civic">${nw(TX.civic)}</p></div>`});')
j0=b.index('hp("title motto",5'); j1=b.index('L.forEach((l,i)=>{\n')
b=b[:j0]+'''const list=(h,a,c="")=>`<h3>${h}</h3><i class="orn"></i><ul class="hp-l ${c}">${a.map(([t,p])=>`<li><b>${t}</b><span>${nw(p)}</span></li>`).join("")}</ul>`;
hp("medp",5,`<img src="../medal-2.webp" width="1260" height="2340" alt="${TX.ALT.star}"><div class="aw">${ORDER}</div>`);
hp("hp",6,list(TX.symH,TX.sym));
hp("hp",7,list(TX.artH,TX.art,"six"));
hp("hp",8,list(TX.forH,TX.fors));
hp("hp",9,`<h3>${TX.docH}</h3><i class="orn"></i><div class="docs"><figure><img src="../hramota.webp" width="1400" height="1980" alt="${TX.docA[0]}"><figcaption>${TX.docA[0]}</figcaption></figure><figure><img src="../posvidchennia.webp" width="1200" height="1716" alt="${TX.docA[1]}"><figcaption>${TX.docA[1]}</figcaption></figure></div><p class="docw">${TX.docP}</p>`);
hp("hp",10,list(TX.wayH,TX.way)+`<div class="mailw"><a href="mailto:grin_baron@ukr.net">grin_baron@ukr.net</a></div>`);
'''+b[j1:]
b=sub(b,'else if(s===4) label=Q.s4;','else if(s===4) label=Q.s4; else if(s===5) label=Q.s5;')
wr(D+'book.js',b)

def names(t):
    for x,y in [('order-hippocrates/','zasluzhenyi/'),('Орден Гіппократа<','Сайт звання<'),('Order of Hippocrates<','Title website<'),('Альманах кавалерів"','Альманах «Заслужений митець України»"'),('Almanac of the Holders"','Almanac “Honoured Artist of Ukraine”"')]: t=t.replace(x,y)
    return t
wr(D+'chrome.js',names(rd(S+'chrome.js')).replace('Альманах кавалерів\\"','Альманах\\"')); shutil.copy(S+'lang.js',D+'lang.js')
def page(lang,slug=None):
    e=lang=='en'; t=names(rd(S+('en/' if e else '')+'index.html'))
    title='Almanac “Honoured Artist of Ukraine”' if e else 'Альманах «Заслужений митець України»'
    if slug:
        l=next(x for x in LAU if x['slug']==slug); title=(l['en']['name'] if e else l['name'])+' — '+title
    t=re.sub(r'<meta (?:property="og:|name="twitter:)[^>]*>\n?','',t)
    t=re.sub(r'<title>.*?</title>',f'<title>{title}</title>',t,flags=re.S)
    d=('The golden book of honour of the laureates of the civic honorary title “Honoured Artist of Ukraine”.' if e else 'Золота книга шани лауреатів громадського почесного звання «Заслужений митець України»: медаль, грамота, імена митців та їхні заслуги.')
    t=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{d}">',t)
    up=('../' if e else '')+('../' if slug else '')
    t=re.sub(r'<base href="[^"]*">',f'<base href="{up or "./"}">',t)
    t=re.sub(r'\?v=\d+"',f'?v={V}"',t)
    if slug:
        t=re.sub(r'window\.START=[^;]*;',f'window.START="{slug}";',t); t=re.sub(r'<link rel="alternate"[^>]*>\n?','',t)
    wr(D+('en/' if e else '')+(slug+'/' if slug else '')+'index.html',t)
for lg in('uk','en'):
    page(lg)
    for l in LAU: page(lg,l['slug'])
