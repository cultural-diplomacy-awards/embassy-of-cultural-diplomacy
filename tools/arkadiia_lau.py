# Зведений перелік лауреатів з усіх книг і сайтів (одна людина — один запис) для альманаху й журналу Академії Аркадія.
# Джерела: data.js усіх альманахів. Новий лауреат у будь-якому альманасі з'явиться тут після повторного збирання:
#   python3 tools/arkadiia_book.py && python3 tools/arkadiia_zhurnal.py
import json, os
from PIL import Image
def load(p):
    t=open(p,encoding='utf8').read(); return json.loads(t[t.index('window.BOOK=')+12:t.rindex('}')+1])['laureates']
AW={
 'cd':(('Міжнародна премія','«Культурна дипломатія»'),('International Award','“Cultural Diplomacy”'),'assets/nabir/dyplom-kolo.webp'),
 'gold':(('Всесвітній Орден Золотої Зірки','культурної дипломатії'),('World Order of the Golden Star','of Cultural Diplomacy'),'order-golden-star/knyha/img/order-star.webp'),
 'credo':(('Всесвітній Орден Золотої Зірки','«Кредо»'),('World Order of the Golden Star','“Credo”'),'order-credo/knyha/img/order-star.webp'),
 'velich':(('Міжнародна премія','«Велич Жінки України»'),('International Award','“Greatness of the Woman of Ukraine”'),'assets/nabir/hramota-velich-kolo.webp'),
 'velichO':(('Всесвітній Орден Зірки','«Велич Жінки України»'),('World Order of the Star','“Greatness of the Woman of Ukraine”'),'velich-zhinky-ukrainy/orden-knyha/img/order-star.webp'),
 'hip':(('Всесвітній Орден Гіппократа','«Гранд Доктор»'),('World Order of Hippocrates','“Grand Doctor”'),'order-hippocrates/knyha/img/order-star.webp'),
 'go':(('Всесвітній Орден','«Гранди Одеси»'),('World Order','“Grandees of Odessa”'),'grandy-odesy/order.webp'),
 'zas':(('Почесне звання','«Заслужений митець України»'),('Honorary title','“Honoured Artist of Ukraine”'),'zasluzhenyi/knyha/img/order-star.webp'),
}
SRC=[('cd','knyha/data.js'),('gold','order-golden-star/knyha/data.js'),('credo','order-credo/knyha/data.js'),('hip','order-hippocrates/knyha/data.js'),
 ('velich','velich-zhinky-ukrainy/knyha/data.js'),('velichO','velich-zhinky-ukrainy/orden-knyha/data.js'),('zas','zasluzhenyi/knyha/data.js')]
KUZ=dict(slug='valerii-kuznetsov',page=None,name='Валерій Кузнецов',lines=['Валерій','Кузнецов'],g='m',country='Україна',no='104',date='22 серпня 2024 року',city='Київ',
 roles=['Музикант, чиє серце б’ється в ритмі юних талантів України','Натхненник і організатор міжнародних та всеукраїнських дитячих і юнацьких музичних конкурсів та фестивалів'],
 reasons=['За грандіозний внесок у музичне життя Одеси;','За самовіддану працю, завдяки якій сцена стала гаванню для обдарованих дітей.'],
 en=dict(name='Valerii Kuznetsov',lines=['Valerii','Kuznetsov'],country='Ukraine',date='August 22, 2024',
  roles=['A musician whose heart beats in time with the young talents of Ukraine','Inspirer and organiser of international and all-Ukrainian children’s and youth music competitions and festivals'],
  reasons=['For a grandiose contribution to the musical life of Odesa;','For selfless labour thanks to which the stage has become a harbour for gifted children.']))
DRA=dict(slug='liudmyla-drahomaretska',page=None,url='zasluzhenyi/',name='Людмила Драгомарецька',lines=['Людмила','Драгомарецька'],g='f',country='Україна',no='139',date='14 вересня 2026 року',city='Київ',
 roles=['Художниця, чий пензель оживляє море','Членкиня Спілки мариністів міста Одеси'],
 reasons=['За осяйний талант живописця і натхненну працю на честь рідної культури;','За красу моря, яку мисткиня щедро дарує людям.'],
 en=dict(name='Liudmyla Drahomaretska',lines=['Liudmyla','Drahomaretska'],country='Ukraine',date='September 14, 2026',
  roles=['A painter whose brush brings the sea to life','Member of the Union of Marine Painters of Odesa'],
  reasons=['For a radiant gift of painting and inspired work in honour of her native culture;','For the beauty of the sea that the artist generously gives to people.']))
def ex(*a):
    for p in a:
        if os.path.exists(p): return p
def collect():
    P={}
    def add(k,l):
        s=l['slug']; l=dict(l); l.setdefault('en',{})
        for d,sep in((l,' '),(l['en'],' ')):
            if 'given' in d: d['name']=d['given']+sep+d['surname']; d['lines']=[d['given'],d['surname']]
        if 'g' not in l: l['g']='f'
        p=P.setdefault(s,dict(slug=s,page=l.get('page',s),name=l['name'],lines=l['lines'],g=l['g'],country=l.get('country') or 'Україна',city=l.get('city') or 'Київ',roles=l['roles'],reasons=l['reasons'],aw=[],
          en={x:l['en'].get(x) or 'Ukraine' for x in('name','lines','country','roles','reasons')}))
        if k=='cd' and l.get('aw')=='order': k='gold'
        if k not in [a['k'] for a in p['aw']]: p['aw'].append(dict(k=k,no=l.get('no'),date=l.get('date'),date_en=l['en'].get('date')))
    for k,f in SRC:
        for l in load(f): add(k,l)
    add('go',KUZ); add('zas',DRA)
    P['liudmyla-drahomaretska']['url']='zasluzhenyi/'; P['valerii-kuznetsov']['url']='grandy-odesy/'
    for s,p in P.items():
        q='laureates/%s/'%s; ks=[a['k'] for a in p['aw']]
        ph=ex('zlatotvir/img/z-%s.jpg'%s,q+'photo.jpg',q+'ceremony.jpg','laureates/%s-cd/ceremony.jpg'%s,q+'video-poster.jpg')
        doc=ex(q+'diploma-web.jpg','laureates/%s-credo/diploma-web.jpg'%s) if s!='valerii-kuznetsov' else 'grandy-odesy/kuznetsov-gramota.jpg'
        if s=='liudmyla-drahomaretska': doc='akademiia/drahomaretska.jpg'
        em=AW[ks[0]][2] if ks[0] not in('cd',) else 'assets/nabir/dyplom-s.webp'
        p['kind'],p['img']=('photo',ph) if ph else ('cert',doc) if doc else ('star',em)
        if s=='ihor-sokolyk': p['kind'],p['img']='star',AW['gold'][2] if 'gold' in ks else em
        if p['img'].endswith('dyplom-s.webp'): p['kind']='cert'
        p['w'],p['h']=Image.open(p['img']).size
        p['port']=ex(q+'portrait.jpg')
        p['med']=AW[ks[0]][2]
    G=['cd','gold','credo','velich','velichO','hip','go','zas']
    grp=lambda p:{'gold':'cd','velichO':'velich'}.get(p['aw'][0]['k'],p['aw'][0]['k'])
    out=sorted(P.values(),key=lambda p:G.index(grp(p)))
    for p in out: p['grp']=grp(p)
    return out
if __name__=='__main__':
    L=collect(); print(len(L))
    for p in L: print(p['grp'],p['slug'],[a['k'] for a in p['aw']],p['kind'],p['img'],p['w'],p['h'],len(p['roles']),max(map(len,p['roles'])))
