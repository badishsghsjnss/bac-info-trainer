from pickle import load, dump
from numpy import array


def Valide_code(ch):
    ok = len(ch) == 5
    i = 0
    while ok and i < len(ch):
        ok = "0" <= ch[i] <= "9"
        i = i + 1
    return ok


def Valide_nom(ch):
    ok = ch != ""
    i = 0
    while ok and i < len(ch):
        ok = ("A" <= ch[i].upper() <= "Z") or ch[i] == " "
        i = i + 1
    return ok


def Saisir(nf):
    n = int(input("Nombre de candidats : "))
    while not (3 <= n <= 20):
        n = int(input("Nombre de candidats : "))
    f = open(nf, "wb")
    for i in range(n):
        e = dict(code=str, nom=str, score=int)
        e["code"] = input("Code : ")
        while not Valide_code(e["code"]):
            e["code"] = input("Code : ")
        e["nom"] = input("Nom : ")
        while not Valide_nom(e["nom"]):
            e["nom"] = input("Nom : ")
        e["score"] = int(input("Score : "))
        while not (0 <= e["score"] <= 100):
            e["score"] = int(input("Score : "))
        dump(e, f)
    f.close()


def Palindrome(ch):
    if len(ch) <= 1:
        return True
    elif ch[0] != ch[len(ch) - 1]:
        return False
    else:
        return Palindrome(ch[1:len(ch) - 1])


def Charger(nf, T):
    f = open(nf, "rb")
    n = 0
    fin = False
    while not fin:
        try:
            e = load(f)
            if Palindrome(e["code"]):
                e["score"] = e["score"] + 5
                if e["score"] > 100:
                    e["score"] = 100
            T[n] = e
            n = n + 1
        except:
            fin = True
    f.close()
    return n


def Trier(T, n):
    echange = True
    while echange:
        echange = False
        for i in range(n - 1):
            if T[i]["score"] < T[i + 1]["score"]:
                aux = T[i]
                T[i] = T[i + 1]
                T[i + 1] = aux
                echange = True
        n = n - 1


def Generer(T, n, nf):
    f = open(nf, "w")
    for i in range(n):
        if T[i]["score"] >= 50:
            f.write(str(i + 1) + ";" + T[i]["nom"] + ";" + str(T[i]["score"]) + "\n")
    f.close()


def Afficher(nf):
    f = open(nf, "r")
    ligne = f.readline()
    while ligne != "":
        print(ligne, end="")
        ligne = f.readline()
    f.close()


# Programme principal
T = array([dict()] * 20)
Saisir("candidats.dat")
n = Charger("candidats.dat", T)
Trier(T, n)
Generer(T, n, "resultat.txt")
Afficher("resultat.txt")
