# Ma copie du DC pratique « Concours », corrigée (2026-11-14). Note : 7,5/20. Exécuter : python3 "ma_copie_corrigee_concours.py"
from pickle import load, dump
from numpy import array


def saisir(d, f, msg):
    n = int(input(msg))
    while not (d <= n <= f):
        n = int(input(msg))
    return n


def code_valide(ch):
    return len(ch) == 5 and ch.isdecimal()


def nom_valide(ch):
    ok = ch != ""
    i = 0
    while ok and i < len(ch):
        ok = ("A" <= ch[i].upper() <= "Z") or ch[i] == " "
        i = i + 1
    return ok


def remplir_C(npd, n):
    fc = open(npd, "wb")
    for i in range(n):
        cand = dict(code=str, nom=str, score=int)
        co = input("code = ")
        while not code_valide(co):
            co = input("code = ")
        no = input("nom = ")
        while not nom_valide(no):
            no = input("nom = ")
        sc = int(input("score = "))
        while not (0 <= sc <= 100):
            sc = int(input("score = "))
        cand["code"] = co
        cand["nom"] = no
        cand["score"] = sc
        dump(cand, fc)
    fc.close()


def palindrome(ch):
    if len(ch) <= 1:
        return True
    elif ch[0] != ch[len(ch) - 1]:
        return False
    else:
        return palindrome(ch[1:len(ch) - 1])


def remplir_T(npd, t):
    fc = open(npd, "rb")
    n = 0
    fin_fich = False
    while not fin_fich:
        try:
            e = load(fc)
            if palindrome(e["code"]):
                if e["score"] <= 95:
                    e["score"] = e["score"] + 5
                else:
                    e["score"] = 100
            t[n] = e
            n = n + 1
        except:
            fin_fich = True
    fc.close()
    return n


def trier_T(t, n):
    echange = True
    while echange:
        echange = False
        for i in range(n - 1):
            if t[i]["score"] < t[i + 1]["score"]:
                aux = t[i]
                t[i] = t[i + 1]
                t[i + 1] = aux
                echange = True
        n = n - 1


def creer_Res(npt, t, n):
    fr = open(npt, "w")
    for i in range(n):
        if t[i]["score"] >= 50:
            fr.write(str(i + 1) + ";" + t[i]["nom"] + ";" + str(t[i]["score"]) + "\n")
    fr.close()


def afficher(npt):
    fr = open(npt, "r")
    ch = fr.readline()
    while ch != "":
        print(ch, end="")
        ch = fr.readline()
    fr.close()


# Programme principal
t = array([dict()] * 20)
n = saisir(3, 20, "n = ")
npd = "candidats.dat"
remplir_C(npd, n)
n = remplir_T(npd, t)
trier_T(t, n)
npt = "resultat.txt"
creer_Res(npt, t, n)
afficher(npt)
