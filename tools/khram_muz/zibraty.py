"""Збирає order-nine-muses/khram/index.html. З кореня: python3 tools/khram_muz/zibraty.py"""
import json,re,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from teksty import M,T,S
D=os.path.dirname(os.path.abspath(__file__))+'/';L=('uk','en','fr','el');fx=json.load(open(D+'vohni.json'))
NB='\u00a0'
def esc(s): # лапки, розділові знаки й слова з дефісом не розриваються
    s=s.replace('« ','«'+NB).replace(' »',NB+'»').replace('PRO CULTURA','PRO'+NB+'CULTURA')
    s=re.sub(r' ([:;!?])',NB+r'\1',s).replace('&','&amp;').replace('<','&lt;')
    return re.sub(r"([\w’]+(?:-[\w’]+)+)",r'<span class="nw">\1</span>',s)
sp=lambda t:''.join(f'<span lang="{l}">{esc(x)}</span>' for l,x in zip(L,t))
h=open(D+'storinka.html',encoding='utf8').read()
h=re.sub(r'\{\{(\w+)\}\}',lambda m:sp(T[m.group(1)]),h)
o=''
# Музи з рисунків Романа (malunky/<муза>.jpg) стоять у його ніші: світильники там на інших місцях
FO=lambda k:f' data-f="{fx["foto"]["nx"]},{fx["foto"]["ny"]}"' 
for k,gr,t in M:
    g=lambda i:sp([t[l][i] for l in L])
    st=''.join(f'<p lang="{l}">{esc(p)}</p>' for l in L for p in t[l][3]);da=''.join(f'<p class="dar" lang="{l}">{esc(t[l][4])}</p>' for l in L)
    o+=f'''<article class="m"{FO(k)}><button aria-expanded="false" aria-controls="s-{k}"><span class="nk"><img src="{k}.webp" width="720" height="900" loading="lazy" alt="Мармурова статуя: {t['uk'][0]}"><img class="s" src="{k}-s.webp" width="720" height="900" loading="lazy" alt=""><canvas></canvas></span><span class="pl"><small>{gr}</small><span class="im">{g(0)}</span><em>{g(2)}</em></span></button></article>
<div class="sw" id="s-{k}"><div><div class="sv"><b class="sv-t"></b><div class="sv-p"><h3>{g(0)}</h3><p class="zn">{g(1)}</p>{st}{da}</div><div class="sv-b"><b></b></div></div></div></div>
'''
# символіка, фонар і живий Орден із сайту Ордена (symvolika.py)
import symvolika
for k,v in symvolika.zibraty_html(sp).items(): h=h.replace('{%'+k+'%}',v)
if symvolika.miss: print('НЕМАЄ ПЕРЕКЛАДУ:',symvolika.miss)
h=h.replace('MUZY',o,1).replace('KOLONY',''.join(f'<div class="kol" style="--x:{x}"></div>' for x in(-2.0,-1.6,-1.2,-.8,-.40,.40,.8,1.2,1.6,2.0)))
h=h.replace('SLOVA',''.join(f'<li><b>{sp(a)}</b><span>{sp(b)}</span></li>' for a,b in S)).replace('HAIF',json.dumps(fx['hai']))
h=h.replace('TEXTS',json.dumps({k:dict(zip(L,T[k])) for k in('title','c','all')},ensure_ascii=False)).replace('ZALAF',json.dumps(fx['zala'])).replace('LIKHF',json.dumps(fx['likh'])).replace('NX,NY',f"{fx['nx']},{fx['ny']}")
import hashlib
h=h.replace('HAIK','hai-k.webp?v='+hashlib.md5(open('order-nine-muses/khram/hai-k.webp','rb').read()).hexdigest()[:8])
ver=lambda m:m.group(1)+m.group(2)+'?v='+hashlib.md5(open('order-nine-muses/khram/'+m.group(2),'rb').read()).hexdigest()[:8]
h=re.sub(r'((?:src|srcset|href)="|url\()([\w-]+\.webp)',ver,h) # новий рисунок одразу видно, без старого кешу
open('order-nine-muses/khram/index.html','w',encoding='utf8').write(h);print(len(h))
