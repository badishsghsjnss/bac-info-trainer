"""Teste les requêtes du corrigé sur une base SQLite de test (syntaxe MySQL adaptée seulement pour CURDATE)."""
import sqlite3
db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE Categorie (idCat CHAR(3) PRIMARY KEY, libCat VARCHAR(30) UNIQUE NOT NULL);
CREATE TABLE Livre (idLiv CHAR(4) PRIMARY KEY, titre VARCHAR(60) NOT NULL, annee INT CHECK (annee > 1900),
                    idCat CHAR(3) REFERENCES Categorie(idCat));
CREATE TABLE Adherent (idAd CHAR(4) PRIMARY KEY, nomAd VARCHAR(30), prenomAd VARCHAR(30), villeAd VARCHAR(30), telAd CHAR(8) UNIQUE);
CREATE TABLE Emprunt (idAd CHAR(4) REFERENCES Adherent(idAd), idLiv CHAR(4) REFERENCES Livre(idLiv),
                      dateEmp DATE, dateRet DATE, PRIMARY KEY (idAd, idLiv, dateEmp));
INSERT INTO Categorie VALUES ('C01','Roman'),('C02','Sciences'),('C03','Poésie');
INSERT INTO Livre VALUES ('L001','Le Pain nu',1980,'C01'),('L002','Algorithmique facile',2016,'C02'),
 ('L003','Les Chants de la vie',2018,'C03'),('L004','Sous le jasmin',2019,'C01'),('L005','Bases de données',2021,'C02'),
 ('L006','Le Café des sept ponts',2015,'C01'),('L007','Physique pour tous',2020,'C02');
INSERT INTO Adherent VALUES ('A001','Ben Salah','Amira','Sfax','20111222'),('A002','Bouzid','Karim','Sfax','20333444'),
 ('A003','Trabelsi','Ines','Tunis','50555666'),('A004','Belhaj','Youssef','Sousse','90777888'),('A005','Bahri','Salma','Sfax','98111000');
INSERT INTO Emprunt VALUES ('A001','L001','2026-10-02','2026-10-16'),('A001','L004','2026-11-03',NULL),
 ('A002','L002','2026-10-10','2026-10-20'),('A003','L007','2026-11-20',NULL),('A003','L001','2026-09-01','2026-09-15'),
 ('A001','L001','2026-11-25',NULL),('A004','L006','2026-11-28',NULL);
""")
Q = {
"a": "SELECT idLiv, titre, annee FROM Livre WHERE annee BETWEEN 2015 AND 2020 ORDER BY annee",
"b": "SELECT idAd, nomAd, prenomAd FROM Adherent WHERE villeAd = 'Sfax' AND nomAd LIKE 'B%'",
"c": "SELECT titre, annee FROM Livre L, Categorie C WHERE L.idCat = C.idCat AND libCat = 'Roman'",
"d": "SELECT A.idAd, nomAd, COUNT(*) FROM Adherent A, Emprunt E WHERE A.idAd = E.idAd GROUP BY A.idAd, nomAd",
"e": "SELECT idLiv, titre FROM Livre WHERE idLiv NOT IN (SELECT idLiv FROM Emprunt)",
"f": "UPDATE Emprunt SET dateRet = date('now') WHERE idAd = 'A003' AND idLiv = 'L007' AND dateEmp = '2026-11-20'",
}
for k, q in Q.items():
    cur = db.execute(q)
    print(k, cur.fetchall() if q.startswith("SELECT") else f"{cur.rowcount} ligne(s) modifiée(s)")
print("A003/L007 après f :", db.execute("SELECT dateRet FROM Emprunt WHERE idAd='A003' AND idLiv='L007'").fetchall())
# Requêtes de la question 2 (rôles)
for q in ["DELETE FROM Emprunt WHERE dateRet IS NOT NULL",
          "SELECT COUNT(*) FROM Livre WHERE idCat = 'C02'"]:
    cur = db.execute(q); print(q[:30], cur.fetchall() if q.startswith("SELECT") else cur.rowcount)
