// Полиця альманахів на фасаді (#library). cv — обкладинка biblioteka/covers/<cv>-uk|en.webp. Новий альманах — додати рядок у LIB_BOOKS
// (і в масив BOOKS у embassy/biblioteka/index.html). url: null → «Готується до видання».
const LIB_BOOKS=[
  {cv:"cd",v:"?v=3",url:{uk:"../knyha/?lang=uk",en:"../knyha/en/"},uk:["Альманах лауреатів","Міжнародна премія","«Культурна дипломатія»"],en:["Almanac of the Laureates","International Award","“Cultural Diplomacy”"]},
  {cv:"golden-star",url:{uk:"../order-golden-star/knyha/",en:"../order-golden-star/knyha/en/"},uk:["Альманах кавалерів","Всесвітній Орден Золотої Зірки","культурної дипломатії"],en:["Almanac of the Holders","World Order of the Golden Star","of Cultural Diplomacy"]},
  {cv:"credo",v:"?v=2",url:{uk:"../order-credo/knyha/",en:"../order-credo/knyha/en/"},uk:["Альманах кавалерів","Всесвітній Орден Золотої Зірки","«Кредо»"],en:["Almanac of the Holders","World Order of the Golden Star","“Credo”"]},
  {cv:"velich",v:"?v=2",url:{uk:"../velich-zhinky-ukrainy/knyha/",en:"../velich-zhinky-ukrainy/knyha/en/"},uk:["Альманах лауреаток","Міжнародна премія","«Велич Жінки України»"],en:["Almanac of the Laureates","International Award","“Greatness of the Woman of Ukraine”"]},
  {cv:"velich-order",url:{uk:"../velich-zhinky-ukrainy/orden-knyha/",en:"../velich-zhinky-ukrainy/orden-knyha/en/"},uk:["Альманах кавалерок","Всесвітній Орден Зірки","«Велич Жінки України»"],en:["Almanac of the Holders","World Order of the Star","“Greatness of the Woman of Ukraine”"]},
  {cv:"hippocrates",url:{uk:"../order-hippocrates/knyha/?lang=uk",en:"../order-hippocrates/knyha/en/"},uk:["Альманах кавалерів","Всесвітній Орден Золотої Зірки","Гіппократа «Гранд Доктор»"],en:["Almanac of the Holders","World Order of the Golden Star","of Hippocrates “Grand Doctor”"]},
  {cv:"muses",url:{uk:"../order-nine-muses/knyha/?lang=uk",en:"../order-nine-muses/knyha/en/"},uk:["Альманах Ордена","Геральдичний Орден","Дев'яти Муз"],en:["Almanac of the Order","Heraldic Order","of the Nine Muses"]},
  {cv:"grandees",url:{uk:"../grandy-odesy/knyha/?lang=uk",en:"../grandy-odesy/knyha/?lang=en"},uk:["Альманах Грандів","Всесвітній Орден","«Гранди Одеси»"],en:["Almanac of the Grandees","World Order","“Grandees of Odessa”"]},
  {cv:"ecoart",url:{uk:"../order-ecoart/knyha/?lang=uk",en:"../order-ecoart/knyha/?lang=en"},uk:["Альманах Ордена","Всесвітній Орден","EcoArt"],en:["Almanac of the Order","World Order","of EcoArt"]},
  {cv:"mytets", url:{uk:"../zasluzhenyi/knyha/?lang=uk",en:"../zasluzhenyi/knyha/?lang=en"},uk:["Золотий Альманах лауреатів","Почесне звання","«Заслужений митець України»"],en:["Golden Almanac of the Laureates","Honorary Title","“Honoured Artist of Ukraine”"]},
  {cv:"akademiia",url:{uk:"../akademiia/knyha/?lang=uk",en:"../akademiia/knyha/?lang=en"},uk:["Альманах лауреатів","Сузір’я лауреатів","«Академія Аркадія»"],en:["Almanac of the Laureates","A constellation of laureates","“Academy Arcadia”"]},
  {cv:"arkadiia",url:{uk:"../akademiia-arkadiia/?lang=uk",en:"../akademiia-arkadiia/?lang=en"},uk:["Академія Аркадія","Храм, у який входять,","щоб стати величнішими"],en:["Academy Arcadia","A temple you enter","to become greater"]}
];

// Підписи розділу: українська (uk) і решта мов (en)
const LIB_T={uk:{cap:"Сайт-книга · гортайте сторінки",soon:"Готується до видання"},
  en:{cap:"A Book-Website · turn the pages",soon:"In preparation"}};
