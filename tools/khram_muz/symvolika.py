"""Символіка, перенесена з сайту Ордена: ключі — українські фрагменти, переклади беруться зі словників order-nine-muses/i18n-{en,fr,el}.js."""
import re,json,sys
LI=[("Чаша-основа",50,88),("Колони і стіни",29,54),("Свічка",50,63),("Полум'я",49.5,42),("Білий камінь",49.5,51),("Купол",50,27),("Шишка",50,10)]
ORD=["Сходинка перша","Сходинка друга","Сходинка третя","Сходинка четверта","Сходинка п'ята","Сходинка шоста","Сходинка сьома"]
SY=["Зоряні німби (9)","Дев'ять муз","Лаврові гілки","Флер-де-лі","ORDO PRO CULTURA","Схрещені ключі","Коло девізу","Фініал-шишка","Ліхтар-храм","Свічка і білий камінь"]
s=open('order-nine-muses/index.html',encoding='utf8').read()
def objs(name):
    b=s[s.index('const '+name+'=['):];b=b[:b.index('\n];')]
    return {m[2]:dict(x=float(m[0]),y=float(m[1]),d=m[4],m=m[5]) for m in re.findall(r'x:([\d.]+),y:([\d.]+),t:"([^"]*)",c:"([^"]*)",\s*d:"((?:[^"\\]|\\.)*)",\s*m:"((?:[^"\\]|\\.)*)"',b) for m in [(m[0],m[1],m[2],m[3],m[4],m[5])]}
LS,SS=objs('LS'),objs('S')
PS=re.findall(r'\{l:"([^"]*)",t:"([^"]*)",r:(\d+),d:"([^"]*)"\}',s)
D={}
for l in('en','fr','el'):
    t=open(f'order-nine-muses/i18n-{l}.js',encoding='utf8').read()
    b=t[t.index('{'):t.index('\n};')+2];D[l]=json.loads(re.sub(r',\s*\}$','}',b))
from symvolika_el import EL
D['el']={**D['el'],**EL}
miss=set()
def tr(k):
    r=[k.replace("'","’")]
    for l in('en','fr','el'):
        v=D[l].get(k)
        if v is None:
            v=k
            if re.search('[а-яіїє]',k): miss.add((l,k))
        r.append(v)
    return tuple(r)

def zibraty_html(sp):
    """HTML розділів «Вертикаль світла» та «Атлас символів»"""
    T=lambda k:sp(tr(k));ST='<b class="sv-t"></b>';SB='<div class="sv-b"><b></b></div>'
    find=lambda a:next(t for t in re.findall(r'<p[^>]*>([^<]+)<',s) if t.startswith(a))
    def ob(cls,stage,items):
        n=len(items)
        return (f'<div class="obz {cls}" data-ob><div class="obs">{stage}</div><div class="sv io">{ST}<div class="sv-p"><div class="obt">'+
         ''.join(f'<div class="ob-i{" on" if i==0 else ""}">{t}</div>' for i,t in enumerate(items))+
         f'</div><div class="obn"><button type="button" data-d="-1" aria-label="‹"><svg viewBox="0 0 24 24"><path d="m15 5-7 7 7 7"/></svg></button><span>1 / {n}</span><button type="button" data-d="1" aria-label="›"><svg viewBox="0 0 24 24"><path d="m9 5 7 7-7 7"/></svg></button></div></div>{SB}</div></div>')
    pt=lambda i,x,yy,k:f'<button type="button" class="pt{" on" if i==0 else ""}" data-k="{i}" style="left:{x:.2f}%;top:{yy:.2f}%" aria-label="{k.replace(chr(39),chr(8217))}"></button>'
    trav=''.join(f'<i class="trav" style="--x1:{a}%;--y1:{b}%;--x2:{c}%;--y2:{d}%;animation-delay:{e}s"></i>' for a,b,c,d,e in((4,23,24,37,0),(96,23,76,37,1.7),(6,60,22,66,.9),(94,60,78,66,2.5)))
    lant='<div class="lst nebx"><img src="../lantern.webp" width="939" height="1305" loading="lazy" alt="Ліхтар у центрі знака Ордена"><i class="fl"></i><i class="pine"></i>'+trav+'<i class="sheen"></i></div>'+''.join(pt(i,x,yy,k) for i,(k,x,yy) in enumerate(LI))
    L=ob('obl',lant,[f'<p class="zn">{T(ORD[i])}</p><h3>{T(k)}</h3><p>{T(LS[k]["d"])}</p><p class="mn">{T(LS[k]["m"])}</p>' for i,(k,_,_) in enumerate(LI)])
    scr=lambda h,b,c='':f'<div class="sv io{c}">{ST}<div class="sv-p"><h3>{T(h)}</h3><div class="pr"></div>{b}</div>{SB}</div>'
    P=lambda a:f'<p>{T(find(a))}</p>'
    def mp(h):
        b=s[s.index('<h3>'+h+'</h3>'):];b=b[:b.index('</ul>')]
        return '<ul class="mpl">'+''.join(f'<li><b>{T(a)}</b>{T(c)}</li>' for a,c in re.findall(r'<li><b>([^<]+)</b><span>([^<]+)</span>',b))+'</ul>'
    ess='<div class="dva ess">'+scr('Ліхтар Діогена',P('Філософ Діоген'))+scr('Олива в світильнику',P('Світильник горить'))+scr('Світильник і людина',P('Ліхтар Ордена є')+mp('Світильник і людина')+P('Кожен кавалер'))+scr('Вогонь серед вогнів',P("Полум'я Ордена стоїть")+mp('Вогонь серед вогнів'))+'</div>'
    ess+='<div class="obz pin"><div class="obs"><svg class="spiral" id="spiral" viewBox="-50 -50 100 100" aria-hidden="true"></svg></div>'+scr('Шишка і третє око',P('Найвища точка')+P('Луски шишки')+P('Тому шишка'))+'</div>'
    f=lambda x,yy:((x-50.15)*1.10+50.1,(yy-7.9)*1.10+5)
    disc='<div class="orb"><i class="rays c"></i><i class="rays"></i><i class="rays b"></i><svg class="ring9" id="ring9" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="48.6"/></svg><div class="disc nebx"><div class="art" data-jewel3d="3d/" data-jewel3d-fit=".96" data-jewel3d-amp=".16"><img src="orden.webp" width="989" height="988" loading="lazy" alt="Орден Дев’яти Муз"></div><i class="sheen"></i></div>'+''.join(pt(i,*(6+.88*v for v in f(SS[k]['x'],SS[k]['y'])),k) for i,k in enumerate(SY))+'</div>'
    zir=re.search(r'<b>Золота зірка\.</b> (.*?)\';',s).group(1).replace("\\'","'")
    A=ob('oba',disc,[f'<h3>{T(k)}</h3><p>{T(SS[k]["d"])}</p><p class="mn">{T(SS[k]["m"])}</p>' for k in SY])
    R='<svg class="rings" id="rings" viewBox="0 0 100 100" aria-hidden="true"><defs><radialGradient id="cg"><stop offset="0" stop-color="#ffd27a"/><stop offset=".45" stop-color="#d8913a" stop-opacity=".55"/><stop offset="1" stop-color="#d8913a" stop-opacity="0"/></radialGradient></defs></svg><div class="rl">'+''.join(f'<button type="button" data-k="{i}"{" class=on" if i==0 else ""}>{T(p[0])}</button>' for i,p in enumerate(PS))+'</div>'
    W=ob('obr',R,[f'<h3>{T(p[1])}</h3><p>{T(p[3])}</p>' for p in PS])
    return dict(SYM_L=f'<div class="hd hs"><h2>{T("Вертикаль світла")}</h2>{P("Усе на знаку")}</div>'+L+ess,
      SYM_A=f'<div class="hd"><h2>{T("Атлас символів")}</h2>{P("Кожна деталь")}</div>'+A+f'<p class="zir">{T(zir)}</p>',
      SYM_W=f'<div class="hd"><h2>{T("Шлях до світла")}</h2>{P("Знак Ордена є")}</div>'+W+'<div class="odyn">'+scr('Звідки походять ці кола',P("П'ять кіл не")+P('Таке прочитання'))+'</div>')
