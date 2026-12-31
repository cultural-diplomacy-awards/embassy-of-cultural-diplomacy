#!/usr/bin/env python3
"""Особиста сторінка лауреата Всесвітнього Ордена «Гранди Одеси» (з 31.12.2026) за зразком laureates/oleksandr-kurinenko/.
Новий лауреат: запис у LAU (тексти чотирма мовами), у теку laureates/<slug>/ покласти hramota.jpg, hramota-web.jpg (грамота з печаткою й підписом) і orden.jpg
(фото знака), далі `python3 tools/grandy_laureat.py`, рядок у grandy-odesy/skhody/imena.js і запис у embassy/registry.js. Картинку og.jpg робить теж цей скрипт (Playwright)."""
import json,re,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
SITE="https://cultural-diplomacy-awards.github.io/embassy-of-cultural-diplomacy/"
ln=lambda s:f'<span class="ln">{s}</span>'
bl=lambda s:f'<span class="bl">{s}</span>'
b=lambda s:f'<b>{s}</b>'
LAU=[{"slug":"valerii-kuznetsov","no":"104","d":"22.08.2024","latin":["Valerii Mykolaiovych","Kuznetsov"],"file":"Hramota-Valerii-Kuznetsov.jpg","cert":None,
"desc":"Маестро юних талантів, який очолював Одеську філармонію. Всесвітній Орден «Гранди Одеси», рішення № 104 від 22 серпня 2024 року.",
"tags":["ГрандиОдеси","ВалерійКузнецов","МузикаОдеси","ЮніТаланти","ПосольствоКультурноїДипломатії","GrandeesOfOdessa","ValeriiKuznetsov","EmbassyOfCulturalDiplomacy"],
"uk":{"short":"Валерій Кузнецов","name":["Валерій","Миколайович","Кузнецов"],"gen":"Валерія Миколайовича Кузнецова","to":["Валерію Миколайовичу","Кузнецову"],"who":"натхненникові юних талантів, чиє серце б’ється в ритмі музики","date":"22 серпня 2024 року","country":"Україна","nom":"«Грандіозний внесок у музичне життя Одеси»",
 "roles":["Музикант, чиє серце б’ється в ритмі юних талантів України","Натхненник і організатор міжнародних та всеукраїнських дитячих і юнацьких музичних конкурсів та фестивалів","Очолював Одеську філармонію як директор і художній керівник"],
 "reasons":["За грандіозний внесок у музичне життя Одеси;","За натхненну організацію міжнародних та всеукраїнських дитячих і юнацьких музичних конкурсів і фестивалів;","За самовіддане служіння юним талантам, для яких сцена стала рідною гаванню."]},
"en":{"short":"Valerii Kuznetsov","name":["Valerii","Mykolaiovych","Kuznetsov"],"gen":"Valerii Mykolaiovych Kuznetsov","to":["Valerii Mykolaiovych","Kuznetsov"],"who":"an inspirer of young talents, whose heart beats to the rhythm of music","date":"August 22, 2024","country":"Ukraine","nom":"“Grandiose Contribution to Odessa’s Musical Scene”",
 "roles":["A musician whose heart beats in time with the young talents of Ukraine","Inspirer and organiser of international and all-Ukrainian children’s and youth music competitions and festivals","Led the Odesa Philharmonic as its director and artistic director"],
 "reasons":["For a grandiose contribution to the musical life of Odesa;","For the inspired organisation of international and all-Ukrainian children’s and youth music competitions and festivals;","For selfless service to young talents, for whom the stage has become a native harbour."]},
"de":{"short":"Valerii Kuznetsov","name":["Valerii","Mykolaiovych","Kuznetsov"],"gen":"Valerii Mykolaiovych Kuznetsov","to":["Valerii Mykolaiovych","Kuznetsov"],"who":"dem Inspirator junger Talente, dessen Herz im Rhythmus der Musik schlägt","date":"22. August 2024","country":"Ukraine","nom":"„Grandioser Beitrag zum Musikleben Odesas“",
 "roles":["Ein Musiker, dessen Herz im Takt der jungen Talente der Ukraine schlägt","Inspirator und Organisator internationaler und gesamtukrainischer Musikwettbewerbe und Festivals für Kinder und Jugendliche","Leitete die Philharmonie Odesa als Direktor und künstlerischer Leiter"],
 "reasons":["Für den grandiosen Beitrag zum Musikleben Odesas;","Für die inspirierte Organisation internationaler und gesamtukrainischer Musikwettbewerbe und Festivals für Kinder und Jugendliche;","Für den selbstlosen Dienst an jungen Talenten, denen die Bühne zum heimatlichen Hafen wurde."]},
"fr":{"short":"Valerii Kuznetsov","name":["Valerii","Mykolaïovytch","Kuznetsov"],"gen":"Valerii Mykolaïovytch Kuznetsov","to":["Valerii Mykolaïovytch","Kuznetsov"],"who":"inspirateur des jeunes talents, dont le cœur bat au rythme de la musique","date":"22 août 2024","country":"Ukraine","nom":"« Contribution grandiose à la vie musicale d’Odesa »",
 "roles":["Un musicien dont le cœur bat au rythme des jeunes talents d’Ukraine","Inspirateur et organisateur de concours et festivals de musique internationaux et nationaux pour enfants et jeunes","A dirigé la Philharmonie d’Odesa comme directeur et directeur artistique"],
 "reasons":["Pour une contribution grandiose à la vie musicale d’Odesa ;","Pour l’organisation inspirée de concours et festivals de musique internationaux et nationaux pour enfants et jeunes ;","Pour un service dévoué aux jeunes talents, dont la scène est devenue le port d’attache."]}}]
# слова сторінки
W={"uk":dict(w="Всесвітній Орден",o="«Гранди Одеси»",dip="Грамота",dipO="Грамота Ордена",zoom="🔍 Збільшити",dl="⬇️ Завантажити грамоту",back="← На головну",by="За рішенням громадської організації",emb="«Посольство культурної дипломатії»",giv="присвоюється",sub="Гранд Одеси",pe="⚓ Шлях і покликання",ph="Діяльність",re="🎯 Підстави нагородження",rh="За що вшановується",no="Рішення",da="Дата",ci="Місто",city="Київ",sh="🔗 Поділитися",pr="🖨️ Друкувати",ta="🏛️ Про Орден",co="Посилання скопійовано",ft="ГО «Посольство культурної дипломатії»",oe="🌟 Знак Ордена",ohp="Море і небо, гавань і сходи, шлях і повернення додому зійшлися в цьому сяйливому знаку. Кавалер Ордена носить біля серця саму Одесу.",nm="Номінація",cap="Орден у парадному футлярі",st="🪜 Сходинка № {n} на Сходах Грандів",cert="Посвідчення до Ордена",al="{d} {g}, {w} {o}"),
"en":dict(w="World Order",o="“Grandees of Odessa”",dip="Certificate",dipO="Certificate of the Order",zoom="🔍 Enlarge",dl="⬇️ Download certificate",back="← Home",by="By decision of the public organization",emb="“Embassy of Cultural Diplomacy”",giv="is conferred",sub="Grandee of Odessa",pe="⚓ Path and vocation",ph="Activities",re="🎯 Grounds for the award",rh="What the laureate is honoured for",no="Decision",da="Date",ci="City",city="Kyiv",sh="🔗 Share",pr="🖨️ Print",ta="🏛️ About the Order",co="Link copied",ft="Public Organization “Embassy of Cultural Diplomacy”",oe="🌟 Insignia of the Order",ohp="Sea and sky, harbour and stairs, the voyage and the way home have met in this radiant insignia. A Holder of the Order wears Odesa itself close to the heart.",nm="Nomination",cap="The Order in its ceremonial case",st="🪜 Step No. {n} on the Stairs of the Grandees",cert="Certificate card of the Order",al="{d}, {g}, {w} {o}"),
"de":dict(w="Weltorden",o="„Granden von Odessa“",dip="Urkunde",dipO="Urkunde des Ordens",zoom="🔍 Vergrößern",dl="⬇️ Urkunde herunterladen",back="← Startseite",by="Auf Beschluss der gemeinnützigen Organisation",emb="„Botschaft der Kulturdiplomatie“",giv="wird verliehen:",sub="Grande von Odessa",pe="⚓ Weg und Berufung",ph="Tätigkeit",re="🎯 Begründung",rh="Wofür geehrt wird",no="Beschluss",da="Datum",ci="Ort",city="Kyjiw",sh="🔗 Teilen",pr="🖨️ Drucken",ta="🏛️ Über den Orden",co="Link kopiert",ft="Gemeinnützige Organisation „Botschaft der Kulturdiplomatie“",oe="🌟 Zeichen des Ordens",ohp="Meer und Himmel, Hafen und Treppe, Weg und Heimkehr haben sich in diesem strahlenden Zeichen vereint. Ein Träger des Ordens trägt Odesa selbst am Herzen.",nm="Nominierung",cap="Der Orden in seinem festlichen Etui",st="🪜 Stufe Nr. {n} auf der Treppe der Granden",cert="Ausweis zum Orden",al="{d}, {g}, {w} {o}"),
"fr":dict(w="Ordre mondial",o="« Grands d’Odessa »",dip="Diplôme",dipO="Diplôme de l’Ordre",zoom="🔍 Agrandir",dl="⬇️ Télécharger le diplôme",back="← Accueil",by="Par décision de l’organisation publique",emb="« Ambassade de la diplomatie culturelle »",giv="est décerné à",sub="Grand d’Odessa",pe="⚓ Parcours et vocation",ph="Activités",re="🎯 Motifs de l’attribution",rh="Pour quels mérites",no="Décision",da="Date",ci="Ville",city="Kyiv",sh="🔗 Partager",pr="🖨️ Imprimer",ta="🏛️ À propos de l’Ordre",co="Lien copié",ft="Organisation publique « Ambassade de la diplomatie culturelle »",oe="🌟 Insigne de l’Ordre",ohp="La mer et le ciel, le port et l’escalier, le voyage et le retour se sont unis dans cet insigne rayonnant. Le chevalier de l’Ordre porte Odesa elle-même près du cœur.",nm="Nomination",cap="L’Ordre dans son écrin de cérémonie",st="🪜 Marche n° {n} de l’Escalier des Grands",cert="Certificat de l’Ordre",al="{d}, {g}, {w} {o}")}
def tx(p,l,n):
    q,w=p[l],W[l];al=w["al"].format(d=w["dip"],g=q["gen"],w=w["w"],o=w["o"]);O=ln(w["w"])+ln(w["o"])
    give=(bl(w["by"])+ln(b(w["emb"]))+bl(w["giv"])+ln(b(w["w"]))+ln(b(w["o"]))+(bl(q["who"]) if l!="fr" else "")+ln(b(q["to"][0]))+ln(b(q["to"][1])))
    if l=="en": give=bl(w["by"])+ln(b(w["emb"]))+bl("the")+ln(b(w["w"]))+ln(b(w["o"]))+bl("is conferred upon")+ln(b(q["to"][0]))+ln(b(q["to"][1]))+bl(q["who"])
    if l=="fr": give+=bl(q["who"])
    return {"dipEb":"📜 "+w["dip"],"dipH":ln(w["dipO"])+ln(w["o"]),"zoom":w["zoom"],"download":w["dl"],"dipAlt":al,"title":f'{q["short"]} · {w["w"]} {w["o"]}',"brand":w["o"].strip("«»“”„ \u00a0"),"brandSub":w["w"],"back":w["back"],
    "eyebrow":ln("⚓ "+w["w"])+ln(w["o"]),"name":"".join(map(ln,q["name"])),"countries":q["country"],"intro":give,"profileEb":w["pe"],"profileH":w["ph"],"reasonsEb":w["re"],"reasonsH":w["rh"],"mNo":w["no"],"mDate":w["da"],"mCity":w["ci"],"date":q["date"],"city":w["city"],"share":w["sh"],"print":w["pr"],"toAward":w["ta"],"copied":w["co"],"foot":w["ft"],"back2":f'{w["w"]} {w["o"]} →',
    "reasons":q["reasons"],"o2Eb":w["oe"],"o2H":O,"o2Name":f'{w["w"]} {w["o"]}',"o2P":bl(b(w["nm"]+":")+" "+q["nom"])+bl(w["ohp"]),"mCert":w["no"],"certCap":w["cap"],"certAlt":w["cap"],"posvCap":w["cert"],"stp":w["st"].format(n=n),**{f"role{i+1}":r for i,r in enumerate(q["roles"])}}
def build(p):
    s=open("laureates/oleksandr-kurinenko/index.html",encoding="utf8").read();sl=p["slug"]
    order=re.search(r'\["[^\]]*"%s"'%sl,open("grandy-odesy/skhody/imena.js",encoding="utf8").read())
    slugs=re.findall(r'"([a-z]+(?:-[a-z]+)+)"',open("grandy-odesy/skhody/imena.js",encoding="utf8").read().split("],\n[[")[0]);n=slugs.index(sl)+1
    T={l:tx(p,l,n) for l in ("uk","en","de","fr")};U=T["uk"]
    s=re.sub(r'const T = \{.*?\n\};\n',lambda m:"const T = "+json.dumps(T,ensure_ascii=False,indent=1)+";\n",s,flags=re.S)
    # голова
    s=re.sub(r"<title>.*?</title>",f'<title>{U["title"]}</title>',s)
    for k in ('name="description"','property="og:description"','name="twitter:description"'): s=re.sub(f'(<meta {k} content=")[^"]*',lambda m:m[1]+p["desc"],s)
    for k in ('property="og:title"','property="og:image:alt"','name="twitter:title"'): s=re.sub(f'(<meta {k} content=")[^"]*',lambda m:m[1]+U["title"],s)
    s=s.replace("laureates/oleksandr-kurinenko/","laureates/%s/"%sl).replace("../../assets/nabir/znak-ico.png","../../grandy-odesy/order.webp").replace("../../zasluzhenyi/medal-disk.webp","../../grandy-odesy/order.webp")
    # знак Ордена, фото, ролі, сходинка
    s=re.sub(r'<div class="med" .*?</div>',f'<div class="med" data-jewel3d="../../grandy-odesy/3d/" data-jewel3d-amp=".75"><img src="../../grandy-odesy/order.webp" width="1100" height="1100" data-t-alt="o2Name" alt=""></div>',s,flags=re.S)
    i=s.index('<a class="cert-shot" ');j=s.index('</div>\n</section>',i)
    shot=lambda f,k,c="":f'<a class="cert-shot{c}" href="{f}" target="_blank" rel="noopener"><img src="{f}" loading="lazy" data-t-alt="{k}" alt=""><span data-t="{k}"></span></a>\n    '
    s=s[:i]+(shot(p["cert"],"posvCap") if p["cert"] else "")+shot("orden.jpg","certCap"," cov")+f'<div class="actions"><a class="btn btn-gold" data-skh="{n}" href="../../grandy-odesy/skhody/#s{n}" data-t="stp"></a></div>\n  '+s[j:]
    ic="🎼🎹🏛️".replace("🏛️","🏛");i=s.index('<div class="roles">');j=s.index('</div>\n    </div>',i)
    s=s[:i]+'<div class="roles">\n'+"".join(f'        <div class="role txt"><span class="e">{ic[k%3]}</span><b data-t="role{k+1}"></b></div>\n' for k in range(len(p["uk"]["roles"])))+"      "+s[j:]
    s=s.replace("../../zasluzhenyi/","../../grandy-odesy/").replace("№ 121","№ "+p["no"]).replace("14.01.2026",p["d"]).replace("Hramota-Oleksandr-Kurinenko.jpg",p["file"])
    s=re.sub(r'<div class="latin">.*?</div>',lambda m:'<div class="latin">'+"".join(map(ln,p["latin"]))+"</div>",s)
    s=re.sub(r'<div class="tags">.*?</div>',lambda m:'<div class="tags">'+"".join(f"<span>#{t}</span>" for t in p["tags"])+"</div>",s,flags=re.S)
    # текст українською одразу в розмітці
    def fill(m):
        k=m[3];v=U.get(k);return m[0] if v is None else m[1]+v+"</"+m[2]+">"
    s=re.sub(r'(<(div|p|h1|h2|small|a|button)\b[^>]*data-t="(\w+)"[^>]*>)(?:(?!</\2>).)*</\2>',fill,s,flags=re.S)
    s=re.sub(r'(<(b|span)\b[^>]*data-t="(\w+)"[^>]*>)[^<]*</\2>',fill,s)
    s=re.sub(r'data-t-alt="(\w+)" alt="[^"]*"',lambda m:f'data-t-alt="{m[1]}" alt="{U[m[1]]}"',s)
    dim={f:__import__("PIL.Image",fromlist=["x"]).open(f"laureates/{sl}/{f}").size for f in ("hramota-web.jpg","orden.jpg")}
    s=s.replace('width="1400" height="1980"','width="%d" height="%d"'%dim["hramota-web.jpg"]).replace('<img src="orden.jpg"','<img src="orden.jpg" width="%d" height="%d"'%dim["orden.jpg"])
    s=s.replace("  fit();\n}\nfunction fit()",'  document.querySelectorAll("[data-skh]").forEach(a => a.href = `../../grandy-odesy/skhody/?lang=${code === "uk" ? "uk" : "en"}#s${a.dataset.skh}`);\n  fit();\n}\nfunction fit()')
    assert "Курін" not in s and "Kurinenko" not in s and "kurinenko" not in s and "zasluzhenyi" not in s and "митець" not in s,re.findall(r".{40}(?:[Кк]урін|urinenko|asluzhen|митець).{20}",s)
    open(f"laureates/{sl}/index.html","w",encoding="utf8").write(s)
def og(p):
    from playwright.sync_api import sync_playwright
    r=os.getcwd();q=p["uk"]
    h=f'''<style>@font-face{{font-family:C;src:url(file://{r}/grandy-odesy/skhody/cg.woff);font-weight:300 700}}*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:630px;background:radial-gradient(circle at 25% 50%,#1d4a86,#0a1b3b 62%,#060f24);color:#ffe9bb;font-family:C;display:flex;align-items:center;gap:44px;padding:36px 56px}}.o{{width:500px}}.g{{height:470px}}b{{display:block;font-size:80px;line-height:.98;color:#ffe3a3}}p{{font-size:34px;line-height:1.15;margin-bottom:18px}}i{{display:block;font:600 27px C;margin-top:22px;color:#cfe0f5;font-variant-numeric:lining-nums}}</style><img class=o src="file://{r}/grandy-odesy/order.webp"><div><p>Кавалер Всесвітнього Ордена<br>«Гранди Одеси»</p><b>{"<br>".join(q["name"])}</b><i>Рішення № {p["no"]} · {q["date"]} · Київ</i></div>'''
    open("/tmp/og.html","w").write('<meta charset=utf8>'+h)
    with sync_playwright() as pw:
        B=pw.chromium.launch();g=B.new_page(viewport={"width":1200,"height":630});g.goto("file:///tmp/og.html");g.wait_for_timeout(600);g.screenshot(path=f'laureates/{p["slug"]}/og.jpg',type="jpeg",quality=88);B.close()
if __name__=="__main__":
    for p in LAU: build(p);og(p);print("laureates/"+p["slug"]+"/")
