from pickle import load, dump
from numpy import array


def Valide_code(ch):
    return len(ch) == 3 and "A" <= ch[0] <= "Z" and ch[1:3].isdecimal()


def Saisir(nf):
    n = int(input("Nombre de commandes : "))
    while not (5 <= n <= 50):
        n = int(input("Nombre de commandes : "))
    f = open(nf, "w")
    for i in range(n):
        code = input("Code : ")
        while not Valide_code(code):
            code = input("Code : ")
        qte = int(input("Quantité : "))
        while not (1 <= qte <= 50):
            qte = int(input("Quantité : "))
        prix = float(input("Prix unitaire : "))
        while not (prix > 0):
            prix = float(input("Prix unitaire : "))
        f.write(code + "#" + str(qte) + "#" + str(prix) + "\n")
    f.close()


def Recherche(T, nb, code):
    i = 0
    while i < nb and T[i]["code"] != code:
        i = i + 1
    if i < nb:
        pos = i
    else:
        pos = -1
    return pos


def Regrouper(nf, T):
    f = open(nf, "r")
    nb = 0
    ligne = f.readline()
    while ligne != "":
        ligne = ligne[0:len(ligne) - 1]
        p1 = ligne.find("#")
        code = ligne[0:p1]
        reste = ligne[p1 + 1:len(ligne)]
        p2 = reste.find("#")
        qte = int(reste[0:p2])
        prix = float(reste[p2 + 1:len(reste)])
        pos = Recherche(T, nb, code)
        if pos == -1:
            e = dict(code=str, qte=int, montant=float)
            e["code"] = code
            e["qte"] = qte
            e["montant"] = qte * prix
            T[nb] = e
            nb = nb + 1
        else:
            T[pos]["qte"] = T[pos]["qte"] + qte
            T[pos]["montant"] = T[pos]["montant"] + qte * prix
        ligne = f.readline()
    f.close()
    return nb


def Avant(a, b):
    return a["montant"] > b["montant"] or (a["montant"] == b["montant"] and a["code"] < b["code"])


def Trier(T, nb):
    for i in range(1, nb):
        aux = T[i]
        j = i
        while j > 0 and Avant(aux, T[j - 1]):
            T[j] = T[j - 1]
            j = j - 1
        T[j] = aux


def Sauver(T, nb, nf):
    f = open(nf, "wb")
    for i in range(nb):
        dump(T[i], f)
    f.close()


def Rapport(nf_bin, nf_txt):
    fb = open(nf_bin, "rb")
    ft = open(nf_txt, "w")
    total = 0
    qmax = 0
    cmax = ""
    fin = False
    while not fin:
        try:
            e = load(fb)
            ft.write(e["code"] + ";" + str(e["qte"]) + ";" + str(round(e["montant"], 3)) + "\n")
            total = total + e["montant"]
            if e["qte"] > qmax:
                qmax = e["qte"]
                cmax = e["code"]
        except:
            fin = True
    ft.write("Total;" + str(round(total, 3)) + "\n")
    fb.close()
    ft.close()
    print("Produit le plus vendu :", cmax, "(", qmax, "unités )")


def Afficher(nf):
    f = open(nf, "r")
    ligne = f.readline()
    while ligne != "":
        print(ligne, end="")
        ligne = f.readline()
    f.close()


# Programme principal
T = array([dict()] * 50)
Saisir("commandes.txt")
nb = Regrouper("commandes.txt", T)
Trier(T, nb)
Sauver(T, nb, "produits.dat")
Rapport("produits.dat", "rapport.txt")
Afficher("rapport.txt")
