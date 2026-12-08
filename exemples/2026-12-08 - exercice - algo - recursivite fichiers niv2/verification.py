"""Vérification du corrigé : traduction directe des algorithmes en Python."""
import pickle, os
calls = []
def inconnue(n, b):
    calls.append((n, b))
    if n == 0:
        return 0
    return n % b + inconnue(n // b, b)

def harshad(n, b):
    return n % inconnue(n, b) == 0

def generer(chemin_txt, chemin_dat):
    fn = open(chemin_txt, "r"); fh = open(chemin_dat, "wb")
    ch = fn.readline()
    while ch != "":                       # Fin_fichier : chaîne vide (convention officielle)
        if ch[len(ch) - 1] == "\n":
            ch = ch[0:len(ch) - 1]
        p = ch.find(";")
        n = int(ch[0:p]); b = int(ch[p + 1:len(ch)])
        if harshad(n, b):
            e = {"nombre": n, "base": b, "quotient": n // inconnue(n, b)}
            pickle.dump(e, fh)
        ch = fn.readline()
    fn.close(); fh.close()

calls.clear(); print("Inconnue(23,2) =", inconnue(23, 2), "appels", calls)
calls.clear(); print("Inconnue(156,10) =", inconnue(156, 10), "appels", calls)
print("156 Harshad base 10 ?", harshad(156, 10), 156 // 12)
with open("Nombres.txt", "w") as f:
    f.write("156;10\n23;2\n21;2\n47;8\n60;16\n255;16\n100;10\n")
generer("Nombres.txt", "Harshad.dat")
with open("Harshad.dat", "rb") as f:
    while True:
        try: print(pickle.load(f))
        except EOFError: break
for n, b in [(47, 8), (255, 16), (60, 16), (21, 2)]:
    print(n, b, inconnue(n, b), n % inconnue(n, b))
