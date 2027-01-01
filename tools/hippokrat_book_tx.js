const HU=`<span class="ln">Гіппократа «Гранд Доктор»</span>`, HE=`<span class="ln">of Hippocrates “Grand Doctor”</span>`;
const TX={
uk:{
 AWARD:`<span class="ln">Всесвітнього Ордена Золотої Зірки</span>${HU}`,
 ORDER:`<span class="ln">Всесвітній Орден Золотої Зірки</span>${HU}`,
 eyeb:l=>`${({m:"Кавалер",f:"Кавалерка",p:"Кавалери"})[l.g]} Ордена Гіппократа`, joint:"Спільне нагородження",
 meta:l=>`Рішення <span class="nw"><b>№ ${esc(l.no)}</b></span> · <span class="nw">${esc(l.date)}</span> · <span class="nw">м. ${esc(l.city)}</span>`,
 cap:l=>`${esc(l.date)} · м. ${esc(l.city)}`,
 EB:{cert:l=>`Диплом Ордена · № ${esc(l.no)}`, set:l=>`Орден і диплом · № ${esc(l.no)}`, photo:l=>"Вручення Ордена", star:l=>"Знак Ордена"},
 ALT:{cert:"Диплом кавалера Ордена Гіппократа", set:"Орден Гіппократа «Гранд Доктор», диплом і посвідчення", photo:"Вручення Ордена Гіппократа", star:"Всесвітній Орден Золотої Зірки Гіппократа «Гранд Доктор»"},
 zoom:"Збільшити зображення", reasonsH:"За що вручається Орден", ogm:n=>`Альманах кавалерів · сторінка ${n}`, more:l=>`Сторінка ${({m:"кавалера",f:"кавалерки",p:"кавалерів"})[l.g]} →`, lauUrl:l=>`${SITE}laureates/${l.page}/?lang=uk`,
 cover:`<div class="org"><span class="fit">ГО «Посольство культурної дипломатії»</span></div>`, big:"АЛЬМАНАХ", sub:"кавалерів", tom:"Том I · 2026",
 exl:`<span class="ln">Посольство</span><span class="ln">культурної дипломатії</span>`,
 title:`<div class="org"><span class="ln">Громадська організація</span><span class="ln">«Посольство культурної дипломатії»</span></div>
 <h2 class="serif"><span class="ln">Альманах</span><span class="ln">кавалерів</span></h2>`, tm:`<span class="ln">Том перший</span><span class="ln">Київ · 2026</span>`,
 prose:`<h3>Слово до альманаху</h3><i class="orn"></i>
 <p class="first">Ця книга є золотим літописом шани тим, хто тримає в руках найдорожчий скарб землі: людське життя. На її сторінках сяють імена лікарів, яких громадська організація <span class="nw">«Посольство культурної дипломатії»</span> удостоїла Всесвітнього Ордена Золотої Зірки Гіппократа <span class="nw">«Гранд Доктор»</span>.</p>
 <p>Понад дві тисячі років минуло відтоді, як Гіппократ, батько медицини, заповів лікареві мудрість, совість і милосердя. Його заповідь живе в кожному безсонному чергуванні, у кожній руці, простягнутій до хворого, у кожному подиху, повернутому людині.</p>
 <p>Кавалери Ордена є гордістю лікарської справи. Їхні знання осяяні добротою, їхня майстерність зігріта любов’ю до людини, а їхня праця дарує надію там, де вона щойно згасала.</p>
 <p>Схилімо голову перед величчю їхнього покликання. Нехай Золота Зірка Гіппократа сяє над ними, а кожна нова сторінка цієї книги відкриває світові ще одне славетне ім’я!</p>
 <div class="sign"><small class="gr">Головний редактор</small>Роман Володимирович Каширін<small>Засновник ГО «Посольство культурної дипломатії»</small></div>`,
 toc:"Зміст", secs:[["Символіка Ордена",6],["Місія Ордена",7],["Девіз Ордена",8]], odeT:"Ода кавалерам",
 mh:`<span class="ln">Magnus Doctor</span>`, motto:`<span class="ln">«Великий лікар»</span>`,
 symH:"Символіка Ордена", sym:[
  ["Гіппократ","У серці Ордена сяє образ батька медицини: етичні засади лікарської справи, мудрість і відповідальність."],
  ["Magnus Doctor","«Великий лікар»: визнання найвищого професіоналізму та служіння людям, на якому тримається медицина."],
  ["Primum non nocere","«Передусім не зашкодь»: заповідь, що веде лікаря в кожному рішенні та кожній дії."],
  ["Золота Зірка","Вісім золотих променів із кристалами несуть світло знання до всіх країн. Рубінова емаль славить життя і серце, біла береже чистоту служіння."]],
 goalH:"Місія Ордена", goals:[
  ["Медична етика","Утвердження етичних норм у медичній практиці, навчання принципам гуманності та співчуття."],
  ["Міжнародна співпраця","Мережа фахівців охорони здоров’я для обміну досвідом, знаннями й найкращими практиками."],
  ["Дослідження та інновації","Підтримка наукових досліджень, нових методів лікування та медичних технологій."],
  ["Доступ до допомоги","Рівний доступ до медичної допомоги для всіх, особливо там, де ресурсів бракує."],
  ["Освіта та підготовка","Навчальні програми для медичних працівників, студентів-медиків і волонтерів."]],
 oathT:`<span class="ln">«Передусім не зашкодь»</span>`, oathP:"Принцип, що понад дві тисячі років лежить в основі лікарської справи. Він осяює кожну дію кавалерів і членів Ордена.",
 odeH:`<span class="ln">Ода</span><span class="ln">Кавалерам Гіппократа</span>`,
 ode:[["Сія над світом Зірка золота,","Вогонь рубіну в серці не згасає;","І мудрий Гіппократ крізь всі літа","Своїх синів на подвиг надихає."],["Коли глибока ніч стоїть стіною","І тане подих, мов свічі вогні,","Їх руки сходять ясною зорею","І повертають сонце в наші дні."],["Їх клятва не зашкодити священна,","Любов і мудрість їх веде свята;","Їх праця, мов молитва сокровенна,","Дарує людям весни і літа."],["Тож честь вам, лицарі добра і світла,","Чиї серця для ближнього горять!","Хай Зірка Гіппократа заповітна","Віками буде вам з небес сіять!"]],
 endb:`<span class="ln">Primum non nocere</span>`, ends:`<span class="ln">Орден Золотої Зірки</span><span class="ln">Гіппократа</span>`,
 backorg:`<span class="ln">Громадська організація</span><span class="ln">«Посольство культурної дипломатії»</span>`,
 docT:l=>(l?l.name+" — ":"")+"Альманах кавалерів Ордена Гіппократа «Гранд Доктор»",
 pos:{cover:"Обкладинка",backc:"Задня обкладинка",title:"Титул",s2:"Слово · Зміст",s3:"Символіка Ордена",s4:"Місія · Девіз",ode:"Ода кавалерам",page:(a,b)=>`Сторінка ${a} з ${b}`,spread:(a,b)=>`Розворот ${a} з ${b}`},
 sndOn:"Вимкнути звук", sndOff:"Увімкнути звук",
 shareT:l=>l?`${l.name} — ${({m:"кавалер",f:"кавалерка",p:"кавалери"})[l.g]} Всесвітнього Ордена Золотої Зірки Гіппократа «Гранд Доктор»`:"Альманах кавалерів Всесвітнього Ордена Золотої Зірки Гіппократа «Гранд Доктор»",
 copied:"Посилання на цей розворот скопійовано", linkP:"Посилання:", award:l=>`Нагорода: ${l.name}`
},
en:{
 AWARD:`<span class="ln">of the World Order of the Golden Star</span>${HE}`,
 ORDER:`<span class="ln">World Order of the Golden Star</span>${HE}`,
 eyeb:l=>l.g==="p"?"Holders of the Order of Hippocrates":"Holder of the Order of Hippocrates", joint:"Joint award",
 meta:l=>`Decision <span class="nw"><b>No. ${esc(l.no)}</b></span> · <span class="nw">${esc(l.date)}</span> · <span class="nw">${esc(l.city)}</span>`,
 cap:l=>`${esc(l.date)} · ${esc(l.city)}`,
 EB:{cert:l=>`Diploma of the Order · No. ${esc(l.no)}`, set:l=>`Order and diploma · No. ${esc(l.no)}`, photo:l=>"Presentation of the Order", star:l=>"Insignia of the Order"},
 ALT:{cert:"Diploma of a holder of the Order of Hippocrates", set:"Order of Hippocrates “Grand Doctor”, diploma and certificate", photo:"Presentation of the Order of Hippocrates", star:"World Order of the Golden Star of Hippocrates “Grand Doctor”"},
 zoom:"Enlarge image", reasonsH:"Grounds for the Order", ogm:n=>`Almanac of the Holders · page ${n}`, more:l=>l.g==="p"?"Holders’ page →":"Holder’s page →", lauUrl:l=>`${SITE}laureates/${l.page}/?lang=en`,
 cover:`<div class="org"><span class="ln">Public organization</span><span class="ln">“Embassy of Cultural Diplomacy”</span></div>`, big:"ALMANAC", sub:"of the Holders", tom:"Volume I · 2026",
 exl:`<span class="ln">Embassy of Cultural Diplomacy</span>`,
 title:`<div class="org"><span class="ln">Public organization</span><span class="ln">“Embassy of Cultural Diplomacy”</span></div>
 <h2 class="serif"><span class="ln">Almanac</span><span class="ln">of the Holders</span></h2>`, tm:`<span class="ln">Volume One</span><span class="ln">Kyiv · 2026</span>`,
 prose:`<h3>Foreword</h3><i class="orn"></i>
 <p class="first">This book is a golden chronicle of honour to those who hold in their hands the most precious treasure on earth: human life. Its pages shine with the names of physicians whom the Public organization <span class="nw">“Embassy of Cultural Diplomacy”</span> has deemed worthy of the World Order of the Golden Star of Hippocrates <span class="nw">“Grand Doctor”</span>.</p>
 <p>More than two thousand years have passed since Hippocrates, the father of medicine, bequeathed to the physician wisdom, conscience and mercy. His precept lives in every sleepless vigil, in every hand held out to the sick, in every breath given back to a human being.</p>
 <p>The holders of the Order are the pride of the healing art. Their knowledge is lit by kindness, their mastery is warmed by love for humankind, and their labour brings hope where it was fading a moment before.</p>
 <p>Let us bow our heads before the greatness of their calling. May the Golden Star of Hippocrates shine above them, and may every new page of this book reveal one more glorious name to the world!</p>
 <div class="sign"><small class="gr">Editor-in-Chief</small>Roman Volodymyrovych Kashyrin<small>Founder of the Public organization <span class="nw">“Embassy of Cultural Diplomacy”</span></small></div>`,
 toc:"Contents", secs:[["Symbolism of the Order",6],["Mission of the Order",7],["Motto of the Order",8]], odeT:"Ode to the Holders",
 mh:`<span class="ln">Magnus Doctor</span>`, motto:`<span class="ln">“Great Physician”</span>`,
 symH:"Symbolism of the Order", sym:[
  ["Hippocrates","At the heart of the Order shines the father of medicine: the ethical foundations of healing, wisdom and responsibility."],
  ["Magnus Doctor","“Great Physician”: recognition of the highest professionalism and of the service to people on which medicine rests."],
  ["Primum non nocere","“First, do no harm”: the precept that guides a physician in every decision and every deed."],
  ["The Golden Star","Eight golden rays set with crystals carry the light of knowledge to every country. Ruby enamel honours life and the heart, white guards the purity of service."]],
 goalH:"Mission of the Order", goals:[
  ["Medical ethics","Upholding ethical standards in medical practice, teaching humanity and compassion."],
  ["International cooperation","A network of healthcare professionals sharing experience, knowledge and best practice."],
  ["Research and innovation","Supporting research, new methods of treatment and medical technologies."],
  ["Access to care","Equal access to medical care for all, especially where resources are scarce."],
  ["Education and training","Learning programmes for healthcare workers, medical students and volunteers."]],
 oathT:`<span class="ln">“First, do no harm”</span>`, oathP:"A principle that has underpinned medicine for more than two thousand years. It illumines every deed of the holders and members of the Order.",
 odeH:`<span class="ln">Ode</span><span class="ln">to the Holders of the Order</span>`,
 ode:[["Above the world the Golden Star is burning,","Its ruby heart aflame with sacred light;","And Hippocrates, through ages still returning,","Inspires his sons to labour through the night."],["When darkness stands unyielding at the door","And breath grows faint as candles in the air,","The dawn comes rising, radiant once more,","From healing hands, from wisdom and from care."],["To do no harm: this holy oath they cherish,","With love and knowledge as their sword and shield;","Through them no flame of hope is left to perish,","And to their skill the deepest sorrows yield."],["So honour, knights of mercy, to your calling,","Whose hearts for others burn both near and far!","Through all the years, on you forever falling,","Shine down the light of the immortal Star!"]],
 endb:`<span class="ln">Primum non nocere</span>`, ends:`<span class="ln">Order of the Golden Star</span><span class="ln">of Hippocrates</span>`,
 backorg:`<span class="ln">Public organization</span><span class="ln">“Embassy of Cultural Diplomacy”</span>`,
 docT:l=>(l?l.name+" — ":"")+"Almanac of the Holders of the Order of Hippocrates “Grand Doctor”",
 pos:{cover:"Cover",backc:"Back cover",title:"Title page",s2:"Foreword · Contents",s3:"Symbolism of the Order",s4:"Mission · Motto",ode:"Ode to the Holders",page:(a,b)=>`Page ${a} of ${b}`,spread:(a,b)=>`Spread ${a} of ${b}`},
 sndOn:"Turn sound off", sndOff:"Turn sound on",
 shareT:l=>l?`${l.name} — ${l.g==="p"?"holders":"holder"} of the World Order of the Golden Star of Hippocrates “Grand Doctor”`:"Almanac of the Holders of the World Order of the Golden Star of Hippocrates “Grand Doctor”",
 copied:"Link to this spread copied", linkP:"Link:", award:l=>`Award: ${l.name}`
}}[LANG];
