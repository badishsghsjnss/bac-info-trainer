# Corrigé testé du devoir de contrôle 1 (fichiers, tri, récursivité) : python3 corrige_devoir1.py
from pickle import load, dump
from numpy import array

# Exercice 1
def inverse(ch):
    if len(ch) <= 1:
        return ch
    else:
        return inverse(ch[1:len(ch)]) + ch[0]

def somme_chiffres(n):
    if n < 10:
        return n
    else:
        return n % 10 + somme_chiffres(n // 10)

# Exercice 2
def tri_selection_rec(t, d, n):
    if d < n - 1:
        ind = d
        for j in range(d + 1, n):
            if t[j] < t[ind]:
                ind = j
        if ind != d:
            aux = t[ind]
            t[ind] = t[d]
            t[d] = aux
        tri_selection_rec(t, d + 1, n)

# Problème
def valide_nom(ch):
    ok = ch != ""
    i = 0
    while ok and i < len(ch):
        ok = "A" <= ch[i].upper() <= "Z"
        i = i + 1
    return ok

def mention(note):
    if note >= 16:
        m = "TB"
    elif note >= 14:
        m = "B"
    elif note >= 12:
        m = "AB"
    elif note >= 10:
        m = "P"
    else:
        m = "I"
    return m

def transferer(nf_txt, nf_bin):
    ft = open(nf_txt, "r")
    fb = open(nf_bin, "wb")
    ligne = ft.readline()
    while ligne != "":
        ligne = ligne.strip("\n")
        p = ligne.find(";")
        e = dict(nom=str, note=float, mention=str)
        e["nom"] = ligne[0:p]
        e["note"] = float(ligne[p + 1:len(ligne)])
        e["mention"] = mention(e["note"])
        dump(e, fb)
        ligne = ft.readline()
    ft.close()
    fb.close()

def charger(nf_bin, t):
    fb = open(nf_bin, "rb")
    n = 0
    fin = False
    while not fin:
        try:
            t[n] = load(fb)
            n = n + 1
        except:
            fin = True
    fb.close()
    return n

def tri_insertion(t, n):
    for i in range(1, n):
        aux = t[i]
        j = i
        while j > 0 and t[j - 1]["note"] < aux["note"]:
            t[j] = t[j - 1]
            j = j - 1
        t[j] = aux

def classer(t, n, nf_res):
    f = open(nf_res, "w")
    for i in range(n):
        f.write(str(i + 1) + "-" + t[i]["nom"] + " " + str(t[i]["note"]) + " " + t[i]["mention"] + "\n")
    f.close()

if __name__ == "__main__":
    print(inverse("bac"), somme_chiffres(4075))
    t = [5, 2, 8, 1, 9, 3]; tri_selection_rec(t, 0, 6); print(t)
    print(valide_nom("Amine"), valide_nom("Am1ne"), valide_nom(""))
    open("notes.txt", "w").write("Amine;12.5\nSara;17.0\nYoussef;9.75\nLina;14.0\n")
    transferer("notes.txt", "eleves.dat")
    T = array([dict()] * 50)
    n = charger("eleves.dat", T)
    tri_insertion(T, n); classer(T, n, "classement.txt")
    print(n); print(open("classement.txt").read())
    # trace selection
    t=[5,2,8,1,9,3]; n=6
    for i in range(n-1):
        ind=i
        for j in range(i+1,n):
            if t[j]<t[ind]: ind=j
        t[i],t[ind]=t[ind],t[i]; print(i,t)
    # insertion trace with shifts
    t=[5,2,8,1,9,3]; dec=0
    for i in range(1,6):
        aux=t[i]; j=i
        while j>0 and t[j-1]>aux: t[j]=t[j-1]; j-=1; dec+=1
        t[j]=aux; print(i,t)
    print("decalages",dec)
