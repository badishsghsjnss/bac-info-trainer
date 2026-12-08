from numpy import array
from pickle import load, dump


def Nom_valide(ch):
    ok = 2 <= len(ch) <= 5
    i = 0
    while ok and i < len(ch):
        ok = "A" <= ch[i] <= "Z"
        i = i + 1
    return ok


def Saisir(nf):
    n = int(input("Nombre de matchs : "))
    while not (3 <= n <= 30):
        n = int(input("Nombre de matchs : "))
    f = open(nf, "w")
    for i in range(n):
        e1 = input("Equipe 1 : ")
        while not Nom_valide(e1):
            e1 = input("Equipe 1 : ")
        e2 = input("Equipe 2 : ")
        while not (Nom_valide(e2) and e2 != e1):
            e2 = input("Equipe 2 : ")
        b1 = int(input("Buts equipe 1 : "))
        while not (0 <= b1 <= 20):
            b1 = int(input("Buts equipe 1 : "))
        b2 = int(input("Buts equipe 2 : "))
        while not (0 <= b2 <= 20):
            b2 = int(input("Buts equipe 2 : "))
        f.write(e1 + ";" + e2 + ";" + str(b1) + ";" + str(b2) + "\n")
    f.close()


def Champ(ch, k):
    # retourne le k-ième champ (k = 1, 2, ...) de ch, les champs étant séparés par ";"
    for i in range(k - 1):
        p = ch.find(";")
        ch = ch[p + 1:len(ch)]
    p = ch.find(";")
    if p == -1:
        res = ch
    else:
        res = ch[0:p]
    return res


def Position(T, nb, nom):
    i = 0
    while i < nb and T[i]["nom"] != nom:
        i = i + 1
    return i


def Mettre_a_jour(T, nb, nom, bp, bc):
    # met à jour l'équipe nom (en l'ajoutant si besoin) et retourne le nouveau nb
    k = Position(T, nb, nom)
    if k == nb:
        e = dict(nom=str, pts=int, bp=int, bc=int)
        e["nom"] = nom
        e["pts"] = 0
        e["bp"] = 0
        e["bc"] = 0
        T[nb] = e
        nb = nb + 1
    if bp > bc:
        T[k]["pts"] = T[k]["pts"] + 3
    elif bp == bc:
        T[k]["pts"] = T[k]["pts"] + 1
    T[k]["bp"] = T[k]["bp"] + bp
    T[k]["bc"] = T[k]["bc"] + bc
    return nb


def Classer(nf, T):
    f = open(nf, "r")
    nb = 0
    ligne = f.readline()
    while ligne != "":
        ligne = ligne[0:len(ligne) - 1]
        e1 = Champ(ligne, 1)
        e2 = Champ(ligne, 2)
        b1 = int(Champ(ligne, 3))
        b2 = int(Champ(ligne, 4))
        nb = Mettre_a_jour(T, nb, e1, b1, b2)
        nb = Mettre_a_jour(T, nb, e2, b2, b1)
        ligne = f.readline()
    f.close()
    return nb


def Avant(a, b):
    da = a["bp"] - a["bc"]
    db = b["bp"] - b["bc"]
    return (a["pts"] > b["pts"]) or (a["pts"] == b["pts"] and da > db) or (a["pts"] == b["pts"] and da == db and a["nom"] < b["nom"])


def Trier(T, nb):
    permut = True
    while permut:
        permut = False
        for i in range(nb - 1):
            if Avant(T[i + 1], T[i]):
                aux = T[i]
                T[i] = T[i + 1]
                T[i + 1] = aux
                permut = True
        nb = nb - 1


def Sauver(T, nb, nf):
    f = open(nf, "wb")
    for i in range(nb):
        dump(T[i], f)
    f.close()


def Separer(nf, nf_q, nf_e, q):
    f = open(nf, "rb")
    fq = open(nf_q, "w")
    fe = open(nf_e, "wb")
    rang = 0
    fin = False
    while not fin:
        try:
            e = load(f)
            rang = rang + 1
            if rang <= q:
                fq.write(str(rang) + "-" + e["nom"] + "-" + str(e["pts"]) + "\n")
            else:
                dump(e, fe)
        except:
            fin = True
    f.close()
    fq.close()
    fe.close()


def Afficher_txt(nf):
    f = open(nf, "r")
    print(f.read(), end="")
    f.close()


def Afficher_bin(nf):
    f = open(nf, "rb")
    nb = 0
    fin = False
    while not fin:
        try:
            e = load(f)
            print(e["nom"], e["pts"], "pts", e["bp"] - e["bc"])
            nb = nb + 1
        except:
            fin = True
    f.close()
    print("Nombre d'équipes éliminées :", nb)


# Programme principal
T = array([dict()] * 60)
Saisir("matchs.txt")
nb = Classer("matchs.txt", T)
Trier(T, nb)
Sauver(T, nb, "classement.dat")
Separer("classement.dat", "qualifies.txt", "elimines.dat", 2)
Afficher_txt("qualifies.txt")
Afficher_bin("elimines.dat")
