const AWL=k=>B.aw[k][EN?1:0];
const TX={
uk:{
 AWARD:`<span class="ln">Академія Аркадія</span>`, ORDER:`<span class="ln">Храм мудрості</span><span class="ln">Академія Аркадія</span>`,
 ALT:{cert:"Диплом", photo:"Вручення нагороди", star:"Нагорода", set:"Нагорода"}, EB:{cert:"Диплом", photo:"Мить урочистого вшанування", star:"Нагорода", set:"Нагорода"},
 zoom:"Збільшити зображення", reasonsH:"За що вшановано", ogm:n=>`Альманах Академії Аркадія · сторінка ${n}`, more:l=>`Сторінка ${({m:"лауреата",f:"лауреатки",p:"лауреатів"})[l.g]} →`,
 meta:a=>`Рішення <span class="nw"><b>№ ${esc(a.no)}</b></span>${a.date?` · <span class="nw">${esc(a.date)}</span>`:""}`,
 cover:`<div class="org"><span class="ln">Громадська організація</span></div>`, big:"АЛЬМАНАХ", sub:"сузір’я лауреатів", tom:"Том I · 2026",
 exl:`<span class="ln">Академія Аркадія</span>`,
 title:`<div class="org"><span class="ln">Громадська організація</span><span class="ln">«Академія Аркадія»</span></div>
 <h2 class="serif"><span class="ln">Альманах</span><span class="ln">лауреатів</span></h2>`, tm:`<span class="ln">Том перший</span><span class="ln">Київ · 2026</span>`,
 civic:"Премії, Ордени й відзнаки присуджує ГО «Посольство культурної дипломатії».",
 plA:"Платон на сходах храму Академії",
 prose:`<h3>Слово до альманаху</h3><i class="orn"></i>
 <p class="first">Є імена, які світять довше за зорі. Ця книга збирає їх під одним склепінням, у храмі Академії Аркадія, де Платон і нині підносить перст до неба, закликаючи нас до Істини, Добра і Краси!</p>
 <p>Тут поруч стоять співаки й художники, вчені й лікарі, меценати, режисери, педагоги та величні жінки України. Різні шляхи, різні країни, єдиний вогонь: дар, відданий людям до останньої іскри.</p>
 <p>Їх увінчали премії, Ордени й відзнаки Посольства культурної дипломатії. Кожна нагорода є золотою печаткою вдячності, а кожна сторінка стає колоною в храмі пам’яті, непідвладному часові.</p>
 <p>Гортайте з любов’ю. Нехай сяйво цих імен запалить світильник і у Вашому серці!</p>
 <div class="sign"><small class="gr">Головний редактор</small>Роман Володимирович Каширін<small>Засновник</small></div>`,
 toc:"Зміст", tocN:"Лауреати", secs:[["Дев’ять напрямів Академії",9],["Сузір’я Орденів",10]], odeT:"Гімн лауреатам",
 dirH:"Дев’ять напрямів Академії", dirs:[["Філософія","Любов до мудрості, що веде від тіней до сонця."],["Виховання","Вогонь, запалений у юних серцях."],["Держава і право","Справедливість, гідність, служіння громаді."],["Культура і дипломатія","Мости там, де безсилі мечі й мури."],["Мистецтва","Краса, що дарує безсмертя."],["Астрономія","Музика небесних сфер."],["Медицина","Мистецтво берегти життя."],["Природа","Мудрість усього живого."],["Математика і гармонія","Число, що сяє, мов поезія."]],
 ordH:"Сузір’я Орденів",
 odeH:`<span class="ln">Гімн</span><span class="ln">лауреатам</span>`,
 ode:[["Де білі колони стрічають світанок,","Де мудрість запалює вічну зорю,","Імення ясніють величні, мов ранок,","І книга шепоче їм шану свою."],["Ви піснею, словом серця зігрівали,","Світили крізь бурі, крізь темінь і час;","І музи вінки золоті вам сплітали,","І небо зорею увінчує вас."],["Платон на порозі підносить правицю,","І музи виходять під спів древніх лір;","Нехай же ваш пломінь довіку іскриться","Над краєм коханим, до сяйва всіх зір!"],["Ступайте, величні, у храм, що сіяє,","Де кожне ім’я, мов колона із мрій,","Де подвиг ваш людям дорогу являє","І небо тримає Аркадії всій!"]],
 endb:`<span class="ln">Світло вічне</span>`, ends:`<span class="ln">Академія Аркадія</span>`,
 backorg:`<span class="ln">Істина · Добро · Краса</span>`,
 docT:l=>(l?l.name+" — ":"")+"Альманах Академії Аркадія",
 pos:{cover:"Обкладинка",backc:"Задня обкладинка",title:"Титул",s2:"Платон · Слово",s3:"Зміст",s4:"Зміст",s5:"Напрями · Ордени",ode:"Гімн лауреатам",page:(a,b)=>`Сторінка ${a} з ${b}`,spread:(a,b)=>`Розворот ${a} з ${b}`},
 sndOn:"Вимкнути звук", sndOff:"Увімкнути звук",
 shareT:l=>l?`${l.name} — альманах Академії Аркадія`:"Альманах Академії Аркадія",
 copied:"Посилання на цей розворот скопійовано", linkP:"Посилання:", award:l=>`Нагорода: ${l.name}`
},
en:{
 AWARD:`<span class="ln">Academy Arcadia</span>`, ORDER:`<span class="ln">Temple of wisdom</span><span class="ln">Academy Arcadia</span>`,
 ALT:{cert:"Diploma", photo:"Presentation of the award", star:"The award", set:"The award"}, EB:{cert:"Diploma", photo:"The moment of honour", star:"The award", set:"The award"},
 zoom:"Enlarge image", reasonsH:"Honoured for", ogm:n=>`Almanac of Academy Arcadia · page ${n}`, more:l=>l.g==="p"?"Laureates’ page →":"Laureate’s page →",
 meta:a=>`Decision <span class="nw"><b>No. ${esc(a.no)}</b></span>${a.date_en?` · <span class="nw">${esc(a.date_en)}</span>`:""}`,
 cover:`<div class="org"><span class="ln">Public organization</span></div>`, big:"ALMANAC", sub:"a constellation of laureates", tom:"Volume I · 2026",
 exl:`<span class="ln">Academy Arcadia</span>`,
 title:`<div class="org"><span class="ln">Public organization</span><span class="ln">“Academy Arcadia”</span></div>
 <h2 class="serif"><span class="ln">Almanac</span><span class="ln">of the Laureates</span></h2>`, tm:`<span class="ln">Volume One</span><span class="ln">Kyiv · 2026</span>`,
 civic:"The awards, Orders and distinctions are conferred by the NGO “Embassy of Cultural Diplomacy”.",
 plA:"Plato on the steps of the temple of the Academy",
 prose:`<h3>Foreword</h3><i class="orn"></i>
 <p class="first">There are names that shine longer than stars. This book gathers them beneath one vault, in the temple of Academy Arcadia, where Plato still lifts his hand to heaven and calls us to Truth, Goodness and Beauty!</p>
 <p>Here singers and painters, scholars and physicians, patrons, directors, teachers and the great women of Ukraine stand side by side. Different paths, different countries, one fire: a gift devoted to people to its very last spark.</p>
 <p>They have been crowned with the awards, Orders and distinctions of the Embassy of Cultural Diplomacy. Every award is a golden seal of gratitude, and every page becomes a column in the temple of memory over which time has no power.</p>
 <p>Turn these pages with love. May the radiance of these names kindle a lamp in your heart as well!</p>
 <div class="sign"><small class="gr">Editor-in-Chief</small>Roman Volodymyrovych Kashyrin<small>Founder</small></div>`,
 toc:"Contents", tocN:"Laureates", secs:[["The nine disciplines of the Academy",9],["The constellation of Orders",10]], odeT:"Hymn to the Laureates",
 dirH:"The nine disciplines", dirs:[["Philosophy","The love of wisdom that leads from shadows to the sun."],["Education","A fire kindled in young hearts."],["State and law","Justice, dignity, service to the community."],["Culture and diplomacy","Bridges where swords and walls are powerless."],["The arts","Beauty that grants immortality."],["Astronomy","The music of the heavenly spheres."],["Medicine","The art of guarding life."],["Nature","The wisdom of all living things."],["Mathematics and harmony","Number that shines like poetry."]],
 ordH:"The constellation of Orders",
 odeH:`<span class="ln">Hymn</span><span class="ln">to the Laureates</span>`,
 ode:[["Where marble columns greet the rising day","And wisdom lights a star that cannot die,","Your names, in gold that time shall not decay,","Are written on the pages of the sky."],["With song and word, with colour and with love,","You shone through storm, through darkness and through years;","And heaven, bending gently from above,","Now crowns you with the music of the spheres."],["Upon the threshold Plato lifts his hand,","The Muses come with lyres to meet your flame;","Long may it burn above your native land,","And distant stars grow bright to hear your name!"],["Come, noble ones, into the shining hall","Where every name becomes a column white,","Where deeds of yours, devoted unto all,","Uphold Arcadia’s vault of endless light!"]],
 endb:`<span class="ln">Light eternal</span>`, ends:`<span class="ln">Academy Arcadia</span>`,
 backorg:`<span class="ln">Truth · Goodness · Beauty</span>`,
 docT:l=>(l?l.name+" — ":"")+"Almanac of Academy Arcadia",
 pos:{cover:"Cover",backc:"Back cover",title:"Title page",s2:"Plato · Foreword",s3:"Contents",s4:"Contents",s5:"Disciplines · Orders",ode:"Hymn to the Laureates",page:(a,b)=>`Page ${a} of ${b}`,spread:(a,b)=>`Spread ${a} of ${b}`},
 sndOn:"Turn sound off", sndOff:"Turn sound on",
 shareT:l=>l?`${l.name} — almanac of Academy Arcadia`:"Almanac of Academy Arcadia",
 copied:"Link to this spread copied", linkP:"Link:", award:l=>`Award: ${l.name}`
}}[LANG];
