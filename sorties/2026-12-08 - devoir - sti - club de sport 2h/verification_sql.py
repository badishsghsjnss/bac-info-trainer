"""Base de test SQLite du devoir STI ; YEAR() de MySQL remplacé par strftime pour SQLite."""
import sqlite3
db = sqlite3.connect(":memory:"); db.execute("PRAGMA foreign_keys = ON")
db.executescript("""
CREATE TABLE Discipline (codeDis CHAR(3) PRIMARY KEY, libDis VARCHAR(30) UNIQUE NOT NULL, tarif DECIMAL(6,2) CHECK (tarif > 0));
CREATE TABLE Coach (idCoach CHAR(4) PRIMARY KEY, nomCoach VARCHAR(40), telCoach CHAR(8) UNIQUE, codeDis CHAR(3) REFERENCES Discipline(codeDis));
CREATE TABLE Membre (idMem CHAR(5) PRIMARY KEY, nomMem VARCHAR(30), prenomMem VARCHAR(30), dateNais DATE, ville VARCHAR(30));
CREATE TABLE Abonnement (idMem CHAR(5) REFERENCES Membre(idMem), codeDis CHAR(3) REFERENCES Discipline(codeDis),
   dateDeb DATE, nbMois INT CHECK (nbMois BETWEEN 1 AND 12), PRIMARY KEY (idMem, codeDis, dateDeb));
CREATE TABLE Seance (idSea INTEGER PRIMARY KEY AUTOINCREMENT, dateSea DATE, heureDeb TIME, salle VARCHAR(10), idCoach CHAR(4) REFERENCES Coach(idCoach));
-- question 3) a. (corrigé)
CREATE TABLE Presence (
  idMem CHAR(5),
  idSea INT,
  PRIMARY KEY (idMem, idSea),
  FOREIGN KEY (idMem) REFERENCES Membre(idMem),
  FOREIGN KEY (idSea) REFERENCES Seance(idSea)
);
INSERT INTO Discipline VALUES ('D01','Fitness',45),('D02','Natation',70),('D03','Karaté',55),('D04','Yoga',40),('D05','Boxe',85);
INSERT INTO Coach VALUES ('C001','Kamel Jaziri','22100200','D01'),('C002','Rim Ayari','22300400','D02'),('C003','Sami Gharbi','22500600','D03');
INSERT INTO Membre VALUES ('M0001','Mansour','Lina','2008-03-14','Sousse'),('M0002','Hamdi','Omar','2007-11-02','Sousse'),
 ('M0003','Zouari','Nour','2008-07-21','Monastir'),('M0004','Khelifi','Aziz','2008-01-30','Sousse'),('M0005','Ben Amor','Sara','2006-05-09','Sousse');
INSERT INTO Abonnement VALUES ('M0001','D01','2026-01-05',6),('M0001','D02','2026-02-01',3),('M0002','D01','2025-09-01',12),
 ('M0003','D03','2026-03-10',6),('M0002','D02','2026-01-15',1),('M0001','D01','2026-07-05',1);
INSERT INTO Seance (dateSea, heureDeb, salle, idCoach) VALUES ('2026-11-02','18:00','S1','C001'),('2026-11-03','17:00','Piscine','C002'),
 ('2026-11-04','18:00','S1','C001'),('2026-11-05','19:00','S2','C003');
INSERT INTO Presence VALUES ('M0001',1),('M0002',1),('M0003',1),('M0001',2),('M0002',2),('M0003',4),('M0001',3),('M0002',3),('M0004',3);
""")
def show(t, q):
    cur = db.execute(q); print(t, cur.fetchall() if q.lstrip().upper().startswith("SELECT") else f"{cur.rowcount} ligne(s)")
print("== Exercice 2")
show("Q1", "SELECT libDis, COUNT(*) FROM Discipline D, Abonnement A WHERE D.codeDis = A.codeDis GROUP BY libDis")
show("Q2", "SELECT idMem FROM Abonnement WHERE nbMois >= 6 AND strftime('%Y', dateDeb) = '2026'")
print("== Exercice 3")
show("b", "SELECT codeDis, libDis, tarif FROM Discipline WHERE tarif BETWEEN 40 AND 80 ORDER BY tarif DESC")
show("c", "SELECT idMem, nomMem, prenomMem FROM Membre WHERE strftime('%Y', dateNais) = '2008' AND ville = 'Sousse'")
show("d", "SELECT dateSea, heureDeb, salle FROM Seance S, Coach C WHERE S.idCoach = C.idCoach AND nomCoach = 'Kamel Jaziri'")
show("f", "SELECT S.idSea, dateSea, COUNT(*) FROM Seance S, Presence P WHERE S.idSea = P.idSea GROUP BY S.idSea, dateSea HAVING COUNT(*) >= 3")
show("g", "SELECT idMem, nomMem, prenomMem FROM Membre WHERE idMem NOT IN (SELECT idMem FROM Abonnement)")
show("h", "SELECT libDis, tarif FROM Discipline WHERE tarif = (SELECT MAX(tarif) FROM Discipline)")
show("e", "UPDATE Discipline SET tarif = tarif * 1.1 WHERE libDis = 'Natation'")
show("e après", "SELECT libDis, tarif FROM Discipline WHERE libDis = 'Natation'")
try:
    db.execute("INSERT INTO Presence VALUES ('M0001',1)")
except sqlite3.IntegrityError as e: print("doublon Presence refusé :", e)
