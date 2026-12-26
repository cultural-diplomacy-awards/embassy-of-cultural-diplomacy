/* Сайт журналу «ГІППОКРАТ». Українські тексти стоять в index.html, тут — переклади [English, français] і списки */
"use strict";{
const $=s=>document.querySelector(s),{esc}=RY,t=a=>esc(RY.t(a));
const K={
n1:["The issue","Le numéro"],
n2:["Sections","Rubriques"],
n3:["Be featured","Paraître dans le numéro"],
n4:["Apply","Candidature"],
h1:["There is an art older than empires: the art of giving life back.","Il est un art plus ancien que les empires : l’art de rendre la vie."],
h2:["A stately glossy magazine about physicians, science and the wisdom of the island of Kos. Turn its pages, hear them rustle, and bow your head to those who save lives.","Un majestueux magazine sur papier glacé consacré aux médecins, à la science et à la sagesse de l’île de Cos. Tournez ses pages, écoutez leur froissement et inclinez-vous devant ceux qui sauvent."],
b1:["Open the magazine","Feuilleter le magazine"],
c1:["An issue worthy of the white coat","Un numéro digne de la blouse blanche"],
c2:["The cover of the next issue is still free.","La couverture du prochain numéro est encore libre."],
c3:["It could be yours","Elle peut être la vôtre"],
r1:["Sections","Rubriques"],
r2:["Tap a section and the magazine opens right there.","Touchez une rubrique et le magazine s’ouvrira à la bonne page."],
s1:["Where there is love of humankind, there is also love of the healing art.","Là où est l’amour des hommes, là est aussi l’amour de l’art de guérir."],
o1:["Under the star of Hippocrates","Sous l’étoile d’Hippocrate"],
o2:["The magazine was born beside the World Order of the Golden Star of Hippocrates “Grand Doctor”. The names of its holders shine on these pages.","Le magazine est né auprès de l’Ordre mondial de l’Étoile d’or d’Hippocrate « Grand Docteur ». Les noms de ses chevaliers resplendissent dans ses pages."],
o3:["Website of the Order","Le site de l’Ordre"],
f1:["Your name on the pages of HIPPOCRATES","Votre nom dans les pages d’HIPPOCRATES"],
f2:["Your service deserves the golden gloss. Choose your stage, and we will surround your name with light, words and honour.","Votre service mérite l’or du papier glacé. Choisissez votre scène, et nous entourerons votre nom de lumière, de mots et d’honneur."],
f3:["We send the price and contents of each format in reply to your application. Paid features are marked as partner content: our readers have the right to know. Publication in the magazine has no bearing on the decision to award the Order.","Le tarif et le contenu de chaque formule vous sont envoyés en réponse à votre candidature. Les publications payantes portent la mention « contenu partenaire » : nos lecteurs ont le droit de le savoir. La parution dans le magazine n’a aucun lien avec la décision d’attribuer l’Ordre."],
p1:["Every hero has a page of their own","Chaque héros a sa propre page"],
p2:["See a sample","Voir un exemple"],
w1:["Your way to the pages","Votre chemin jusqu’aux pages"],
a1:["Apply","Envoyez votre candidature"],
a2:["Tell us a few words about yourself. The editors will reply and send the terms.","Parlez-nous de vous en quelques mots. La rédaction vous répondra et vous enverra les conditions."],
a3:["Or write to us:","Ou écrivez-nous :"],
l1:["Full name","Nom et prénom"],
l2:["Phone, email or Facebook link","Téléphone, e-mail ou lien Facebook"],
l3:["City and country","Ville et pays"],
l4:["Format","Formule"],
l5:["Your speciality and a few words about you","Votre spécialité et quelques mots sur vous"],
l6:["I am 18 or older. I agree that the editors of HIPPOCRATES may process my data in order to reply. The application reaches the editors’ mailbox through the FormSubmit service.","J’ai 18 ans ou plus. J’accepte que la rédaction d’HIPPOCRATES traite mes données afin de me répondre. La candidature parvient à la rédaction par le service FormSubmit."],
l7:["Send the application","Envoyer la candidature"],
d1:["Thank you! Your application has been sent. The editors will contact you.","Merci ! Votre candidature a été envoyée. La rédaction vous contactera."],
d2:["It could not be sent automatically. Copy the text and send it to the editors’ address.","L’envoi automatique a échoué. Copiez le texte et envoyez-le à l’adresse de la rédaction."],
d3:["Copy the text","Copier le texte"]};
const F=[
[["Обкладинка","The cover","La couverture"],["Ваш портрет відкриває номер, а Ваша історія стає його серцем. Перше обличчя, яке побачить кожен читач.","Your portrait opens the issue, and your story becomes its heart. The first face every reader sees.","Votre portrait ouvre le numéro et votre histoire en devient le cœur. Le premier visage que verra chaque lecteur."]],
[["Лікар номера","Doctor of the issue","Le médecin du numéro"],["Чотири сторінки: портрет на всю сторінку, шлях у медицині, Ваші вчителі та слово до молодих колег.","Four pages: a full-page portrait, your path in medicine, your teachers and a word to young colleagues.","Quatre pages : un portrait pleine page, votre parcours en médecine, vos maîtres et un mot à vos jeunes confrères."]],
[["Розворот","A spread","Une double page"],["Дві сторінки поруч: великий портрет і стаття про Вас, Вашу справу та Ваш талант.","Two facing pages: a large portrait and an article about you, your calling and your talent.","Deux pages en regard : un grand portrait et un article sur vous, votre métier et votre talent."]],
[["Сторінка","A page","Une page"],["Стаття лікаря, науковця, медичної сестри чи викладача з портретом і кількома словами про автора.","An article by a physician, scientist, nurse or teacher, with a portrait and a few words about the author.","L’article d’un médecin, d’un scientifique, d’une infirmière ou d’un enseignant, avec un portrait et quelques mots sur l’auteur."]],
[["Для клінік","For clinics","Pour les cliniques"],["Партнерський матеріал про клініку, лабораторію, університет чи фонд, оформлений у стилі журналу.","A partner feature on a clinic, laboratory, university or foundation, designed in the style of the magazine.","Un contenu partenaire sur une clinique, un laboratoire, une université ou une fondation, dans le style du magazine."]]];
const PER=[["Портрет, історія та слово, яким Ви хочете поділитися зі світом","Your portrait, your story and the word you wish to share with the world","Votre portrait, votre histoire et la parole que vous voulez offrir au monde"],["Галерея Ваших фотографій і посилання на Ваш Facebook","A gallery of your photographs and a link to your Facebook","La galerie de vos photographies et le lien vers votre Facebook"],["Кнопка, що відкриває журнал саме на Вашій сторінці","A button that opens the magazine right at your page","Un bouton qui ouvre le magazine à votre page"],["Власне посилання, яке можна надіслати колегам, пацієнтам чи друзям","A link of your own to send to colleagues, patients or friends","Un lien à vous, à envoyer à vos confrères, à vos patients ou à vos amis"]];
const WAY=[[["Заявка","Application","Candidature"],["Ви пишете нам, а редакція надсилає умови та відповідає на запитання.","You write to us; the editors send the terms and answer your questions.","Vous nous écrivez ; la rédaction vous envoie les conditions et répond à vos questions."]],[["Матеріали","Materials","Matériaux"],["Надсилаєте фотографії та розповідь про себе. Слово для глянцю підберемо ми.","You send photographs and your story. We find the words worthy of the gloss.","Vous envoyez vos photos et votre récit. Nous trouvons les mots dignes du papier glacé."]],[["Погодження","Approval","Validation"],["Готові сторінки Ви бачите до виходу номера. Без Вашої згоди нічого не виходить у світ.","You see the finished pages before the issue comes out. Nothing appears without your consent.","Vous voyez les pages prêtes avant la parution. Rien ne paraît sans votre accord."]],[["Вихід","The entrance","L’entrée en scène"],["Номер розкривається, і світло падає на Ваше ім’я.","The issue opens, and the light falls upon your name.","Le numéro s’ouvre et la lumière se pose sur votre nom."]]];
const HOL=[["yevhen-markin",["Євген Маркін","Yevhen Markin","Yevhen Markin"],["Невролог, дитячий невролог, епілептолог","Neurologist, paediatric neurologist, epileptologist","Neurologue, neuropédiatre, épileptologue"]],["nazarii-melnyk",["Назарій Мельник","Nazarii Melnyk","Nazarii Melnyk"],["Лікар-реабілітолог, нейрореабілітація","Rehabilitation physician, neurorehabilitation","Médecin de réadaptation, neuroréadaptation"]]];
const CH=["Ще обираю","Not sure yet","J’hésite encore"];let pick=-1;
document.querySelectorAll("[data-i]").forEach(e=>e._uk=e.textContent);
RY.on(L=>{const C=PAGES[0];
 document.querySelectorAll("[data-i]").forEach(e=>e.innerHTML=t([e._uk,...K[e.dataset.i]]));
 document.title=RY.t(["ГІППОКРАТ: журнал про медицину","HIPPOCRATES: a magazine about medicine","HIPPOCRATES : le magazine de la médecine"]);
 document.querySelectorAll("[data-m]").forEach(a=>a.href="../hippokrat/?lang="+RY.mag);document.querySelectorAll("[data-h]").forEach(a=>a.href=a.dataset.h+"?lang="+RY.lang);
 $("#sea").textContent=RY.t(C.issue);$("#lines").innerHTML=[C.main,...C.lines].map(x=>`<li>${t(x)}</li>`).join("");
 const seen={};$("#row").innerHTML=PAGES.map((p,i)=>{if(!p.sec||seen[p.sec]||!["art","star"].includes(p.type))return"";seen[p.sec]=1;return`<li><a href="../hippokrat/?lang=${RY.mag}#p${i+1}"><b>${t(RUBRICS[p.sec])}</b><span>${t(p.toc||p.h)}</span><i>${i+1}</i></a></li>`}).join("");
 $("#fmt").innerHTML=F.map((f,i)=>`<li><h3>${t(f[0])}</h3><p>${t(f[1])}</p><a class="b o" href="#zaiavka" data-f="${i}">${t(["Обрати","Choose","Choisir"])}</a></li>`).join("");
 {const o=["uk","en","fr","de"].includes(RY.lang)?RY.lang:"en";$("#ordl").href="../order-hippocrates/?lang="+o;$("#hol").innerHTML=HOL.map(h=>`<li><a href="../laureates/${h[0]}/?lang=${o}"><b>${t(h[1])}</b>${t(h[2])}</a></li>`).join("")}
 $("#per").innerHTML=PER.map(x=>`<li>${t(x)}</li>`).join("");$("#way").innerHTML=WAY.map(x=>`<li><h3>${t(x[0])}</h3><p>${t(x[1])}</p></li>`).join("");
 const s=$("#f-fmt");if(s.options.length)pick=+s.value;s.innerHTML=`<option value="-1">${t(CH)}</option>`+F.map((f,i)=>`<option value="${i}">${t(f[0])}</option>`).join("");s.value=pick;$("#er").hidden=true});
document.addEventListener("click",e=>{const a=e.target.closest("[data-f]");if(a)$("#f-fmt").value=a.dataset.f});
const bad=m=>{const e=$("#er");e.hidden=false;e.textContent=RY.t(m)};
$("#form").addEventListener("submit",async e=>{e.preventDefault();const v=i=>$("#f-"+i).value.trim();
 if(!v("name")){bad(["Напишіть, будь ласка, Ваше ім’я.","Please enter your name.","Indiquez votre nom, s’il vous plaît."]);return $("#f-name").focus()}
 if(!v("contact")){bad(["Залиште контакт, щоб редакція могла відповісти.","Please leave a contact so that the editors can reply.","Laissez un contact pour que la rédaction puisse vous répondre."]);return $("#f-contact").focus()}
 if(!$("#f-ok").checked)return bad(["Поставте, будь ласка, позначку згоди.","Please tick the consent box.","Cochez la case de consentement, s’il vous plaît."]);
 if(e.target._honey.value)return;$("#er").hidden=true;$("#send").disabled=true;
 const i=+$("#f-fmt").value,d={"Ім’я":v("name"),"Контакт":v("contact"),"Місто":v("city")||"—","Формат":i<0?CH[0]:F[i][0][0],"Про себе":v("msg")||"—","Мова":RY.lang};
 let ok=false;try{const r=await fetch("https://formsubmit.co/ajax/grin_baron@ukr.net",{method:"POST",headers:{"Content-Type":"application/json",Accept:"application/json"},body:JSON.stringify({_subject:"Журнал «ГІППОКРАТ»: заявка",_template:"table",...d})}),j=await r.json();ok=r.ok&&String(j.success)==="true"}catch(_){}
 $("#send").disabled=false;$("#form").hidden=true;if(ok)$("#done").hidden=false;else{$("#txt").value="Журнал «ГІППОКРАТ»: заявка\n"+Object.entries(d).map(x=>x.join(": ")).join("\n");$("#fail").hidden=false}});
$("#copy").onclick=async()=>{const x=$("#txt");x.select();try{await navigator.clipboard.writeText(x.value)}catch(_){document.execCommand("copy")}$("#copy").textContent=RY.t(["Скопійовано","Copied","Copié"])};
RY.run();
}
