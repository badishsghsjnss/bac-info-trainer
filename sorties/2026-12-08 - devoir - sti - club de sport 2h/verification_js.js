// Teste club.js avec un faux DOM
const fs = require("fs");
const src = fs.readFileSync(process.argv[2], "utf8");
let el = {}; let alerts = [];
global.document = { getElementById: id => el[id] };
global.alert = m => alerts.push(m);
eval(src + "; global.init=init; global.calculer=calculer; global.verif=verif;");
function reset(nom, val, idx, mois, regl) {
  el = { nom: {value: nom}, dis: {value: val, selectedIndex: idx}, mois: {value: mois}, montant: {innerHTML: ""}, regl: {checked: regl} }; alerts = [];
}
reset("", "0", 0, "", false); init(); console.log("init:", el.mois.value, el.montant.innerHTML);
for (const [v, n] of [["45","1"],["45","6"],["70","5"],["70","6"],["55","12"],["0","3"]]) {
  reset("x", v, 1, n, true); calculer(); console.log(`calculer tarif=${v} n=${n} ->`, el.montant.innerHTML);
}
for (const t of [["Ali Ben Salah","45",1,true],["Ali2","45",1,true],["","45",1,true],["Lina","0",0,true],["Lina","45",1,false],["Lina Mansour","70",2,true]]) {
  reset(t[0], t[1], t[2], "3", t[3]); const r = verif(); console.log("verif", JSON.stringify(t[0]), "->", r, alerts[0] || "");
}
