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
STEPS=[
('214,228,250',('Срібне сяйво','The silver radiance','Серебряное сияние'),[
 ('Першим очі засліплює срібло. Десятки карбованих променів, гострих і тонких, мов листя, вкрите інеєм, розходяться навсібіч і творять велике сяйво. Кожен має власну жилку, власний блиск, власну тінь.',
  'Silver is the first to dazzle the eye. Dozens of chased rays, sharp and slender like leaves touched with hoarfrost, spread in every direction and form one great radiance. Each has a vein, a gleam and a shadow of its own.',
  'Первым взор ослепляет серебро. Десятки чеканных лучей, острых и тонких, словно листья в инее, расходятся во все стороны и рождают великое сияние. У каждого своя прожилка, свой блеск, своя тень.'),
 ('Срібло здавна вважають кольором чистоти й шляхетності. Тут воно оспівує світло, яке жінка випромінює довкола себе: у родині, у праці, у долі свого народу.',
  'Silver has long been held the colour of purity and nobility. Here it sings of the light that a woman sheds around her: in her family, in her labour, in the destiny of her people.',
  'Серебро издавна считают цветом чистоты и благородства. Здесь оно воспевает свет, который женщина излучает вокруг себя: в семье, в труде, в судьбе своего народа.')]),
('255,205,110',('Золота восьмипроменева зірка','The golden eight-rayed star','Золотая восьмилучевая звезда'),[
 ('На сріблі лежить золота зірка з вісьмома променями. Її вигнуті грані сходяться в гострий гребінь, і світло ковзає ними, мов сонце по банях собору.',
  'Upon the silver rests a golden star of eight rays. Its curving facets meet in a sharp crest, and light glides along them like sunshine over cathedral domes.',
  'На серебре покоится золотая звезда о восьми лучах. Её изогнутые грани сходятся в острый гребень, и свет скользит по ним, словно солнце по куполам собора.'),
 ('Восьмипроменева зоря сяє в українській вишивці, на писанках і на покрові Богородиці в давніх іконах. Це знак оберегу, материнства і провідного світла. Саме тому Орден носить ім’я Зірки.',
  'The eight-rayed star shines in Ukrainian embroidery, on painted Easter eggs and on the veil of the Mother of God in ancient icons. It is a sign of protection, of motherhood and of guiding light. That is why the Order bears the name of the Star.',
  'Восьмилучевая звезда сияет в украинской вышивке, на писанках и на покрове Богородицы в древних иконах. Это знак оберега, материнства и путеводного света. Именно поэтому Орден носит имя Звезды.')]),
('255,226,160',('Золоте коло з іменем Ордена','The golden circle with the Order’s name','Золотой круг с именем Ордена'),[
 ('Медальйон оперезано золотим кільцем, а край його обвиває кручений джгут, подібний до вінка чи дівочої коси. Коло не має ні початку, ні кінця: так триває жіноча вірність і так тримається рід.',
  'The medallion is girded with a golden ring, and a twisted cord winds along its edge like a wreath or a maiden’s braid. The circle has neither beginning nor end: such is a woman’s fidelity, and so a family line endures.',
  'Медальон опоясан золотым кольцом, а край его обвивает кручёный жгут, подобный венку или девичьей косе. У круга нет ни начала, ни конца: так длится женская верность и так держится род.'),
 ('По колу викарбувано слова, що звучать як присяга: <span class="nb">«Всесвітній Орден</span> <span class="nb">Велич Жінки України»</span>.',
  'Around it are engraved words that sound like an oath: the World Order “Greatness of the Woman of Ukraine”.',
  'По кругу вычеканены слова, звучащие как присяга: «Всемирный Орден Величие Женщины Украины».')]),
('190,214,255',('Зоря над чолом','The star above her brow','Звезда над челом'),[
 ('Угорі медальйона спалахує сліпучо-білий камінь. Від нього віялом розходяться золоті промені, немов сонце сходить над самим чолом жінки.',
  'At the crest of the medallion flashes a dazzling white stone. Golden rays fan out from it, as though the sun were rising above the very brow of the woman.',
  'В вершине медальона вспыхивает ослепительно-белый камень. От него веером расходятся золотые лучи, словно солнце восходит над самым челом женщины.'),
 ('Це вища іскра: талант, покликання, натхнення. Вона горить на тлі глибокої синьої емалі, що нагадує небо над Україною тієї миті, коли ніч уже відступає перед світанком.',
  'It is the highest spark: talent, vocation, inspiration. It burns against deep blue enamel that recalls the sky over Ukraine at the moment when night is already yielding to dawn.',
  'Это высшая искра: талант, призвание, вдохновение. Она горит на фоне глубокой синей эмали, напоминающей небо над Украиной в тот миг, когда ночь уже отступает перед рассветом.')]),
('255,190,205',('Жінка, що стала Тризубом','The woman who became the Trident','Женщина, ставшая Трезубцем'),[
 ('Серце Ордена промовляє без слів. Постать жінки зі здійнятими руками зливається з Тризубом, і державний знак постає живим. Її стан стає його осердям, її руки підносять його крила.',
  'The heart of the Order speaks without words. The figure of a woman with uplifted arms merges with the Trident, and the emblem of the state comes alive. Her form becomes its core, her arms raise its wings.',
  'Сердце Ордена говорит без слов. Фигура женщины с воздетыми руками сливается с Трезубцем, и державный знак оживает. Её стан становится его сердцевиной, её руки возносят его крылья.'),
 ('У цьому жесті впізнається Оранта, Заступниця з мозаїк Софії Київської, що віками молиться за свій народ. Думка майстра величава: Україна стоїть, бо стоїть її Жінка.',
  'In this gesture one recognises the Orans, the Protectress of the Saint Sophia mosaics in Kyiv, who has prayed for her people through the ages. The master’s thought is majestic: Ukraine stands because her Woman stands.',
  'В этом жесте узнаётся Оранта, Заступница с мозаик Софии Киевской, веками молящаяся за свой народ. Мысль мастера величественна: Украина стоит, потому что стоит её Женщина.')]),
('255,214,120',('Вінець із колосся','The wreath of wheat','Венец из колосьев'),[
 ('Обабіч постаті здіймається золоте колосся. Унизу стебла перевито стрічкою, і два снопи складаються у вінець, гідний переможниці.',
  'On either side of the figure rise golden ears of wheat. Below, the stems are bound with a ribbon, and the two sheaves form a wreath worthy of a victor.',
  'По обе стороны фигуры поднимаются золотые колосья. Внизу стебли перевиты лентой, и два снопа складываются в венец, достойный победительницы.'),
 ('Колос говорить про хліб, щедрість і продовження життя. Він дякує кожній, хто сіє добро, ростить дітей, плекає науку, мистецтво й красу рідної землі.',
  'The ear of wheat speaks of bread, of generosity and of life going on. It gives thanks to every woman who sows goodness, raises children and nurtures the learning, the art and the beauty of her native land.',
  'Колос говорит о хлебе, щедрости и продолжении жизни. Он благодарит каждую, кто сеет добро, растит детей, взращивает науку, искусство и красоту родной земли.')]),
('255,240,205',('Орден промовляє цілком','The Order speaks as one','Орден говорит как единое целое'),[
 ('Срібло, золото, синь емалі й білий вогонь каменя зливаються в один величний акорд. Небо, земля, рід і держава зійшлися навколо Жінки, бо саме вона їх єднає.',
  'Silver, gold, the blue of enamel and the white fire of the stone merge into one majestic chord. Sky, earth, kin and country have gathered around the Woman, for it is she who unites them.',
  'Серебро, золото, синева эмали и белый огонь камня сливаются в один величественный аккорд. Небо, земля, род и держава сошлись вокруг Женщины, ибо именно она их соединяет.'),
 ('Та, хто носить цю зірку на грудях, носить на собі шану цілого народу.',
  'She who wears this star upon her breast wears the honour of an entire people.',
  'Та, кто носит эту звезду на груди, носит на себе почёт целого народа.')]),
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
'stefaniia-didenko':('Громадська діячка, волонтерка','Public figure, volunteer','Общественный деятель, волонтёр','Стефания Сергеевна Диденко')}
RC={'Україна':'Украина','Україна – Канада':'Украина – Канада','Україна – США':'Украина – США'}
nb=lambda s:re.sub(r'\S+-\S+',lambda m:f'<span class="nb">{m[0]}</span>',s)
def holder(l):
    r=ROLE.get(l['slug']) or (l['roles'][0],l['en']['roles'][0],l['roles'][0],l['given']+' '+l['surname'])
    return (f'<li><a data-q href="../laureates/{l["slug"]}/"><b>{S(nb(l["given"]+" "+l["surname"]),nb(l["en"]["given"]+" "+l["en"]["surname"]),nb(r[3]))}</b>'
      f'<em>{S(r[0],r[1],r[2])}</em><i>{S(l["country"],l["en"]["country"],RC.get(l["country"],l["country"]))}</i></a></li>')
holders=''.join(map(holder,L))
I='../velich-zhinky-ukrainy/orden-knyha/img/'
SHOTS=[('yevheniia-kharsiuk','yevheniia-kharsiuk-photo.jpg',1024,1536,'50% 20%',('Євгенія Харсюк','Yevheniia Kharsiuk','Евгения Харсюк')),
('iryna-holovatiuk-yuzefpolska','iryna-holovatiuk-yuzefpolska-photo.jpg',613,1024,'50% 62%',('Ірина Головатюк-Юзефпольська','Iryna Holovatiuk-Yuzefpolska','Ирина Головатюк-Юзефпольская')),
('vladyslava-melnykova','vladyslava-melnykova-photo2.jpg',1400,933,'50% 40%',('Владислава Мельникова','Vladyslava Melnykova','Владислава Мельникова')),
('iryna-balan','iryna-balan-photo.jpg',788,1400,'50% 45%',('Ірина Балан','Iryna Balan','Ирина Балан'))]
shots=''.join(f'<a data-q class="shot" href="../laureates/{s}/"><img src="{I}{f}" width="{w}" height="{h}" loading="lazy" alt="{n[0]}" style="object-position:{p}"><b>{S(*n)}</b></a>' for s,f,w,h,p,n in SHOTS)

ODE=[("Над Україною зоря сіяє,|То велич жінки в золотім вінці;|Вона і рід, і правду зберігає,|І віри світоч у своїй руці.",
"Above Ukraine a radiant star is burning,|A woman’s greatness crowned in shining gold;|She guards her kin and truth with steadfast yearning|And bears the lamp of faith, serene and bold.",
"Над Украиной звёздный свет сияет,|То женщины величие в венце;|Она и род, и правду сохраняет|С огнём высокой веры на лице."),
("У слові, пісні, праці і науці|Її талант, як колос, золотий;|Вона гойдає вічність на долоні|І дарить світу подих свій святий.",
"In word and song, in toil and every learning|Her talent ripens like the golden grain;|Eternity she cradles, pages turning,|And breathes her holy breath on hill and plain.",
"И в слове, и в труде, и в песне звонкой|Её талант, как колос, золотой;|Качает вечность, как в руках ребёнка,|И дарит миру вздох она святой."),
("Через моря, кордони і століття|Несе вона Вкраїни честь і стяг,|І пломеніє, мов зоря орденська,|Її служіння на усіх шляхах.",
"Across the seas, through borders and through ages|She bears the honour and the flag of home;|And like the Order’s star, through all life’s stages,|Her service shines wherever she may roam.",
"Через моря, границы и столетья|Несёт она отчизны честь и стяг,|И пламенеет орденской звездою|Её служенье на любых путях."),
("Тож лийся, гімне, понад небесами,|Хай кожне серце вторить, мов струна:|Шана Тобі, Українська Жінко,|Велична, вірна, вільна і ясна!",
"So flow, o hymn, above the heavens sounding,|Let every heart reply like strings that ring:|Honour to You, O Woman of Ukraine,|Majestic, faithful, free, of You we sing!",
"Так лейся, гимн, над всеми небесами,|Пусть сердце каждое звучит струной:|Почёт Тебе, о Женщина Украйны,|Великой, верной, вольной, неземной!")]
br=lambda s:s.replace('|','<br>')
ode=''.join(T('p',br(a),br(b),br(c)) for a,b,c in ODE)

NAV=[('symbol','Символіка','Symbolism','Символика'),('nominations','Номінації','Nominations','Номинации'),('holders','Кавалерки','Holders','Кавалеры'),('almanac','Альманах','Almanac','Альманах'),('apply','Подати кандидатуру','Nominate','Предложить кандидатуру')]
nav=''.join(f'<a href="#{i}">{S(a,b,c)}</a>' for i,a,b,c in NAV)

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
</style></head><body>
<section id="top"><canvas id="silk" aria-hidden="true"></canvas><i class="gloss" aria-hidden="true"></i><i class="rim" aria-hidden="true"></i>
<header><a class="brand" data-emb href="../embassy/">{S('ГО «Посольство культурної дипломатії»','NGO “Embassy of Cultural Diplomacy”','ОО «Посольство культурной дипломатии»')}</a>
<div class="lang" role="group" aria-label="Мова / Language"><button data-set="uk" aria-pressed="true">УКР</button><button data-set="en" aria-pressed="false">ENG</button></div></header>
<div class="cover"><div class="jewel"><i class="halo" aria-hidden="true"></i><div class="order" data-jewel3d="{D3}" data-jewel3d-fit="1.02"><img src="{STAR}" width="851" height="772" alt="Орден Зірки «Велич Жінки України»: срібне сяйво, золота восьмипроменева зірка, синя емаль і постать жінки, злита з Тризубом"></div></div>
<div class="ttl"><h1>{T('span','<small>Всесвітній Орден Зірки</small><span class="foil">Велич <span class="l2">Жінки</span> <span class="l2">України</span></span>','<small>World Order of the Star</small><span class="foil en">Greatness of the <span class="l2">Woman</span> <span class="l2">of Ukraine</span></span>','<small>Всемирный Орден Звезды</small><span class="foil en">Величие <span class="l2">Женщины</span> <span class="l2">Украины</span></span>')}</h1>
{T('p','Коштовна зірка для тієї, чиє життя саме стало світлом. Найвища шана красі, мудрості й незламній силі української жінки.','A jewelled star for the woman whose own life has become light. The highest tribute to the beauty, wisdom and unbreakable strength of the Ukrainian woman.','Драгоценная звезда для той, чья жизнь сама стала светом. Высшая почесть красоте, мудрости и несокрушимой силе украинской женщины.')}
<div class="go"><a class="btn g" href="#symbol">{S('Роздивитися Орден','Explore the Order','Рассмотреть Орден')}</a><a class="btn" href="#apply">{S('Подати кандидатуру','Nominate a candidate','Предложить кандидатуру')}</a></div></div></div>
<nav aria-label="Розділи">{nav}</nav>
</section>

<section id="about"><div class="w two"><h2>{S('Зірка, що обирає найвеличніших','The star that chooses the greatest','Звезда, избирающая величайших')}</h2>
{P(('Є жінки, після яких світ стає яснішим. Вони рятують життя, відкривають істини, співають так, що завмирає серце, будують справу, виховують покоління й несуть ім’я України на найвищі сцени планети. Для них створено Всесвітній Орден Зірки <span class="nb">«Велич Жінки України»</span>.',
 'There are women after whom the world grows brighter. They save lives, discover truths, sing until the heart stands still, build enterprises, raise generations and carry the name of Ukraine to the highest stages of the planet. For them the World Order of the Star “Greatness of the Woman of Ukraine” was created.',
 'Есть женщины, после которых мир становится светлее. Они спасают жизни, открывают истины, поют так, что замирает сердце, создают дело, воспитывают поколения и несут имя Украины на высочайшие сцены планеты. Для них создан Всемирный Орден Звезды «Величие Женщины Украины».'),
('Це вершина шляху, який починається з <a class="u" data-prize href="../velich-zhinky-ukrainy/">Міжнародної премії «Велич Жінки України»</a>. Лауреатка премії отримує почесну грамоту, а найвидатніших громадська організація «Посольство культурної дипломатії» увінчує Орденом.',
 'It is the summit of a path that begins with the <a class="u" data-prize href="../velich-zhinky-ukrainy/">International Award “Greatness of the Woman of Ukraine”</a>. A laureate of the Award receives a Certificate of Honour, and the most outstanding are crowned with the Order by the public organization “Embassy of Cultural Diplomacy”.',
 'Это вершина пути, который начинается с <a class="u" data-prize href="../velich-zhinky-ukrainy/">Международной премии «Величие Женщины Украины»</a>. Лауреат премии получает почётную грамоту, а самых выдающихся общественная организация «Посольство культурной дипломатии» венчает Орденом.'))}</div></section>

<section id="symbol"><div class="w"><div class="two"><h2>{S('Опис Ордена і таємниця його символів','The Order described and its symbols revealed','Описание Ордена и тайна его символов')}</h2>
{P(('Знак Ордена має вигляд золотої восьмипроменевої зірки, покладеної на срібне багатопроменеве сяйво. У центрі круглий медальйон із синьою емаллю: постать жінки, злита з Тризубом, між двома золотими колосками, а над нею променистий білий камінь. Довкола медальйона золоте кільце з іменем Ордена.',
 'The insignia of the Order is a golden eight-rayed star laid upon a silver radiance of many rays. At its centre is a round medallion of blue enamel: the figure of a woman merged with the Trident between golden ears of wheat, with a radiant white stone above her. The medallion is encircled by a golden ring bearing the name of the Order.',
 'Знак Ордена представляет собой золотую восьмилучевую звезду, возложенную на серебряное многолучевое сияние. В центре круглый медальон с синей эмалью: фигура женщины, слитая с Трезубцем, между золотыми колосьями, а над ней лучистый белый камень. Вокруг медальона золотое кольцо с именем Ордена.'),
('Гортайте далі, і Орден оживе у сяйві променів, відкриваючи свої таємниці одну за одною.','Scroll on, and the Order will come alive in a blaze of rays, revealing its secrets one by one.','Листайте дальше, и Орден оживёт в сиянии лучей, открывая свои тайны одну за другой.'))}</div>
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
<div class="film"><video data-auto data-snd data-full muted loop playsinline preload="none" poster="../laureates/iryna-balan/video-poster.jpg" width="540" height="960"><source src="../laureates/iryna-balan/ceremony.mp4" type="video/mp4"></video><p>{S('Урочисте нагородження Ірини Балан','The solemn award ceremony of Iryna Balan','Торжественное награждение Ирины Балан')}</p></div></div></section>

<section id="almanac"><div class="w"><div class="bk"><a data-alm href="../velich-zhinky-ukrainy/orden-knyha/" aria-label="Альманах кавалерок"><i></i><img src="../embassy/biblioteka/covers/velich-order-uk.webp" data-cv width="460" height="651" alt="" loading="lazy"></a></div>
<div><h2>{S('Альманах кавалерок','Almanac of the Holders','Альманах кавалеров')}</h2>{T('p','Золота скрижаль честі, що оживає під пальцями. Сторінки гортаються з шелестом, і на кожному розвороті постає доля, гідна захоплення.','A golden tablet of honour that comes alive beneath the fingers. Its pages turn with a rustle, and every spread reveals a destiny worthy of admiration.','Золотая скрижаль чести, оживающая под пальцами. Страницы листаются с шелестом, и на каждом развороте предстаёт судьба, достойная восхищения.')}
<a class="btn g" data-alm href="../velich-zhinky-ukrainy/orden-knyha/">{S('Гортати альманах','Turn the pages','Листать альманах')}</a></div></div><div data-snv-lib></div></section>

<section id="ode"><div class="w"><h2>{S('Ода Українській Жінці','Ode to the Woman of Ukraine','Ода Украинской Женщине')}</h2><div class="poem">{ode}</div></div></section>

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
<script src="../assets/star-tap.js?v=202612260800"></script>
<script>
{js}
</script>
<script src="../assets/stone-sparkle.js?v=202612151900"></script>
<script src="../assets/jewel3d.js?v=202612212230"></script>
<script src="../assets/sites-nav.js?v=202612260800"></script>
<script src="../assets/autovideo.js?v=202612212350"></script>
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
