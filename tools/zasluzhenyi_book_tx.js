const TX={
uk:{
 AWARD:`<span class="ln">«Заслужений митець України»</span>`,
 ORDER:`<span class="ln">Почесне звання</span><span class="ln">«Заслужений митець України»</span>`,
 eyeb:l=>`Почесне звання`, joint:"Спільне вшанування",
 meta:l=>`Рішення <span class="nw"><b>№ ${esc(l.no)}</b></span> · <span class="nw">${esc(l.date)}</span> · <span class="nw">м. ${esc(l.city)}</span>`,
 cap:l=>`${esc(l.date)} · м. ${esc(l.city)}`,
 EB:{cert:l=>`Грамота · № ${esc(l.no)}`, set:l=>`Медаль, грамота й посвідчення · № ${esc(l.no)}`, photo:l=>"Вручення відзнаки", star:l=>"Медаль"},
 ALT:{cert:"Почесна грамота", set:"Грамота, медаль у футлярі та посвідчення «Заслужений митець України»", photo:"Вручення відзнаки", star:"Медаль «Заслужений митець України»"},
 zoom:"Збільшити зображення", reasonsH:"За що присвоєно звання", ogm:n=>`Альманах «Заслужений митець України» · сторінка ${n}`, more:l=>`Сторінка ${({m:"лауреата",f:"лауреатки",p:"лауреатів"})[l.g]} →`, lauUrl:l=>`${SITE}laureates/${l.page}/?lang=uk`,
 cover:`<div class="org"><span class="fit">ГО «Посольство культурної дипломатії»</span></div>`, big:"АЛЬМАНАХ", sub:"лауреатів почесного звання", tom:"Том I · 2026",
 exl:`<span class="ln">Посольство</span><span class="ln">культурної дипломатії</span>`,
 title:`<div class="org"><span class="ln">Громадська організація</span><span class="ln">«Посольство культурної дипломатії»</span></div>
 <h2 class="serif"><span class="ln">Альманах</span><span class="ln">лауреатів</span></h2>`, tm:`<span class="ln">Том перший</span><span class="ln">Київ · 2026</span>`,
 civic:"Громадське почесне звання ГО «Посольство культурної дипломатії». Державною нагородою воно не є.",
 prose:`<h3>Слово до альманаху</h3><i class="orn"></i>
 <p class="first">Кожен народ промовляє до вічності голосом своїх митців. Ця книга розгортає перед Вами золоті сторінки шани тим, хто віддав мистецтву своє серце і чий осяйний талант є гордістю українського народу.</p>
 <p>Тут сяють імена творців, яких громадська організація <span class="nw">«Посольство культурної дипломатії»</span> удостоїла почесного звання <span class="nw">«Заслужений митець України»</span>. Їхній спів зігріває душі, їхній танець окрилює, їхні барви дарують миті безсмертя, а натхненне слово береже пам’ять поколінь.</p>
 <p>Талант дарує митцеві небо, а визнання дарують люди. Тому ми називаємо ці імена вголос, урочисто й захоплено, з безмежною вдячністю за кожну мить краси, подаровану Україні та світові.</p>
 <p>Нехай же золотий колос медалі сяє над ними, мов благословення рідної землі, а кожна нова сторінка відкриває ще одну зорю на небосхилі українського мистецтва!</p>
 <div class="sign"><small class="gr">Головний редактор</small>Роман Володимирович Каширін<small>Засновник ГО «Посольство культурної дипломатії»</small></div>`,
 toc:"Зміст", secs:[["Що промовляє медаль",6],["Мистецтво, що є душею України",7],["За що присвоюється звання",8],["Грамота і посвідчення",9],["Шлях до звання",10]], odeT:"Ода митцям України",
 medT:"Медаль", 
 symH:"Що промовляє медаль", sym:[
  ["Золотий колос","Високий і стрункий, він здіймається крізь усе поле медалі. Це шана невтомній праці, що дає щедрі плоди для рідної землі."],
  ["Прапор, що майорить","Синьо-жовта емаль ллється вільною хвилею: небо й пшеничний лан, незламність і гідність."],
  ["Коло єдності","Золотий обід єднає народ навколо творення, миру та злагоди."],
  ["Стрічка України","Барви Батьківщини осяюють медаль згори й нагадують, кому присвячено кожне звершення."]],
 artH:"Мистецтво, що є душею України", art:[
  ["Музика і спів","Голос і мелодія, у яких бринить душа України."],
  ["Театр і кіно","Сцена й екран, що змушують серця тисяч людей битися в одному ритмі."],
  ["Танець","Політ, грація і вогонь, у яких оживає краса народу."],
  ["Живопис і скульптура","Барви й форми, що дарують миті безсмертя."],
  ["Художнє слово","Поезія і проза, які бережуть пам’ять та окрилюють рідну мову."],
  ["Народне мистецтво","Золоті руки майстрів, у яких живе мудрість поколінь."]],
 forH:"За що присвоюється звання", fors:[
  ["Талант і майстерність","За яскравий творчий дар, довершеність і натхненну працю, плоди якої захоплюють і зворушують."],
  ["Вірність українській культурі","За збереження національних традицій і щедре примноження духовної скарбниці народу."],
  ["Уславлення України","За гідне представлення українського мистецтва на Батьківщині та далеко за її межами."],
  ["Світло для людей","За передавання майстерності учням, благородство і творчість, що дарує надію та єднає серця."]],
 docH:"Грамота і посвідчення", docP:"Урочиста грамота в золотому орнаменті та іменне посвідчення із золотим тисненням.", docA:["Почесна грамота","Посвідчення"],
 wayH:"Шлях до звання", way:[
  ["Заявка","Надішліть ім’я кандидата, розповідь про діяльність і найяскравіші здобутки, фотографію та контакти."],
  ["Відбір","Гідних обирає Організаційний комітет. Звання присвоюється за творчі заслуги протягом усього року."],
  ["Вшанування","Лауреат отримує медаль, іменне посвідчення з фотографією та почесну грамоту."],
  ["Сторінка в альманасі","Ім’я лауреата вписується до цієї книги, де воно сяятиме для нащадків."]],
 odeH:`<span class="ln">Ода</span><span class="ln">митцям України</span>`,
 ode:[["Коли мовчала ніч над рідним краєм,","Ви засвітили пісню, мов зорю;","І досі світ її вогонь вбирає,","Вклоняючись святому вівтарю."],["У вашім танці степ і вільний вітер,","У ваших барвах сонце і блакить;","Між золотих рядків, між мудрих літер","Душа народу світиться й бринить."],["Високий колос на медалі сяє,","Мов знак подяки щирому труду;","Вітчизна вас із гордістю вітає,","Підносячи ваш дар, немов звізду."],["Творіть, митці, щоб не згасало світло,","Щоб рідний край у пісні вічно жив,","Щоб Україна зоряно розквітла","У золоті небес і щедрих нив!"]],
 endb:`<span class="ln">Мистецтво вічне</span>`, ends:`<span class="ln">Заслужений</span><span class="ln">митець України</span>`,
 backorg:`<span class="ln">Громадська організація</span><span class="ln">«Посольство культурної дипломатії»</span>`,
 docT:l=>(l?l.name+" — ":"")+"Альманах «Заслужений митець України»",
 pos:{cover:"Обкладинка",backc:"Задня обкладинка",title:"Титул",s2:"Слово · Зміст",s3:"Медаль",s4:"Мистецтво · За що",s5:"Відзнаки · Шлях до звання",ode:"Ода митцям України",page:(a,b)=>`Сторінка ${a} з ${b}`,spread:(a,b)=>`Розворот ${a} з ${b}`},
 sndOn:"Вимкнути звук", sndOff:"Увімкнути звук",
 shareT:l=>l?`${l.name} — почесне звання «Заслужений митець України»`:"Альманах «Заслужений митець України»",
 copied:"Посилання на цей розворот скопійовано", linkP:"Посилання:", award:l=>`Нагорода: ${l.name}`
},
en:{
 AWARD:`<span class="ln">“Honoured Artist of Ukraine”</span>`,
 ORDER:`<span class="ln">Honorary title</span><span class="ln">“Honoured Artist of Ukraine”</span>`,
 eyeb:l=>`Honorary title`, joint:"Joint honour",
 meta:l=>`Decision <span class="nw"><b>No. ${esc(l.no)}</b></span> · <span class="nw">${esc(l.date)}</span> · <span class="nw">${esc(l.city)}</span>`,
 cap:l=>`${esc(l.date)} · ${esc(l.city)}`,
 EB:{cert:l=>`Diploma · No. ${esc(l.no)}`, set:l=>`Medal, diploma and certificate · No. ${esc(l.no)}`, photo:l=>"Presentation of the award", star:l=>"The medal"},
 ALT:{cert:"Diploma of honour", set:"Diploma, medal in its case and certificate “Honoured Artist of Ukraine”", photo:"Presentation of the award", star:"“Honoured Artist of Ukraine” medal"},
 zoom:"Enlarge image", reasonsH:"What the title is conferred for", ogm:n=>`Almanac “Honoured Artist of Ukraine” · page ${n}`, more:l=>l.g==="p"?"Laureates’ page →":"Laureate’s page →", lauUrl:l=>`${SITE}laureates/${l.page}/?lang=en`,
 cover:`<div class="org"><span class="ln">Public organization</span><span class="ln">“Embassy of Cultural Diplomacy”</span></div>`, big:"ALMANAC", sub:"of the laureates of the honorary title", tom:"Volume I · 2026",
 exl:`<span class="ln">Embassy of Cultural Diplomacy</span>`,
 title:`<div class="org"><span class="ln">Public organization</span><span class="ln">“Embassy of Cultural Diplomacy”</span></div>
 <h2 class="serif"><span class="ln">Almanac</span><span class="ln">of the Laureates</span></h2>`, tm:`<span class="ln">Volume One</span><span class="ln">Kyiv · 2026</span>`,
 civic:"A civic honorary title of the Public organization “Embassy of Cultural Diplomacy”. It is not a state award.",
 prose:`<h3>Foreword</h3><i class="orn"></i>
 <p class="first">Every people speaks to eternity through the voices of its artists. This book opens before you the golden pages of honour to those who have given their hearts to art and whose radiant talent is the pride of the Ukrainian people.</p>
 <p>Here shine the names of the creators whom the Public organization <span class="nw">“Embassy of Cultural Diplomacy”</span> has deemed worthy of the honorary title <span class="nw">“Honoured Artist of Ukraine”</span>. Their song warms the soul, their dance gives it wings, their colours grant immortality to a moment, and their inspired word guards the memory of generations.</p>
 <p>Talent is a gift of heaven, while recognition is a gift of people. And so we speak these names aloud, with solemn delight and boundless gratitude for every moment of beauty given to Ukraine and to the world.</p>
 <p>May the golden ear of wheat upon the medal shine above them like a blessing of the native land, and may every new page reveal one more star in the firmament of Ukrainian art!</p>
 <div class="sign"><small class="gr">Editor-in-Chief</small>Roman Volodymyrovych Kashyrin<small>Founder of the Public organization <span class="nw">“Embassy of Cultural Diplomacy”</span></small></div>`,
 toc:"Contents", secs:[["What the medal says",6],["Art that is the soul of Ukraine",7],["What the title is conferred for",8],["The diploma and the certificate",9],["The path to the title",10]], odeT:"Ode to the Artists of Ukraine",
 medT:"The medal",
 symH:"What the medal says", sym:[
  ["The golden ear of wheat","Tall and graceful, it rises through the whole field of the medal in tribute to tireless labour that bears generous fruit for the native land."],
  ["The flag in the wind","The blue and yellow enamel flows in a free wave: the sky and the wheat field, steadfastness and dignity."],
  ["The circle of unity","The golden rim unites the people around creation, peace and concord."],
  ["The ribbon of Ukraine","The colours of the Homeland crown the medal and recall to whom every achievement is dedicated."]],
 artH:"Art that is the soul of Ukraine", art:[
  ["Music and song","Voice and melody in which the soul of Ukraine resounds."],
  ["Theatre and cinema","Stage and screen that make thousands of hearts beat as one."],
  ["Dance","Flight, grace and fire that bring the beauty of a people to life."],
  ["Painting and sculpture","Colours and forms that grant immortality to a moment."],
  ["The literary word","Poetry and prose that guard memory and give wings to the native tongue."],
  ["Folk art","The golden hands of masters in which the wisdom of generations lives on."]],
 forH:"What the title is conferred for", fors:[
  ["Talent and mastery","For a brilliant creative gift, perfection of craft and inspired labour whose fruits delight and move the heart."],
  ["Devotion to Ukrainian culture","For preserving national traditions and generously enriching the spiritual treasury of the people."],
  ["Glorifying Ukraine","For worthily representing Ukrainian art in the Homeland and far beyond its borders."],
  ["Light for people","For passing mastery on to pupils, for nobility of spirit and for art that gives hope and unites hearts."]],
 docH:"The diploma and the certificate", docP:"A solemn diploma in golden ornament and a personal certificate with gold embossing.", docA:["Diploma of honour","Certificate"],
 wayH:"The path to the title", way:[
  ["Application","Send the candidate’s name, an account of their work and most brilliant achievements, a photograph and contact details."],
  ["Selection","The worthy are chosen by the Organising Committee. The title is conferred for creative merit throughout the year."],
  ["Celebration","The laureate receives the medal, a personal certificate with a photograph and a diploma of honour."],
  ["A page in the almanac","The laureate’s name is inscribed in this book, where it will shine for generations to come."]],
 odeH:`<span class="ln">Ode</span><span class="ln">to the Artists of Ukraine</span>`,
 ode:[["When night lay silent on your native land,","You lit a song as heaven lights a star;","The world still holds to that bright flame its hand","And hears its holy music from afar."],["The steppe, the wind live freely in your dance,","The sun and azure through your colours roll;","In every golden line, at every glance,","There shines and sings your people’s living soul."],["High on the medal gleams an ear of wheat,","A sign of thanks for labour’s sacred art;","The Homeland rises, proud, your gift to greet,","And keeps your names forever in her heart."],["Create, O artists, let the light not cease,","And let your land live ever in your song!","So may Ukraine in starlight bloom in peace","Where golden fields and radiant skies belong!"]],
 endb:`<span class="ln">Art is eternal</span>`, ends:`<span class="ln">Honoured Artist</span><span class="ln">of Ukraine</span>`,
 backorg:`<span class="ln">Public organization</span><span class="ln">“Embassy of Cultural Diplomacy”</span>`,
 docT:l=>(l?l.name+" — ":"")+"Almanac “Honoured Artist of Ukraine”",
 pos:{cover:"Cover",backc:"Back cover",title:"Title page",s2:"Foreword · Contents",s3:"The medal",s4:"Art · Merits",s5:"Insignia · The path",ode:"Ode to the Artists",page:(a,b)=>`Page ${a} of ${b}`,spread:(a,b)=>`Spread ${a} of ${b}`},
 sndOn:"Turn sound off", sndOff:"Turn sound on",
 shareT:l=>l?`${l.name} — honorary title “Honoured Artist of Ukraine”`:"Almanac “Honoured Artist of Ukraine”",
 copied:"Link to this spread copied", linkP:"Link:", award:l=>`Award: ${l.name}`
}}[LANG];
