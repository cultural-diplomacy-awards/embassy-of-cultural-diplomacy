/* Номінації сайту ордена «Велич Жінки України» беруться з сайту премії (одне джерело).
   Після зміни номінацій на сайті премії: node tools/velich_nominations.js (з кореня). */
const fs=require('fs'),vm=require('vm');const P='velich-zhinky-ukrainy/';
const h=fs.readFileSync(P+'index.html','utf8');
const cut=n=>{const i=h.indexOf('const '+n+'=[')+('const '+n+'=').length,j=h.indexOf('\n];',i)+2;return vm.runInNewContext('('+h.slice(i,j)+')')};
const C=cut('C_UK'),S=cut('S_UK');
const w={};vm.runInNewContext(fs.readFileSync(P+'i18n-en.js','utf8'),{window:w});
const D={};vm.runInNewContext(fs.readFileSync(P+'ad-astra.js','utf8'),{Sky:{add:o=>Object.assign(D,o),rule(){}}});
const miss=[];const r=s=>{if(!D[s])miss.push(s);return D[s]||s};
const uk={C:C.map(c=>[c.t,c.n]),S},en={C:w.VZU_EN_C.map(c=>[c.t,c.n]),S:w.VZU_EN_S};
const x={C:uk.C.map(([t,n])=>[r(t),n.map(a=>a.map(r))]),S:S.map(([t,n])=>[r(t),n.map(r)])};
if(JSON.stringify(uk.C.map(c=>c[1].length))!==JSON.stringify(en.C.map(c=>c[1].length))||JSON.stringify(S.map(c=>c[1].length))!==JSON.stringify(en.S.map(c=>c[1].length)))throw 'uk/en різняться';
fs.writeFileSync('order-velich/nominations.js','/* Створює tools/velich_nominations.js з номінацій сайту премії. Вручну не правити. */\nwindow.OV_NOM='+JSON.stringify({uk,en})+';\n');
fs.writeFileSync('/tmp/nom-sky.json',JSON.stringify(x));
console.log('номінацій',C.reduce((a,c)=>a+c.n.length,0),'спеціальних',S.reduce((a,c)=>a+c[1].length,0),'без пари',miss);
