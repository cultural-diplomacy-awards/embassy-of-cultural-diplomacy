#!/usr/bin/env python3
"""Особиста сторінка лауреата звання «Заслужений митець України» за зразком laureates/oleksandr-kurinenko/ (з 2.01.2027).
Новий лауреат: запис у LAU, у теку laureates/<slug>/ покласти hramota.jpg (2800×3960), hramota-web.jpg (1400×1980) і posvidchennia.jpg (2860×2020), усі з печаткою й підписом;
далі `python3 tools/mytets_laureat.py`, запис у embassy/registry.js і блок на zasluzhenyi/index.html. og.jpg робить цей скрипт (Playwright)."""
import json,re,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
ln=lambda s:f'<span class="ln">{s}</span>'
LAU=[{"slug":"liudmyla-drahomaretska","no":"139","d":"14.09.2026","latin":["Liudmyla Anatoliivna","Drahomaretska"],"file":"Hramota-Liudmyla-Drahomaretska.jpg","icons":"🎨⚓",
"desc":"Художниця, членкиня Спілки мариністів міста Одеси. Почесне звання ГО «Посольство культурної дипломатії». Рішення № 139 від 14.09.2026, Київ.",
"tags":["ЗаслуженийМитецьУкраїни","ЛюдмилаДрагомарецька","МариністиОдеси","УкраїнськийЖивопис","ПосольствоКультурноїДипломатії","LiudmylaDrahomaretska","UkrainianArt","EmbassyOfCulturalDiplomacy"],
"uk":{"short":"Людмила Драгомарецька","name":["Людмила","Анатоліївна","Драгомарецька"],"gen":"Людмили Анатоліївни Драгомарецької","to":["Людмилі Анатоліївні","Драгомарецькій"],"who":"художниці, членкині Спілки мариністів міста Одеси","date":"14 вересня 2026 року",
 "roles":["Художниця","Членкиня Спілки мариністів міста Одеси"],
 "reasons":["За осяйний талант живописця і натхненну працю на честь рідної культури;","За красу моря, яку мисткиня щедро дарує людям."]},
"en":{"short":"Liudmyla Drahomaretska","name":["Liudmyla","Anatoliivna","Drahomaretska"],"gen":"of Liudmyla Anatoliivna Drahomaretska","to":["Liudmyla Anatoliivna","Drahomaretska"],"who":"is conferred upon the painter and member of the Union of Marine Painters of Odesa","date":"September 14, 2026",
 "roles":["Painter","Member of the Union of Marine Painters of Odesa"],
 "reasons":["For a radiant gift of painting and inspired work in honour of her native culture;","For the beauty of the sea that the artist generously gives to people."]},
"de":{"short":"Liudmyla Drahomaretska","name":["Liudmyla","Anatoliivna","Drahomaretska"],"gen":"von Liudmyla Anatoliivna Drahomaretska","to":["Liudmyla Anatoliivna","Drahomaretska"],"who":"der Malerin und Mitglied des Verbandes der Marinemaler der Stadt Odesa verliehen:","date":"14. September 2026",
 "roles":["Malerin","Mitglied des Verbandes der Marinemaler der Stadt Odesa"],
 "reasons":["Für die leuchtende malerische Gabe und die inspirierte Arbeit zu Ehren der heimatlichen Kultur;","Für die Schönheit des Meeres, die die Künstlerin den Menschen großzügig schenkt."]},
"fr":{"short":"Liudmyla Drahomaretska","name":["Liudmyla","Anatoliivna","Drahomaretska"],"gen":"de Liudmyla Anatoliivna Drahomaretska","to":["Liudmyla Anatoliivna","Drahomaretska"],"who":"est décerné à l’artiste peintre et membre de l’Union des peintres de marine d’Odesa","date":"14 septembre 2026",
 "roles":["Artiste peintre","Membre de l’Union des peintres de marine d’Odesa"],
 "reasons":["Pour un talent de peintre rayonnant et un travail inspiré en l’honneur de la culture de son pays ;","Pour la beauté de la mer que l’artiste offre généreusement aux gens."]}}]
GEN={"uk":"Олександра Григоровича Куріненка","en":"of Oleksandr Hryhorovych Kurinenko","de":"von Oleksandr Hryhorovych Kurinenko","fr":"d’Oleksandr Hryhorovych Kurinenko"}
def build(p):
    s=open("laureates/oleksandr-kurinenko/index.html",encoding="utf8").read();sl=p["slug"]
    m=re.search(r'const T = (\{.*?\n\});\n',s,re.S);T=json.loads(m[1])
    for l,t in T.items():
        q=p[l]
        for k in("dipAlt","certAlt"): assert GEN[l] in t[k];t[k]=t[k].replace(GEN[l],q["gen"])
        t["title"]=q["short"]+" — "+t["title"].split(" — ",1)[1]
        t["name"]="".join(map(ln,q["name"]));t["date"]=q["date"];t["reasons"]=q["reasons"]
        bls=re.findall(r'<span class="bl">.*?</span>',t["intro"]);x=t["intro"].replace(bls[-1],f'<span class="bl">{q["who"]}</span>')
        i=x.rindex('<span class="ln">',0,x.rindex('<span class="ln">'));t["intro"]=x[:i]+ln(f'<b>{q["to"][0]}</b>')+ln(f'<b>{q["to"][1]}</b> 🎨')
        for k in [k for k in t if re.fullmatch(r"role\d",k)]: del t[k]
        t.update({f"role{i+1}":r for i,r in enumerate(q["roles"])})
    U=T["uk"];s=s.replace(m[0],"const T = "+json.dumps(T,ensure_ascii=False,indent=1)+";\n")
    s=re.sub(r"<title>.*?</title>",f'<title>{U["title"]}</title>',s)
    for k in('name="description"','property="og:description"','name="twitter:description"'): s=re.sub(f'(<meta {k} content=")[^"]*',lambda m:m[1]+p["desc"],s)
    for k in('property="og:title"','property="og:image:alt"','name="twitter:title"'): s=re.sub(f'(<meta {k} content=")[^"]*',lambda m:m[1]+U["title"],s)
    s=s.replace("laureates/oleksandr-kurinenko/",f"laureates/{sl}/").replace("№ 121","№ "+p["no"]).replace("14.01.2026",p["d"]).replace("Hramota-Oleksandr-Kurinenko.jpg",p["file"])
    i=s.index('<div class="roles">');j=s.index('</div>\n    </div>',i)
    s=s[:i]+'<div class="roles">\n'+"".join(f'        <div class="role txt"><span class="e">{p["icons"][k]}</span><b data-t="role{k+1}"></b></div>\n' for k in range(len(p["uk"]["roles"])))+"      "+s[j:]
    s=re.sub(r'<div class="latin">.*?</div>',lambda m:'<div class="latin">'+"".join(map(ln,p["latin"]))+"</div>",s)
    s=re.sub(r'<div class="tags">.*?</div>',lambda m:'<div class="tags">\n      '+"".join(f"<span>#{t}</span>" for t in p["tags"])+"\n    </div>",s,flags=re.S)
    def fill(m): v=U.get(m[3]);return m[0] if v is None else m[1]+v+"</"+m[2]+">"
    s=re.sub(r'(<(div|p|h1|h2|small|a|button)\b[^>]*data-t="(\w+)"[^>]*>)(?:(?!</\2>).)*</\2>',fill,s,flags=re.S)
    s=re.sub(r'(<(b|span)\b[^>]*data-t="(\w+)"[^>]*>)[^<]*</\2>',fill,s)
    s=re.sub(r'data-t-alt="(\w+)" alt="[^"]*"',lambda m:f'data-t-alt="{m[1]}" alt="{U[m[1]]}"',s)
    assert not re.search(r"Курін|[Kk]urinenko|Олександр|Oleksandr|№ 121|січня|педагог",s),re.findall(r".{30}(?:Курін|urinenko|лександр|№ 121|січня|педагог).{20}",s)
    open(f"laureates/{sl}/index.html","w",encoding="utf8").write(s)
def og(p):
    from playwright.sync_api import sync_playwright
    r=os.getcwd();q=p["uk"]
    h=f'''<meta charset=utf8><style>*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:630px;background:radial-gradient(circle at 62% 35%,#1d3c70,#0d1b2e 90%);font-family:Lora,serif;color:#fff;text-align:center;position:relative}}body:after{{content:"";position:absolute;inset:16px;border:2px solid #c9a45c}}.g{{position:absolute;left:52px;top:46px;width:380px;box-shadow:0 14px 34px rgba(0,0,0,.6)}}.t{{position:absolute;left:450px;right:40px;top:44px}}.m{{width:150px}}p{{font-size:22.5px;color:#d4b06a;letter-spacing:.02em;white-space:nowrap}}b{{display:block;font-size:65px;line-height:1.1;margin:8px 0 12px}}i{{font-style:normal;display:block;font-size:26px;line-height:1.25;color:#e4c98f}}hr{{width:360px;border:0;border-top:2px solid #c9a45c;margin:16px auto}}u{{text-decoration:none;display:block;font-size:22px;line-height:1.45;color:#e9e4d8}}</style>
<img class=g src="file://{r}/laureates/{p["slug"]}/hramota-web.jpg"><div class=t><img class=m src="file://{r}/zasluzhenyi/medal-disk.webp"><p>ПОЧЕСНЕ ЗВАННЯ «ЗАСЛУЖЕНИЙ МИТЕЦЬ УКРАЇНИ»</p><b>{q["name"][0]}<br>{q["name"][-1]}</b><i>{"<br>".join(q["roles"])}</i><hr><u>Рішення № {p["no"]} · {p["d"]} · Київ</u><u>ГО «Посольство культурної дипломатії»</u></div>'''
    open("/tmp/og.html","w").write(h)
    with sync_playwright() as pw:
        B=pw.chromium.launch();g=B.new_page(viewport={"width":1200,"height":630});g.goto("file:///tmp/og.html");g.wait_for_timeout(700);g.screenshot(path=f'laureates/{p["slug"]}/og.jpg',type="jpeg",quality=88);B.close()
if __name__=="__main__":
    for p in LAU: build(p);og(p);print("laureates/"+p["slug"]+"/")
