function init() {
  document.getElementById("mois").value = 1;
  document.getElementById("montant").innerHTML = 0;
}

function calculer() {
  let tarif = Number(document.getElementById("dis").value);
  let n = Number(document.getElementById("mois").value);
  let m = tarif * n;
  if (n >= 6) {
    m = m * 90 / 100;
  }
  document.getElementById("montant").innerHTML = m;
}

function verif() {
  let nom = document.getElementById("nom").value;
  let ok = nom.length > 0;
  let i = 0;
  while (ok && i < nom.length) {
    let c = nom.charAt(i).toUpperCase();
    if (!((c >= "A" && c <= "Z") || c == " ")) {
      ok = false;
    }
    i = i + 1;
  }
  if (!ok) {
    alert("Le nom doit contenir seulement des lettres et des espaces.");
    return false;
  }
  if (document.getElementById("dis").selectedIndex == 0) {
    alert("Il faut choisir une discipline.");
    return false;
  }
  if (!document.getElementById("regl").checked) {
    alert("Il faut accepter le règlement du club.");
    return false;
  }
  return true;
}
