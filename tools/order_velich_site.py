"""Сайт Ордена Зірки «Велич Жінки України»: order-velich/index.html + ad-astra.js. З кореня: python3 tools/order_velich_site.py
Тексти — виклики T(тег, українська, англійська, третя) в порядку сторінки. Кавалерки — з velich-zhinky-ukrainy/orden-knyha/data.js.
Номінації — order-velich/nominations.js (tools/velich_nominations.js; запускати перед цим файлом)."""
import json,re
from pathlib import Path
SKY=[]
def T(tag,uk,en,ru,a=''):
    SKY.append((tag,ru,a)); n=len(SKY)-1
    return f'<{tag}{a} lang="uk" data-n="{n}">{uk}</{tag}><{tag}{a} lang="en">{en}</{tag}>'
def S(uk,en,ru): return T('span',uk,en,ru)
def P(*ps):  # кілька абзаців: [(uk,en,ru),…]
    f=lambda i:''.join('<p>'+p[i]+'</p>' for p in ps)
    return T('div',f(0),f(1),f(2))
B='https://cultural-diplomacy-awards.github.io/embassy-of-cultural-diplomacy/'
U=B+'order-velich/'
STAR='../velich-zhinky-ukrainy/orden-knyha/img/order-star.webp'
D3='../velich-zhinky-ukrainy/orden-3d/'

# ---------- символіка: заголовок, абзаци, колір променів (r,g,b)
STEPS=[ # авторський опис Романа Каширіна (26.12.2026), українською дослівно
('255,205,110',('Восьмипроменева зірка','The eight-rayed star','Восьмилучевая звезда'),[
 ('Символ вічності, гармонії та виходу за межі буденного. Вона уособлює оновлення, яке лауреатка привносить у світ.',
  'A symbol of eternity, of harmony and of rising beyond the everyday. It embodies the renewal that the laureate brings into the world.',
  'Символ вечности, гармонии и выхода за пределы обыденного. Она олицетворяет обновление, которое лауреат привносит в мир.')]),
('255,226,160',('Золоте «пір’я»','The golden “plumage”','Золотые «перья»'),[
 ('Поверх зелених граней створює живе сяйво, що символізує світло внутрішньої сили, яке бачать інші.',
  'Laid over the green facets, it creates a living radiance that symbolises the light of inner strength which others behold.',
  'Поверх зелёных граней создают живое сияние, символизирующее свет внутренней силы, который видят другие.')]),
('190,214,255',('Князівський Тризуб','The princely Trident','Княжеский Трезубец'),[
 ('Давня тамга роду Рюриковичів та схема Світового Древа, що вкорінює власницю в генетичний код нації.',
  'The ancient tamga of the House of Rurik and the pattern of the World Tree, rooting its bearer in the genetic code of the nation.',
  'Древняя тамга рода Рюриковичей и схема Мирового Древа, укореняющая обладательницу в генетическом коде нации.')]),
('255,190,205',('Крилата Берегиня','The winged Berehynia','Крылатая Берегиня'),[
 ('Образ, що перегукується з монументальною фігурою на Майдані Незалежності. Сяйво над її головою відсилає до образу «Жони, одягненої в сонце» — символу материнської святості.',
  'An image that echoes the monumental figure on Independence Square in Kyiv. The radiance above her head recalls the “Woman clothed with the sun”, a symbol of maternal holiness.',
  'Образ, перекликающийся с монументальной фигурой на Майдане Независимости. Сияние над её головой отсылает к образу «Жены, облечённой в солнце», символу материнской святости.')]),
('255,214,120',('Колосся пшениці та вінець тріумфу','Ears of wheat and the wreath of triumph','Колосья пшеницы и венец триумфа'),[
 ('Знак достатку, зерно, що проростає майбутніми здобутками.',
  'A sign of abundance, the grain that sprouts into achievements to come.',
  'Знак достатка, зерно, прорастающее будущими свершениями.')]),
]
steps=''.join(f'<article data-ray="{l}"><h3>{S(*h)}</h3>{P(*ps)}</article>' for l,h,ps in STEPS)

# ---------- кавалерки
d=Path('velich-zhinky-ukrainy/orden-knyha/data.js').read_text(encoding='utf8')
L=json.loads(d[d.index('=')+1:].strip().rstrip(';'))['laureates']
ROLE={ # коротко, за записами альманаху
'liubov-hontaruk':('Письменниця, педагогиня, перекладачка','Writer, educator, translator','Писательница, педагог, переводчица','Любовь Романовна Гонтарук'),
'oksana-balaieskul':('Співачка, Заслужена артистка естрадних мистецтв України','Singer, Honoured Artist of Variety Arts of Ukraine','Певица, Заслуженная артистка эстрадных искусств Украины','Оксана Викторовна Балаескул'),
'vladyslava-melnykova':('Художниця, виконавиця, авторка проєкту «Київ крізь час»','Artist, singer, author of the project “Kyiv Through Time”','Художница, исполнительница, автор проекта «Киев сквозь время»','Владислава Александровна Мельникова'),
'kateryna-frumina':('Дизайнерка, засновниця бренду La Magnetique','Designer, founder of the brand La Magnetique','Дизайнер, основательница бренда La Magnetique','Екатерина Александровна Фрумина'),
'olena-ptashchenko':('Докторка економічних наук, професорка','Doctor of Economic Sciences, Professor','Доктор экономических наук, профессор','Елена Валерьевна Птащенко'),
'yevheniia-holovachova':('Фотомодель, фіналістка міжнародних конкурсів краси','Model, finalist of international beauty pageants','Фотомодель, финалистка международных конкурсов красоты','Евгения Александровна Головачёва'),
'iryna-holovatiuk-yuzefpolska':('Заслужена лікарка України, доцентка','Honoured Doctor of Ukraine, Associate Professor','Заслуженный врач Украины, доцент','Ирина Лионелиевна Головатюк-Юзефпольская'),
'yevheniia-kharsiuk':('Mrs Worldwide Ukraine 2024, магістриня фінансів','Mrs Worldwide Ukraine 2024, Master of Finance','Mrs Worldwide Ukraine 2024, магистр финансов','Евгения Юрьевна Харсюк'),
'iryna-balan':('Підприємиця, засновниця StDiamond Gallery','Entrepreneur, founder of StDiamond Gallery','Предпринимательница, основательница StDiamond Gallery','Ирина Георгиевна Балан'),
'stefaniia-didenko':('Громадська діячка, волонтерка','Public figure, volunteer','Общественный деятель, волонтёр','Стефания Сергеевна Диденко'),
'anna-hetsko':('Засновниця та директорка Агенції нерухомості «Монарх»','Founder and director of the “Monarch” Real Estate Agency','Основательница и директор Агентства недвижимости «Монарх»','Анна Дмитриевна Гецко')}
RC={'Україна':'Украина','Україна – Канада':'Украина – Канада','Україна – США':'Украина – США'}
nb=lambda s:re.sub(r'\S+-\S+',lambda m:f'<span class="nb">{m[0]}</span>',s)
def holder(l):
    r=ROLE.get(l['slug']) or (l['roles'][0],l['en']['roles'][0],l['roles'][0],l['given']+' '+l['surname'])
    return (f'<li><a data-q href="../laureates/{l["slug"]}/"><b>{S(nb(l["given"]+" "+l["surname"]),nb(l["en"]["given"]+" "+l["en"]["surname"]),nb(r[3]))}</b>'
      f'<em>{S(r[0],r[1],r[2])}</em><i>{S(l["country"],l["en"]["country"],RC.get(l["country"],l["country"]))}</i></a></li>')
holders=''.join(map(holder,L))
I='../velich-zhinky-ukrainy/orden-knyha/img/'
SHOTS=[('anna-hetsko','anna-hetsko-photo.jpg',720,1280,'50% 38%',('Анна Гецко','Anna Hetsko','Анна Гецко')),
('yevheniia-kharsiuk','yevheniia-kharsiuk-photo.jpg',1024,1536,'50% 20%',('Євгенія Харсюк','Yevheniia Kharsiuk','Евгения Харсюк')),
('iryna-holovatiuk-yuzefpolska','iryna-holovatiuk-yuzefpolska-photo.jpg',613,1024,'50% 62%',('Ірина Головатюк-Юзефпольська','Iryna Holovatiuk-Yuzefpolska','Ирина Головатюк-Юзефпольская')),
('vladyslava-melnykova','vladyslava-melnykova-photo2.jpg',1400,933,'50% 40%',('Владислава Мельникова','Vladyslava Melnykova','Владислава Мельникова')),
('iryna-balan','iryna-balan-photo.jpg',788,1400,'50% 45%',('Ірина Балан','Iryna Balan','Ирина Балан'))]
shots=''.join(f'<a data-q class="shot" href="../laureates/{s}/"><img src="{I}{f}" width="{w}" height="{h}" loading="lazy" alt="{n[0]}" style="object-position:{p}"><b>{S(*n)}</b></a>' for s,f,w,h,p,n in SHOTS)

# Гімн-Ода — дослівно з сайту премії (розділ #ode), переклади з його словників
_v=Path('velich-zhinky-ukrainy');_h=(_v/'index.html').read_text(encoding='utf8')
def _dic(f): return {json.loads(a):json.loads(b) for a,b in re.findall(r'("(?:[^"\\]|\\.)*"): ("(?:[^"\\]|\\.)*")',(_v/f).read_text(encoding='utf8'))}
_en,_sk=_dic('i18n-en.js'),_dic('ad-astra.js');_o=_h[_h.index('id="ode"'):];_o=_o[:_o.index('</section>')]
three=lambda s:(s,_en[s],_sk[s])
ode_h=S(*three(re.search(r'<h2>(.*?)</h2>',_o)[1]))
ode_p=T('p',*three(re.search(r'<p class="intro">(.*?)</p>',_o)[1]),' class="intro"')
ode=''.join(T('p',*('<br>'.join(x) for x in zip(*(three(l) for l in st.split('<br>'))))) for st in re.findall(r'<p>(.*?)</p>',_o))

NAV=[('symbol','Символіка','Symbolism','Символика'),('nominations','Номінації','Nominations','Номинации'),('way','Шлях до зірки','The path to the star','Путь к звезде'),('holders','Кавалерки','Holders','Кавалеры'),('almanac','Альманах','Almanac','Альманах'),('rytm','Журнал «РИТМ»','“RYTM” magazine','Журнал «РИТМ»'),('ode','Гімн-Ода','The Ode','Гимн-Ода'),('apply','Подати кандидатуру','Nominate','Предложить кандидатуру')]
nav=''.join(f'<a class="btn{" g" if i in ("almanac","rytm") else ""}" href="#{i}">{S(a,b,c)}</a>' for i,a,b,c in NAV)

css=Path('tools/order_velich.css').read_text(encoding='utf8')
js=Path('tools/order_velich.js').read_text(encoding='utf8')
DESC='Найвища відзнака на честь української жінки: опис і символіка Ордена, номінації, кавалерки, альманах. ГО «Посольство культурної дипломатії».'
TT='Всесвітній Орден Зірки «Велич Жінки України»'

# частини складаються в порядку сторінки (номери data-n потім перенумеровуються за розміткою)
html=f'''<!DOCTYPE html>
<html lang="uk" data-lang="uk"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TT}</title>
<meta name="description" content="{DESC}"><link rel="canonical" href="{U}"><meta name="theme-color" content="#4a0618">
<meta property="og:type" content="website"><meta property="og:site_name" content="ГО «Посольство культурної дипломатії»"><meta property="og:locale" content="uk_UA"><meta property="og:url" content="{U}"><meta property="og:title" content="{TT}"><meta property="og:description" content="{DESC}"><meta property="og:image" content="{U}og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../velich-zhinky-ukrainy/orden-knyha/img/star-icon.png"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,400;0,500;1,400&family=Yeseva+One&display=swap">
<style>
{css}
</style><link rel="preload" as="image" href="../assets/lyti/cyr.webp?v=202612290858">
</head><body>
<section id="top"><canvas id="silk" aria-hidden="true"></canvas><i class="gloss" aria-hidden="true"></i><i class="rim" aria-hidden="true"></i>
<header><a class="brand" data-emb href="../embassy/">{S('ГО «Посольство культурної дипломатії»','NGO “Embassy of Cultural Diplomacy”','ОО «Посольство культурной дипломатии»')}</a>
<div class="lang" role="group" aria-label="Мова / Language"><button data-set="uk" aria-pressed="true">УКР</button><button data-set="en" aria-pressed="false">ENG</button></div></header>
<div class="cover"><div class="jewel"><i class="halo" aria-hidden="true"></i><div class="order" data-jewel3d="{D3}" data-jewel3d-fit="1.02"><img src="{STAR}" width="851" height="772" alt="Орден Зірки «Велич Жінки України»: срібне сяйво, золота восьмипроменева зірка, синя емаль і постать жінки, злита з Тризубом"></div></div>
<div class="ttl"><h1 data-lyti="small,.foil">{T('span','<small>Всесвітній Орден Зірки</small><span class="foil">Велич <span class="l2">Жінки</span> <span class="l2">України</span></span>','<small>World Order of the Star</small><span class="foil en">Greatness of the <span class="l2">Woman</span> <span class="l2">of Ukraine</span></span>','<small>Всемирный Орден Звезды</small><span class="foil en">Величие <span class="l2">Женщины</span> <span class="l2">Украины</span></span>')}</h1>
<div data-snv-up></div>
{T('p','Коштовна зірка для тієї, чиє життя саме стало світлом. Найвища шана красі, мудрості й незламній силі української жінки.','A jewelled star for the woman whose own life has become light. The highest tribute to the beauty, wisdom and unbreakable strength of the Ukrainian woman.','Драгоценная звезда для той, чья жизнь сама стала светом. Высшая почесть красоте, мудрости и несокрушимой силе украинской женщины.')}
<div class="go"><a class="btn g" href="#symbol">{S('Роздивитися Орден','Explore the Order','Рассмотреть Орден')}</a><a class="btn" href="#apply">{S('Подати кандидатуру','Nominate a candidate','Предложить кандидатуру')}</a></div></div></div>
<nav aria-label="Розділи">{nav}</nav>
<div class="soc" data-snv-slot></div>
</section>

<section id="about"><div class="w two"><h2>{S('Зірка, що обирає найвеличніших','The star that chooses the greatest','Звезда, избирающая величайших')}</h2>
{P(('Є жінки, після яких світ стає яснішим. Вони рятують життя, відкривають істини, співають так, що завмирає серце, будують справу, виховують покоління й несуть ім’я України на найвищі сцени планети. Для них створено Всесвітній Орден Зірки <span class="nb">«Велич Жінки України»</span>.',
 'There are women after whom the world grows brighter. They save lives, discover truths, sing until the heart stands still, build enterprises, raise generations and carry the name of Ukraine to the highest stages of the planet. For them the World Order of the Star “Greatness of the Woman of Ukraine” was created.',
 'Есть женщины, после которых мир становится светлее. Они спасают жизни, открывают истины, поют так, что замирает сердце, создают дело, воспитывают поколения и несут имя Украины на высочайшие сцены планеты. Для них создан Всемирный Орден Звезды «Величие Женщины Украины».'),
('Це вершина шляху, який починається з <a class="u" data-prize href="../velich-zhinky-ukrainy/">Міжнародної премії «Велич Жінки України»</a>. Лауреатка премії отримує почесну грамоту, а найвидатніших громадська організація «Посольство культурної дипломатії» увінчує Орденом.',
 'It is the summit of a path that begins with the <a class="u" data-prize href="../velich-zhinky-ukrainy/">International Award “Greatness of the Woman of Ukraine”</a>. A laureate of the Award receives a Certificate of Honour, and the most outstanding are crowned with the Order by the public organization “Embassy of Cultural Diplomacy”.',
 'Это вершина пути, который начинается с <a class="u" data-prize href="../velich-zhinky-ukrainy/">Международной премии «Величие Женщины Украины»</a>. Лауреат премии получает почётную грамоту, а самых выдающихся общественная организация «Посольство культурной дипломатии» венчает Орденом.'))}</div></section>

<section id="symbol"><div class="w"><div class="two"><h2>{S('Опис Ордена і таємниця його символів','The Order described and its symbols revealed','Описание Ордена и тайна его символов')}</h2>
{P(('Гортайте далі, і Орден оживе у сяйві променів, відкриваючи свої таємниці одну за одною.','Scroll on, and the Order will come alive in a blaze of rays, revealing its secrets one by one.','Листайте дальше, и Орден оживёт в сиянии лучей, открывая свои тайны одну за другой.'),)}</div>
<div class="look"><div class="fig"><canvas id="rays" aria-hidden="true"></canvas><div class="order" data-jewel3d="{D3}" data-jewel3d-fit="1.02"><img src="{STAR}" width="851" height="772" alt=""></div></div><div class="steps">{steps}</div></div></div></section>

<section id="nominations"><div class="w"><div class="two"><h2>{S('Номінації','Nominations','Номинации')}</h2>{P(('Величі тісно в межах однієї справи. Орден вшановує жінок у тих самих номінаціях, що й Міжнародна премія «Велич Жінки України»: від порятунку життів до високої моди, від науки до вокального мистецтва.','Greatness cannot be confined to a single calling. The Order honours women in the same nominations as the International Award “Greatness of the Woman of Ukraine”: from saving lives to haute couture, from science to the art of song.','Величию тесно в пределах одного дела. Орден чествует женщин в тех же номинациях, что и Международная премия «Величие Женщины Украины»: от спасения жизней до высокой моды, от науки до вокального искусства.'))}</div>
<div class="tabs" id="tabs" role="tablist"></div><ul class="noms" id="noms"></ul>
<h3 class="sp">{S('Спеціальні міжнародні номінації','Special international nominations','Специальные международные номинации')}</h3><div id="spec"></div></div></section>

<section id="way"><div class="w"><h2>{S('Шлях до зірки','The path to the star','Путь к звезде')}</h2><ol>
<li><h3>{S('Премія','The Award','Премия')}</h3>{T('p','Кандидатка стає лауреаткою Міжнародної премії й отримує почесну грамоту.','The candidate becomes a laureate of the International Award and receives a Certificate of Honour.','Кандидат становится лауреатом Международной премии и получает почётную грамоту.')}</li>
<li><h3>{S('Рішення','The decision','Решение')}</h3>{T('p','За особливо видатні заслуги ухвалюють окреме рішення про вручення Ордена.','For especially outstanding merit a separate decision on the presentation of the Order is adopted.','За особо выдающиеся заслуги принимают отдельное решение о вручении Ордена.')}</li>
<li><h3>{S('Вручення','The presentation','Вручение')}</h3>{T('p','Кавалерка урочисто приймає знак Ордена в оксамитовому футлярі та іменне посвідчення.','The holder solemnly receives the insignia in a velvet case and a personal certificate of the Order.','Кавалер торжественно принимает знак Ордена в бархатном футляре и именное удостоверение.')}</li>
<li><h3>{S('Пам’ять','Remembrance','Память')}</h3>{T('p','Її ім’я та звершення навіки входять до Альманаху кавалерок і на власну сторінку сайту.','Her name and achievements enter the Almanac of the Holders forever, together with a page of her own on the website.','Её имя и свершения навеки входят в Альманах кавалеров и на собственную страницу сайта.')}</li></ol></div></section>

<section id="holders"><div class="w"><h2>{S('Кавалерки Ордена','Holders of the Order','Кавалеры Ордена')}</h2>{T('p','Кожне ім’я сяє власним світлом. Торкніться його, і відкриється сторінка звершень.','Every name shines with a light of its own. Touch it, and a page of achievements will open.','Каждое имя сияет собственным светом. Коснитесь его, и откроется страница свершений.',' class="lead"')}
<ul class="names">{holders}</ul><h3 class="sp">{S('Урочисті миті','Solemn moments','Торжественные мгновения')}</h3><div class="shots">{shots}</div>
<div class="film"><video data-auto data-snd data-full muted loop playsinline preload="none" poster="../laureates/iryna-balan/video-poster.jpg" width="540" height="960"><source src="../laureates/iryna-balan/ceremony.mp4" type="video/mp4"></video><p>{S('Урочисте нагородження Ірини Балан','The solemn award ceremony of Iryna Balan','Торжественное награждение Ирины Балан')}</p></div>
<div class="film wide"><video data-auto data-snd data-full muted loop playsinline preload="none" poster="../media/radio-ua-chicago.jpg" width="960" height="540"><source src="../media/radio-ua-chicago.mp4" type="video/mp4"></video><p>{S('Прямий ефір радіо «UA Chicago». Урочисте вручення диплома Міжнародної премії «Культурна дипломатія» Дмитру Галану','Live on Radio UA Chicago. Solemn presentation of the diploma of the International Award “Cultural Diplomacy” to Dmytro Halan','Прямой эфир радио «UA Chicago». Торжественное вручение диплома Международной премии «Культурная дипломатия» Дмитрию Галану')}</p></div></div></section>

<section id="almanac"><div class="w"><div class="bk"><a data-alm href="../velich-zhinky-ukrainy/orden-knyha/" aria-label="Альманах кавалерок"><i></i><img src="../embassy/biblioteka/covers/velich-order-uk.webp?v=7" data-cv width="460" height="767" alt="" loading="lazy"></a></div>
<div><h2>{S('Альманах кавалерок','Almanac of the Holders','Альманах кавалеров')}</h2>{T('p','Золота скрижаль честі, що оживає під пальцями. Сторінки гортаються з шелестом, і на кожному розвороті постає доля, гідна захоплення.','A golden tablet of honour that comes alive beneath the fingers. Its pages turn with a rustle, and every spread reveals a destiny worthy of admiration.','Золотая скрижаль чести, оживающая под пальцами. Страницы листаются с шелестом, и на каждом развороте предстаёт судьба, достойная восхищения.')}
<a class="btn g" data-alm href="../velich-zhinky-ukrainy/orden-knyha/">{S('Гортати альманах','Turn the pages','Листать альманах')}</a></div></div><div data-snv-lib></div></section>

<section id="rytm"><div class="w"><h2>{S('Журнал «РИТМ»','“RYTM” magazine','Журнал «РИТМ»')}</h2>{T('p','Розкішний глянець, у якому велич жінки звучить мовою моди, моделінгу, стилю, психології, медицини й дизайну. Торкніться сторінки, і вона перегорнеться з живим шелестом.','A sumptuous glossy in which the greatness of woman speaks the language of fashion, modelling, style, psychology, medicine and design. Touch a page, and it will turn with a living rustle.','Роскошный глянец, в котором величие женщины звучит языком моды, моделинга, стиля, психологии, медицины и дизайна. Коснитесь страницы, и она перевернётся с живым шелестом.')}</div>
<div class="mag"><iframe id="mag" title="РИТМ" allow="autoplay"></iframe></div>
<div class="w mgo"><a class="btn g" data-mag href="../rytm/">{S('Відкрити на весь екран','Open full screen','Открыть на весь экран')}</a></div></section>

<section id="ode"><div class="w"><h2>{ode_h}</h2>{ode_p}<div class="poem">{ode}</div></div></section>

<section id="apply"><div class="w two"><div><h2>{S('Назвіть ту, що гідна зірки','Name the one worthy of the star','Назовите ту, что достойна звезды')}</h2>{T('p','Розкажіть нам про жінку, перед величчю якої Ви схиляєте голову. Можна подати й власну кандидатуру.','Tell us of a woman before whose greatness you bow your head. You may also put forward your own candidacy.','Расскажите нам о женщине, перед величием которой Вы склоняете голову. Можно предложить и собственную кандидатуру.')}
<a class="mail" href="mailto:grin_baron@ukr.net">grin_baron@ukr.net</a></div>
<form id="form" novalidate>
<label>{S('Ім’я та прізвище кандидатки','Candidate’s first name and surname','Имя и фамилия кандидата')}<input id="f-name" autocomplete="off"></label>
<label>{S('Місто, країна','City, country','Город, страна')}<input id="f-city"></label>
<label>{S('Номінація','Nomination','Номинация')}<select id="f-nom"></select></label>
<label>{S('Головні досягнення','Main achievements','Главные достижения')}<textarea id="f-about" rows="4"></textarea></label>
<label>{S('Телефон або email для зв’язку','Phone or email for contact','Телефон или email для связи')}<input id="f-contact" autocomplete="email"></label>
<label class="ck"><input type="checkbox" id="f-ok">{S('Я даю згоду ГО «Посольство культурної дипломатії» на обробку та публікацію персональних даних, фотографій і відомостей про досягнення на сайті Ордена, у соціальних мережах організації та в Альманасі. Згоду можна відкликати, письмово повідомивши організаторів.','I give my consent to the NGO “Embassy of Cultural Diplomacy” to process and publish personal data, photographs and information about achievements on the website of the Order, on the organization’s social networks and in the Almanac. Consent may be withdrawn by notifying the organizers in writing.','Я даю согласие ОО «Посольство культурной дипломатии» на обработку и публикацию персональных данных, фотографий и сведений о достижениях на сайте Ордена, в социальных сетях организации и в Альманахе. Согласие можно отозвать, письменно уведомив организаторов.')}</label>
<p class="msg" id="msg" role="status"></p><button class="btn g" id="send" type="submit">{S('Надіслати кандидатуру','Send the nomination','Отправить кандидатуру')}</button><pre id="out" hidden></pre></form></div></section>

<footer><p class="f">{S('Всесвітній Орден Зірки «Велич Жінки України»','World Order of the Star “Greatness of the Woman of Ukraine”','Всемирный Орден Звезды «Величие Женщины Украины»')}</p><p><a data-prize href="../velich-zhinky-ukrainy/">{S('Сайт Міжнародної премії','Website of the International Award','Сайт Международной премии')}</a></p><p><a data-emb href="../embassy/">{S('ГО «Посольство культурної дипломатії»','NGO “Embassy of Cultural Diplomacy”','ОО «Посольство культурной дипломатии»')}</a></p></footer>

<script src="nominations.js"></script>
<script src="../assets/star-tap.js?v=202612290858"></script>
<script>
{js}
</script>
<script src="../assets/stone-sparkle.js?v=202612280205"></script>
<script src="../assets/jewel3d.js?v=202612280235"></script>
<script src="../assets/sites-nav.js?v=202612290858"></script>
<script src="../assets/autovideo.js?v=202612212350"></script>
<script src="../assets/lyti/karta.js?v=202612290858"></script><script src="../assets/lyti/lyti.js?v=202612290858"></script>
</body></html>
'''
order=[int(n) for n in re.findall(r' data-n="(\d+)"',html)]
assert len(order)==len(SKY)
rows=[[i,f'<{SKY[n][0]}{SKY[n][2]} lang="sky">{SKY[n][1]}</{SKY[n][0]}>'] for i,n in enumerate(order)]
html=re.sub(r' data-n="\d+"','',html)
nom=json.load(open('/tmp/nom-sky.json',encoding='utf8')) if Path('/tmp/nom-sky.json').exists() else exit('спершу: node tools/velich_nominations.js')
Path('order-velich/index.html').write_text(html,encoding='utf8')
Path('order-velich/ad-astra.js').write_text('''/* Доповнення до сторінки Ордена. Створює tools/order_velich_site.py, вручну не правити. */
window.AD_ASTRA=()=>{const uk=[...document.body.querySelectorAll('[lang="uk"]:not(.snv-lib):not([class*=snv])')];
const S='''+json.dumps(rows,ensure_ascii=False)+''';
S.forEach(([i,h])=>{const t=document.createElement("template");t.innerHTML=h;uk[i].after(t.content.firstElementChild)});
OV_NOM.sky='''+json.dumps(nom,ensure_ascii=False)+''';
OV_T.sky={title:"Всемирный Орден Звезды «Величие Женщины Украины»",name:"Укажите имя и фамилию кандидата.",contact:"Укажите телефон или email для связи.",ok:"Подтвердите согласие на публикацию данных и фото.",wait:"Отправляем…",done:"Благодарим! Кандидатура отправлена организаторам.",fail:"Не удалось отправить автоматически. Скопируйте текст ниже и отправьте на grin_baron@ukr.net."};
const st=document.createElement("style");st.textContent=':root[data-lang=sky] body [lang]:not([lang=sky]):not(.snv-lib){display:none!important}:root:not([data-lang=sky]) body [lang=sky]{display:none!important}';document.head.append(st)};
''',encoding='utf8')
bad=[w for w in ('Слава','слава','розвит','просто ','—') if w in re.sub(r'<style.*?</style>|<script.*?</script>','',html,flags=re.S)]
print('ok',len(rows),len(L),'заборонене:',bad)
