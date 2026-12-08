# Gestion de données — résumé Taki
> Source : 1 - Gestion de données - Cours Bases de données.pdf (Taki Academy)

*Page de garde : « STI — Bac Sciences de l'informatique — Résumé : Cours Bases de données — TakiAcademy ». Document imprimé de 30 pages (la page 30 est la couverture arrière).*

# Les concepts fondamentaux d'une base de données relationnelle

## I. Bases de données : notions de base

### 1. Définition d'une base de données

Une base de données est une collection de données structurées relatives à un ou plusieurs domaines du monde réel. Elle est persistante, structurée, non redondante et exhaustive.

| En français | En anglais | En arabe |
|---|---|---|
| Base de données (BD) | Database (DB) | قاعدة بيانات |

### 2. Intérêts de l'utilisation d'une base de données
- ➢ Centralisation
- ➢ Intégrité des données
- ➢ Partage de données
- ➢ Indépendance entre données et programmes
- ➢ Intégration des liaisons entre données

### 3. Les modèles de bases de données
- **Modèle hiérarchique :** organise les données dans une structure arborescente, où chaque enregistrement dispose d'un seul parent.
- **Modèle réseau :** est une extension du modèle hiérarchique qui autorise des relations plusieurs-à-plusieurs entre des enregistrements liés.
- **Modèle relationnel :** consiste à présenter les objets et les liens à l'aide d'une structure appelée table.
- **Modèle orienté objet :** ce modèle définit une base de données comme une collection d'objets associés à des caractéristiques et des méthodes.

## II. Notion de Système de Gestion de Bases de Données (SGBD)

### 1. Définition d'un SGBD

Un **S**ystème de **G**estion de **B**ase de **D**onnées (**SGBD**) est un logiciel qui permet de décrire, modifier, interroger et administrer les données d'une base de données.

| En français | En anglais | En arabe |
|---|---|---|
| Système de Gestion de Base de Données | Database Management System | نظام التصرف في قواعد البيانات |

### 2. Les fonctions d'un SGBD
- ➢ **La définition des données**
- ➢ **La manipulation des données**
- ➢ **L'intégrité des données**
- ➢ **La gestion des accès concurrents**
- ➢ **La confidentialité**

## III. Structure d'une base de données relationnelle

### 1. Notion de table (table, entité, sujet, relation)

Les données d'une **BD** sont réparties sur un ensemble de tables. Une table est un ensemble de données relatives à un même sujet (ou entité) et structurées sous forme de tableau.

**Exemple : Structure de la table Personne** *(flèches « Colonnes » vers les en-têtes et « Lignes » vers les lignes)*

| NCIN | Nom | Prenom | DateNaiss |
|---|---|---|---|
| 05584123 | Tounsi | Ahmed | 12/01/2005 |
| 02774412 | Ouni | Wided | 23/05/1988 |
| 05893320 | Selmi | Fahmi | 08/07/2008 |

### 2. Notion de colonne (colonne, champ, attribut, propriété)

Dans une table, une colonne correspond à une propriété élémentaire de l'objet décrit par cette table. Une colonne est décrite par un nom, un type de données, une taille, une valeur par défaut, un indicateur de présence obligatoire et une règle indiquant les valeurs autorisées.

### 3. Notion de ligne (ligne, enregistrement, occurrence, n-uplet)

Une ligne correspond à une occurrence du sujet représenté par la table. (Exemple : la table personne contient 3 lignes correspondant chacune à une personne).

### 4. Notion de clé primaire

La clé primaire d'une table est une colonne ou un groupe de colonnes permettant d'identifier de façon unique chaque ligne de la table. La connaissance de la valeur de la clé primaire permet de connaître sans ambiguïté les valeurs des autres colonnes de la table.

### 5. Notion de clé étrangère

Les différents sujets de chaque domaine sont généralement inter-reliés par des liens (association). Les liens entre les sujets doivent se retrouver dans la base de données.

**Exemple :** Soient les deux tables suivantes : Client et Commande

Table client — **Table mère**

| CodeClient | Nom | Prenom | Telephone |
|---|---|---|---|
| CL01 | Toumi | Zied | 22111222 |
| CL02 | Beji | Amine | 55333555 |
| CL03 | Korbi | Salwa | 98444000 |

Table commande — **Table fille** *(une flèche relie la colonne CodeClient # à la colonne CodeClient de la table client)*

| NumComm | DateComm | CodeClient # |
|---|---|---|
| 100 | 20-06-2023 | CL01 |
| 101 | 27-06-2023 | CL02 |
| 102 | 04-07-2023 | CL01 |

- ➢ Un lien entre deux tables A et B est représenté par l'ajout dans la table B d'une nouvelle colonne correspondante à la clé primaire de la table A. Cette nouvelle colonne est appelée **Clé étrangère**.
- ➢ Le lien entre deux tables est orienté de la table fille vers la table mère. On dit que la table fille se réfère à la table mère.

### 6. Les types de liens

#### a) Liaison de type un à un [1 : 1]

Une association de type **un-à-un** détermine que pour chaque enregistrement d'une table, il ne peut y avoir que zéro ou un enregistrement d'une autre table qui lui soit lié.

*Exemple :*
- Un directeur **dirige** un seul lycée
- Un lycée **est dirigé** par un seul directeur

*Schéma : table DIRECTEUR (<u>NumDir</u>, NomDir, PrenDir, TelDir) reliée par un lien 1 — 1 à la table LYCEE (<u>CodeLycee</u>, NomLycee, Adresse, NumDir#).*

#### b) Liaison de type un à plusieurs : [1 : ∞]

Une association de type **un à plusieurs** détermine que pour chaque enregistrement d'une table, il peut y avoir plusieurs enregistrements d'une autre table qui lui sont liés.

*Exemple :*
- Un élève **est inscrit** dans un seul lycée
- Un lycée **contient** plusieurs élèves

*Schéma : table LYCEE (<u>CodeLycee</u>, NomLycee, AdrLycee, TelLycee) reliée (côté 1) à la table ELEVE (<u>NumEleve</u>, NomEleve, AdrEleve, CodeLycee#) (côté ∞).*

#### c) Liaison de type plusieurs à plusieurs : [∞ : ∞]

Une association de type **plusieurs à plusieurs** détermine que chaque enregistrement d'une table **A** peut être associé à plusieurs enregistrements d'une table **B** et qu'un enregistrement de la table **B** peut être associé à plusieurs enregistrements de la table **A**.

*Exemple1 :*
- Un élève **peut emprunter** plusieurs livres
- Une livre (coquille ? un livre) **est emprunté par** plusieurs élèves

*Exemple2 :*
- Un client **peut louer** plusieurs voitures
- Une voiture **est louée par** plusieurs clients

La liaison de type plusieurs à plusieurs donne naissance à une troisième table qui reçoit les clés primaires des deux tables liées.

*Schéma : CLIENT (<u>CodeClient</u>, NomClient, AdrClient, TelClient) —1…∞— LOUER (<u>CodeClient#</u>, <u>ImmatVoiture#</u>, <u>DateLocation</u>, DateRetour) —∞…1— VOITURE (<u>ImmatVoiture</u>, Marque, Modele, Puissance).*

### 7. Notion de contrainte d'intégrité

Les contraintes d'intégrité sont des règles appliquées aux données (colonnes, tables) de la base de données afin de garantir leur cohérence, leur pertinence et leur validité.

On distingue trois types de contraintes :
- ❖ ***Les contraintes de domaines*** : s'assurer de la validité des données des colonnes (exemple : la note d'un élève doit être comprise entre 0 et 20).
- ❖ ***Les contraintes d'intégrité de tables*** : s'assurer de l'unicité des lignes des tables (chaque table possède une clé primaire).
- ❖ ***Les contraintes d'intégrité référentielles*** : s'assurer que les valeurs introduites dans une colonne (clé étrangère) figurent dans une autre colonne en tant que clé primaire. Elle est représentée sous forme de lien entre tables.

### 8. Représentation de la structure d'une base de données

La représentation de la structure d'une base de données est appelée Modèle ou Schéma d'une base de données. Elle peut être sous forme textuelle ou graphique.

➢ ***Représentation textuelle***
Consiste à décrire les tables, les colonnes et les liens entre les tables en utilisant du texte.

**Exemple :**
- **Etablissement** (<u>CodeEtab</u>, NomEtab, AdresseEtab, TelEtab)
- **Eleve** (<u>NumElev</u>, NomElev, PrenomElev, DnaissElev, CodeEtab#)

➢ ***Représentation graphique***
Consiste à décrire les tables, les colonnes et les liens entre les tables en utilisant des symboles graphiques.

*Exemple : table Etablissement (<u>CodeEtab</u>, NomEtab, AdresseEtab, TelEtab) reliée (côté 1) à la table Eleve (<u>NumElev</u>, NomElev, PrenElev, DnaissElev, CodeEtab #) (côté ∞).*

# Création et modification de la structure d'une BD relationnelle

**Objectifs :**
- Exploiter des outils logiciels pour créer et mettre à jour la structure d'une BD ;
- Découvrir les commandes SQL pour la création et la modification de la structure d'une BD.

## IV. Introduction

Il existe deux modes pour créer les éléments d'une base de données :
- Le mode assisté en utilisant l'interface graphique du SGBD
- Le mode commande en utilisant le langage SQL

## V. Création d'une base de données en mode commande

### 1. Présentation

Le mode commande consiste à créer les différentes structures de la base de données à l'aide de commandes du langage SQL (Structured Query Language) ; c'est un langage informatique normalisé servant à exploiter des bases de données relationnelles. Ce langage est composé de trois familles de commandes :

a) **Le langage de définition de données (LDD)** : permet de créer, modifier et supprimer les structures de la base de données :
- ➢ Création de tables : `CREATE TABLE`
- ➢ Modification de tables : `ALTER TABLE`
- ➢ Suppression de tables : `DROP TABLE`

b) **Le langage de manipulation de données (LMD)** : permet de manipuler le contenu de la BD :
- ➢ Insertion de lignes : `INSERT`
- ➢ Modification de lignes : `UPDATE`
- ➢ Suppression de lignes : `DELETE`
- ➢ Consultation de lignes : `SELECT`

c) **Le langage de contrôle de données (LCD)** : permet de contrôler l'utilisation de la base de données (sécurité de la base, intégrité des données, …).

### 2. Création d'une nouvelle base de données

La commande SQL permettant de créer une nouvelle base de données est :

```sql
CREATE DATABASE Nom_base ;
```

### 3. Création d'une nouvelle table

La commande SQL permettant de créer une nouvelle table est :

```sql
CREATE TABLE Nom_table (
colonne1 type [contrainte],
colonne2 type [contrainte], …
[[CONSTRAINT] [nom_contrainte] [contrainte]], …) ;
```

#### a) Les types de données :

| Type | Description |
|---|---|
| INT ou INT(n) | Un nombre entier de 4 octets compris entre -2 147 483 648 et 2 147 483 647. Pour les entiers positifs de 0 à 4 294 967 295 |
| DECIMAL (M, D) | Un nombre réel dont M correspond au nombre total de chiffres et D correspond au nombre de chiffres après la virgule. |
| CHAR | Une chaîne de caractères de longueur fixe (1 par défaut) |
| VARCHAR | Une chaîne de caractères de longueur variable dont la longueur maximale est fixée. |
| TEXT | Une chaîne de caractères de longueur variable |
| DATE | Date (exemple 2023-09-10) |
| TIME | Heure (exemple 12:05:54) |
| DATETIME | Date et Heure (exemple : 2023-09-15 12:20:33) |

#### b) Les contraintes d'intégrité :

Les contraintes sont les règles qui peuvent être appliquées au niveau des colonnes ou au niveau de la table. On peut citer :
- NOT NULL
- DEFAULT
- CHECK
- PRIMARY KEY
- UNIQUE
- FOREIGN KEY
- REFERENCES
- ON UPDATE CASCADE
- ON DELETE CASCADE

➢ **Les contraintes sur une colonne :**

Permet de définir une contrainte d'intégrité sur une seule colonne.

- **[NOT] NULL** : l'option NULL signifie que la colonne n'est pas obligatoire, l'option NOT NULL veut dire que la colonne est obligatoire.
  ```sql
  TelClient VARCHAR(8) NOT NULL
  ```
- **DEFAULT** : permet d'attribuer une valeur par défaut à cette colonne.
  ```sql
  QteComm INT(2) DEFAULT 1
  ```
- **UNIQUE** : empêche que deux enregistrements aient des valeurs identiques dans une colonne.
  ```sql
  TelClient VARCHAR(8) UNIQUE
  ```
- **PRIMARY KEY** : spécifie que la colonne est utilisée comme clé primaire.
  ```sql
  CodeArticle VARCHAR(10) PRIMARY KEY
  ```
- **CHECK(condition)** : active une condition permettant de vérifier la valeur saisie dans un enregistrement.
  ```sql
  Prix DECIMAL(12, 3) CHECK(Prix>0)
  ```
- **REFERENCES Nom_table [(Nom_colonne)] [ON UPDATE CASCADE] [ON DELETE CASCADE]** : définit une contrainte d'intégrité référentielle.
  ```sql
  CodeLivreEmp VARCHAR(10) REFERENCES Livre(CodeLivre)
  ON UPDATE CASCADE ON DELETE CASCADE
  ```
  - ✓ **ON UPDATE CASCADE** : maintient l'intégrité référentielle en modifiant automatiquement les valeurs d'une clé étrangère dépendant des valeurs d'une clé primaire modifiée.
  - ✓ **ON DELETE CASCADE** : maintient l'intégrité référentielle en supprimant automatiquement les valeurs d'une clé étrangère dépendant des valeurs d'une clé primaire supprimée.

➢ **Les contraintes sur une table :**

Permet de définir une contrainte d'intégrité au niveau de la table. Elle doit être utilisée lorsque la contrainte ne s'applique pas à une seule colonne. La syntaxe est la suivante :

```sql
[CONSTRAINT Nom_contrainte]
PRIMARY KEY (colonne1, colonne2, …)
FOREIGN KEY (colonne1, colonne2, …) REFERENCES
        nom_table [(colonne1, colonne2, …)][ON UPDATE CASCADE]
        [ON DELETE CASCADE]
CHECK (condition)
UNIQUE (colonne1, colonne2, …)
```

- **CONSTRAINT Nom_contrainte** : sert à attribuer un nom à la contrainte, elle est optionnelle.
- **PRIMARY KEY (Nom_colonne1, [Nom_colonne2, …])** : spécifie que les colonnes sont utilisées comme clé primaire.
  ```sql
  CONSTRAINT p1 PRIMARY KEY(CodeLivre, NumAbonne, DateEmprunt)
  ```
- **FOREIGN KEY** : définit une contrainte d'intégrité référentielle relative à plusieurs colonnes. Le nom de la table précisé après REFERENCES est celui de la table mère, les noms des colonnes sont ceux des colonnes vers lesquelles on se réfère.
  ```sql
  CONSTRAINT ke1 FOREIGN KEY(CodeLivre) REFERENCES Livre(CodeLivre) ON
  UPDATE CASCADE ON DELETE CASCADE
  ```
- **CHECK (condition)** : mot clé associé à une condition qui doit être vérifiée pour chaque valeur insérée, elle peut concerner ici plus qu'une colonne.
  ```sql
  CREATE TABLE Employe(IdEmp INT PRIMARY KEY, NomEmp VARCHAR(100) NOT
  NULL, Age INT(2), Salaire DECIMAL(18,3), CONSTRAINT ck1 CHECK(Age>18 AND
  Salaire >1000));
  ```
- **UNIQUE (colonne1, colonne2, …)** : on peut appliquer la contrainte UNIQUE sur un groupe de colonnes.
  ```sql
  CREATE TABLE Employe(IdEmp INT PRIMARY KEY, NomEmp VARCHAR(100) NOT
  NULL, Tel VARCHAR(8) , Email VARCHAR(50), CONSTRAINT uc1 UNIQUE(Tel,
  Email)) ;
  ```

## VI. Modifier la structure d'une table en mode commande

### 1) Modifier la structure d'une table

La forme générale de cette commande est la suivante :

```sql
ALTER TABLE nom_table
        ADD [COLUMN] nom_colonne type [contrainte]
        DROP [COLUMN] nom_colonne
        ALTER nom_colonne type
        MODIFY nom_colonne type
        RENAME [COLUMN] nom1 TO nom2
        CHANGE [COLUMN] ancien_nom nouveau_nom type_données
        ADD CONSTRAINT [nom_contrainte] contrainte
        DROP CONSTRAINT nom_contrainte
        ENABLE / DISABLE CONSTRAINT nom_contrainte
```

- **ADD [COLUMN]** : permet de rajouter des nouvelles colonnes à la table.
  ```sql
  -- Exemple1 :
  ALTER TABLE Client ADD COLUMN EmailClient VARCHAR(50) NOT NULL;
  -- Exemple2 :
  ALTER TABLE Client ADD (DateNaiss DATE, ChiffreAffaire DECIMAL(9,3)) ;
  ```
- **DROP [COLUMN]** : permet de supprimer une colonne de la table.
  ```sql
  ALTER TABLE Client DROP EmailClient ;
  ```
- **ALTER nom_colonne type** : permet de modifier le type d'une colonne.
  ```sql
  ALTER TABLE Client ALTER EmailClient VARCHAR(200) ;
  ```
  Remarque : on peut remplacer le mot ALTER par MODIFY
  ```sql
  ALTER TABLE Client MODIFY TelClient INT(8) ;
  ```
- **RENAME [COLUMN] nom1 TO nom2** : permet de modifier le nom d'une colonne.
  ```sql
  ALTER TABLE Client RENAME TelClient TO TelephoneClient ;
  ```
  Remarque : on peut remplacer le mot RENAME par CHANGE
  ```sql
  ALTER TABLE Client CHANGE TelClient TelephoneClient INT(8) ;
  ```
- **ADD CONSTRAINT [nom_contrainte] contrainte** : permet de rajouter une nouvelle contrainte à la table.
  ```sql
  -- Exemple1 : contrainte de clé primaire
  ALTER TABLE Client ADD CONSTRAINT PK1 PRIMARY KEY(CodeClient) ;
  -- Exemple2 : contrainte de clé primaire
  ALTER TABLE Emprunt ADD CONSTRAINT PK1 PRIMARY KEY(CodeLivre,
  NumAbonne, DateEmprunt) ;
  -- Exemple3 : contrainte de clé étrangère
  ALTER TABLE Emprunt ADD CONSTRAINT FK1 FOREIGN KEY(CodeLivre)
  REFERENCES Livre(CodeLivre);
  -- Exemple4 : contrainte de domaine
  ALTER TABLE Personne ADD CONSTRAINT C1 CHECK(Age >18);
  -- Exemple5 : contrainte d'unicité
  ALTER TABLE Client ADD CONSTRAINT U1 UNIQUE(TelClient) ;
  ```

  **Remarques :**
  - Pour ajouter la contrainte NOT NULL, on utilise la syntaxe suivante :
    ```sql
    ALTER TABLE nom_table MODIFY nom_colonne Type NOT NULL ;
    -- Exemple :
    ALTER TABLE Client MODIFY AdrClient VARCHAR(100) NOT NULL ;
    ```
  - Pour ajouter la contrainte DEFAULT, on peut utiliser l'une des syntaxes suivantes :
    ```sql
    ALTER TABLE nom_table MODIFY nom_colonne Type DEFAULT valeur_par_defaut ;
    -- Exemple :
    ALTER TABLE Article MODIFY QteStock INT DEFAULT 0 ;

    ALTER TABLE nom_table ALTER COLUMN nom_colonne SET DEFAULT valeur_par_defaut ;
    -- Exemple :
    ALTER TABLE Article ALTER QteStock SET DEFAULT 0 ;
    ```
- **DROP CONSTRAINT nom_contrainte** : permet de supprimer une contrainte d'intégrité de la table.
  ```sql
  -- Exemple1 :
  ALTER TABLE Client DROP CONSTRAINT PK1 ;
  -- Exemple2 :
  ALTER TABLE Client DROP PRIMARY KEY;
  -- Exemple3 :
  ALTER TABLE Client DROP FOREIGN KEY FK1;
  ```
- **ENABLE / DISABLE CONSTRAINT nom_contrainte** : permet de réactiver ou désactiver une contrainte d'intégrité de la table.
  ```sql
  -- Exemple1 :
  ALTER TABLE Client DISABLE CONSTRAINT PK1 ;
  -- Exemple2 :
  ALTER TABLE Client ENABLE CONSTRAINT PK1 ;
  -- Exemple3 :
  ALTER TABLE Client DISABLE PRIMARY KEY ;
  ```

### 2) Renommer une table
```sql
ALTER TABLE nom_table RENAME TO nouveau_nom ;
-- Exemple :
ALTER TABLE details_commande RENAME TO details ;
```

### 3) Supprimer une table
```sql
DROP TABLE nom_table ;
-- Exemple :
DROP TABLE Emprunts ;
```

### 4) Supprimer une base de données
```sql
DROP DATABASE nom_base ;
-- Exemple :
DROP DATABASE gestion_emprunts ;
```

# Manipulation d'une base de données

**Objectifs :**
- Insertion de nouvelles lignes dans une table (INSERT)
- Modification de lignes d'une table (UPDATE)
- Suppression de lignes d'une table (DELETE)
- Consulter, rechercher des lignes dans une ou plusieurs tables (SELECT)

**Application :**
Soit la représentation textuelle de la base de données "**GestionCommandes**" :
- **Client** (<u>CodeClient</u>, NomClient, PrenomClient, VilleClient, Telclient, EmailClient, CAEncours, CumulCA)
- **Article** (<u>CodeArticle</u>, DesArticle, PrixUnit, QteStock)
- **Commande** (<u>NumComm</u>, DateComm, CodeClient#)
- **Details** (<u>NumLigne, NumComm#</u>, QteComm, CodeArticle#)

**Description des colonnes**

| Nom colonne | Type | Nom colonne | Type |
|---|---|---|---|
| CodeClient | Chaîne de taille 5 | CodeArticle | Chaîne de taille 5 |
| NomClient (*) | Chaîne de taille 30 | DesArticle (*) | Chaîne de taille 50 |
| PrenomClient | Chaîne de taille 30 | PrixUnit (*) (2) | Décimale (8,3) |
| VilleClient (*) | Chaîne de taille 30 | QteStock (2) | Entier de 5 chiffres |
| TelClient | Chaîne de taille 8 | NumComm | Chaîne de taille 10 |
| EmailClient | Chaîne de taille 50 | DateComm (*) | Date |
| CAEncours (1) | Décimale (12,3) | NumLigne | Entier de 2 chiffres |
| CumulCA (1) | Décimale (12,3) | QteComm (2) | Entier de 5 chiffres |

***(\*) : Champ obligatoire***
***(1) : Doit être >= 0***
***(2) : Doit être > 0***

Ci-dessous un extrait du contenu des tables de la base de données :

**Table Client**

| Code Client | Nom Client | Prenom Client | Ville Client | Tel Client | Email Client | CA Encours | Cumul CA |
|---|---|---|---|---|---|---|---|
| CL001 | Tounsi | Amine | Tunis | 70111222 | ahmed@gmail.com | 0.000 | 0.000 |
| CL002 | Mokni | Samia | Mahdia | 73500400 | samia@yahoo.fr | 1 000.000 | 15 000.000 |
| CL003 | Turki | Tarek | Sfax | 74300222 | tarek@live.fr | 5 000.000 | 10 000.000 |

**Table Article**

| Code Article | Des Article | Prix Unit | Qte Stock |
|---|---|---|---|
| AR001 | Stylo BIC Noir | 0.800 | 1 000 |
| AR002 | Cahier 48 Pages | 3.520 | 250 |
| AR003 | Cahier 200P Spirale | 13.250 | 120 |

**Table Commande**

| Num Comm | Date Comm | Code Client |
|---|---|---|
| 1002023 | 12/10/2023 | CL001 |
| 1012023 | 14/10/2023 | CL002 |
| 1022023 | 17/10/2023 | CL003 |

**Table Details**

| NumLigne | NumComm | CodeArticle | QteComm |
|---|---|---|---|
| 1 | 1002023 | AR001 | 50 |
| 2 | 1002023 | AR002 | 10 |
| 3 | 1002023 | AR003 | 5 |
| 1 | 1012023 | AR002 | 15 |
| 2 | 1012023 | AR003 | 2 |
| 1 | 1022023 | AR001 | 10 |

## I. Mise à jour de données

### 1. Insertion de lignes

La commande SQL permettant d'insérer une ligne est la suivante :

```sql
INSERT INTO nom_table [(liste_nom_colonnes)] VALUES (liste_valeurs)
```

- L'ordre des valeurs fournies par le paramètre « **liste_valeurs** » doit être le même que celui des colonnes données pour « **liste_nom_colonnes** ».
- Les conditions suivantes doivent être respectées :
  - Les types de données pour « **liste_valeurs** » doivent être compatibles avec ceux des colonnes de la table ;
  - Unicité des lignes (contrainte de clé primaire) ;
  - Caractère obligatoire associé à une colonne (clause NOT NULL) ;
  - Contrainte d'intégrité référentielle (FOREIGN KEY : clé étrangère) ;
  - Vérification des conditions de validité (clause CHECK).
  - Etc.

*Exemple 1 :*
```sql
INSERT INTO client (CodeClient, NomClient, PrenomClient, VilleClient, TelClient,
EmailClient, CAEncours, CumulCA) VALUES ('CL004', 'Charfi', 'Amin', 'Nabeul',
'72100100', 'am@gmail.com',0,0) ;
```

*Exemple 2 :*
```sql
INSERT INTO client VALUES ('CL005', 'Ouni', 'Walid', 'Zaghouane', '75100100',
'wo@gmail.com',0,0);
```

*Exemple 3 :*
```sql
INSERT INTO client (NomClient, PrenomClient, CodeClient, EmailClient, TelClient,
VilleClient, CumulCA, CAEncours) VALUES ('Hamila', 'Chaker', 'CL006', NULL, NULL, 'Ben
arous', 0, 100);
```

*Exemple 4 :*
```sql
INSERT INTO client (CodeClient, NomClient, VilleClient)
VALUES ('CL007', 'Chatti', 'Kairouan');
```
*Les colonnes absentes ne sont soumises à aucune contrainte, ils vont recevoir une NULL au moment de l'insertion.*

*Exemple 5 :*
```sql
INSERT INTO client (CodeClient, NomClient, PrenomClient, VilleClient)
VALUES ('CL005','Gazzeh', 'Rafik', 'Gabes');
```
*Cette commande n'est pas exécutée : violation de la contrainte de clé primaire, le client ayant le code 'CL005' est déjà existant dans la table.*

*Exemple 6 :*
```sql
INSERT INTO client (CodeClient, NomClient) VALUES ('CL008', 'Safi');
```
*Cette commande n'est pas exécutée : violation de la contrainte **NOT NULL** pour la colonne **VilleClient**.*

*Exemple 7 :*
```sql
INSERT INTO Commande (NumComm, DateComm, CodeClient)
VALUES ('1032023', '18/10/2023', 'CL011');
```
*Cette commande n'est pas exécutée : violation de la contrainte FOREIGN KEY. Le client ayant le code 'CL011' n'existe pas dans la table client.*

*Exemple 8 :*
```sql
INSERT INTO Article VALUES ('AR004', 'Marqueur Tableau Bleu', 0, 5);
```
*Cette commande n'est pas exécutée : violation de la contrainte de valeur CHECK. Le prix unitaire doit être >0.*

*Exemple 9 :*
```sql
INSERT INTO client VALUES
('CL008', 'Safi', 'Sihem', 'Tozeur', 72100100, 'am@live.fr',0,0),
('CL009', 'Turki', 'Jouda', 'Beja', 77100100, 'tj@yahoo.fr',100,5000),
('CL010', 'Ben Fraj', 'Yosra', 'Monastir', 73100100, 'bfy@gmail.com',1500,0) ;
```

### 2. Modification de lignes

La forme générale de cette commande est la suivante :
```sql
UPDATE nom_table
SET nom_colonne1=Expression1 [, nom_colonne2=Expression2, …]
[WHERE condition] ;
```

*Exemple 1 :* Augmenter le prix unitaire de tous les articles de 10%
```sql
UPDATE Article SET PU = PU + PU*10/100 ;
```
En cas d'absence de la clause WHERE, toutes les lignes de la table seront mises à jour.
(coquille ? la colonne s'appelle PrixUnit dans la table Article, pas PU)

*Exemple 2 :* À la fin de chaque année, on remet à zéro le chiffre d'affaires en cours après l'avoir ajouté au montant du cumul des chiffres d'affaires antérieurs.
```sql
UPDATE Client SET CumulCA = CumulCA + CAEncours, CAEncours = 0;
```

*Exemple 3 :* Mettre à jour la ville du client ayant le code 'CL003' à 'Monastir'
```sql
UPDATE Client SET VilleClient = 'Monastir' WHERE CodeClient='CL003';
```

*Exemple 4 :* Mettre à jour à NULL la ville du client ayant le code 'CL006'
```sql
UPDATE client SET VilleClient = NULL WHERE CodeClient='CL006';
```
La commande n'est pas exécutée : violation de la contrainte NOT NULL de la colonne VilleClient.

*Exemple 5 :* Mettre à jour la quantité en stock du produit dont le code est 'AR001' en lui retranchant une quantité égale à 100.
```sql
UPDATE article SET QteStock = QteStock - 100 WHERE CodeArticle = 'AR001';
```
Si la quantité en stock après mise à jour est ≤ 0, la commande ne sera pas exécutée : violation de la contrainte CHECK, la quantité en stock doit être >0

### 3. La suppression de lignes

La forme générale de cette commande est la suivante :
```sql
DELETE FROM nom_table
[WHERE condition];
```

*Exemple 1 :* Supprimer les détails des commandes ayant une quantité commandée <5
```sql
DELETE FROM Details WHERE QteComm < 5 ;
```

*Exemple 2 :* Supprimer l'article ayant le code 'AR001'
```sql
DELETE FROM article WHERE CodeArticle = 'AR001';
```
Si l'article ayant le code 'AR001' existe dans la table Details, la commande ne sera pas exécutée, violation de la contrainte d'intégrité référentielle.

*Exemple 3 :* Supprimer le client dont le code est 'CL003'
```sql
DELETE FROM client WHERE CodeClient = 'CL003';
```
La suppression de ce client entraine la suppression de toutes ses commandes ainsi que les lignes associées à ces commandes si la contrainte d'intégrité ON DELETE CASCADE est vérifiée.

*Exemple 4 :* Supprimer toutes les lignes de la table Details
```sql
DELETE FROM Details;
```

## II. La recherche de données

Une recherche peut consister à effectuer :
- Une projection sur certaines colonnes d'une table ;
- Une sélection sur certaines lignes d'une table ;
- Une jointure sur deux tables ;
- Toute combinaison de projection, sélection et jointure.

### 1. Recherche de colonnes à partir d'une table : projection

La projection consiste à afficher un sous-ensemble des colonnes d'une table ; toutes les lignes de ce sous-ensemble feront partie du résultat. La forme générale de la commande est la suivante :
```sql
SELECT [DISTINCT] expression [, liste_colonnes ou *] [[AS] alias]
FROM nom_table [[AS] alias] ;
```
- Le paramètre liste_colonnes peut être remplacé par le symbole « * » qui désigne toutes les colonnes de la table ;
- Le paramètre DISTINCT sert à éliminer les lignes en double dans le résultat ;
- Le résultat de la commande SELECT est une nouvelle table résultat de l'opération de projection de la table initiale ;
- Il est possible de donner aux colonnes de la table résultat des noms différents de ceux de la table d'origine ; cet entête est appelé « Alias ».

*Activité1 :* On souhaite afficher la liste de tous les clients.
```sql
SELECT *
FROM Client ;
```

*Activité2 :* On souhaite afficher les codes, les noms et les prénoms de tous les clients.
```sql
SELECT CodeClient, NomClient, PrenomClient
FROM Client ;
```

*Activité3 :* Afficher les cumuls des chiffres d'affaires de tous les clients (CodeClient et CumulCA). À l'affichage, les colonnes seront remplacées par « Code du client » et « Cumul du chiffre d'affaires ».
```sql
SELECT CodeClient 'Code du client', CumulCA "Cumul du chiffre d'affaires"
FROM Client ;
```

*Activité4 :* Afficher sans redondance les codes des clients qui ont déjà passé des commandes.
```sql
SELECT DISTINCT CodeClient
FROM Commande ;
```

*Activité5 :* Afficher la liste des articles (code et désignation de l'article) et pour chacun calculer la valeur du stock en appliquant la formule suivante : Valeur Stock = PrixUnit * QteStock.
```sql
SELECT CodeArticle, DesArticle, PrixUnit*QteStock AS 'Valeur Stock'
FROM Article ;
```

### 2. Recherche de lignes à partir d'une table : sélection

Souvent, l'utilisateur n'a besoin que d'un sous-ensemble des lignes d'une table. Cette opération est appelée Sélection. La sélection est souvent combinée à la projection. La forme générale de la commande SQL est la suivante :
```sql
SELECT [DISTINCT] expression [, liste _colonnes ou *] [[AS] alias]
FROM nom_table [[AS] alias]
WHERE condition ;
```
- Le paramètre condition sert à préciser le critère. Ce critère est donné sous forme d'une expression logique.
- Dans l'expression logique, on peut utiliser :
  - Les opérateurs de comparaison : =, >, <, >=, <=, <>
  - L'opérateur BETWEEN pour les intervalles de valeurs.
  - L'opérateur IN pour la liste des valeurs.
  - L'opérateur IS pour filtrer les résultats contenant la valeur NULL
  - L'opérateur LIKE pour rechercher un motif/valeur (on peut utiliser les opérateurs % et _).
  - Les opérateurs logiques : AND, OR et NOT.

*Activité6 :* Afficher la liste des clients qui ont un chiffre d'affaires encours ≥ 1500.
```sql
SELECT *
FROM Client
WHERE CAEncours >=1500 ;
```

*Activité7 :* Afficher les noms et les prénoms des clients qui n'ont pas d'adresse Email.
```sql
-- Solution 1 :
SELECT NomClient, PrenomClient
FROM Client
WHERE EmailClient = '' ;

-- Solution 2 :
SELECT NomClient, PrenomClient
FROM Client
WHERE EmailClient IS NULL;
```

*Activité8 :* Afficher la liste des clients qui ont un chiffre d'affaires encours compris entre 2000 et 5000 et qui habitent une ville qui contient la lettre « o » en deuxième position.
```sql
-- Solution 1 :
SELECT *
FROM Client
WHERE CAEncours >=2000 AND CAEncours <=5000 AND VilleClient LIKE '_o%';

-- Solution 2 :
SELECT *
FROM Client
WHERE CAEncours BETWEEN 2000 AND 5000 AND VilleClient LIKE '_o%';
```

*Activité9 :* Afficher la liste des clients qui habitent la ville de « Sousse » ou la ville de « Tunis ».
```sql
-- Solution 1 :
SELECT *
FROM Client
WHERE VilleClient = 'Sousse' OR VilleClient ='Tunis';

-- Solution 2 :
SELECT *
FROM Client
WHERE VilleClient IN ('Sousse', 'Tunis');
```

### 3. Recherche de données à partir de plusieurs tables : jointure

La forme générale de la commande de jointure est la suivante :
```sql
SELECT [DISTINCT] expression [, liste _colonnes ou *] [[AS] alias]
FROM nom_table1 [[AS] alias], nom_table2 [[AS] alias], …
WHERE condition ;
```
- L'opération relationnelle de jointure réalise une liaison entre deux tables en se basant sur l'égalité des valeurs entre l'une des colonnes de chaque table ;
- Un alias permet de donner un nom synonyme abrégé à la table ;
- Le paramètre condition sert en particulier à préciser la condition de jointure qui doit porter sur les colonnes en commun des deux tables jointes (clé primaire – clé étrangère).

*Activité10 :* Afficher les noms et les prénoms des clients qui ont déjà passé des commandes.
```sql
SELECT cl.NomClient, cl.PrenomClient
FROM Client cl, Commande cd
WHERE cl.CodeClient = cd.CodeClient;
```

*Activité11 :* Afficher la liste des articles (code et désignation de l'article) appartenant à la commande numéro « 1012023 ».
```sql
SELECT ar.CodeArticle, ar.DesArticle
FROM Article AS ar, Details AS dt
WHERE ar.CodeArticle = dt.CodeArticle AND dt.NumComm = '1012023';
```

*Activité12 :* Afficher la liste des clients (Nom, Prénom et Numéro de téléphone) ayant commandé l'article « AR001 ».
```sql
SELECT cl.NomClient, cl.PrenomClient, cl.TelClient
FROM Client AS cl, Commande AS cd, Details AS dt
WHERE cl.CodeClient = cd.CodeClient AND cd.NumComm = dt.NumComm
AND dt.CodeArticle = 'AR001';
```

*Activité13 :* Afficher la liste des commandes (numéro, date et quantité commandée) concernant l'article ayant la désignation « Cahier 48 Pages ».
```sql
SELECT cd.NumComm, cd.DateComm, dt.QtéComm
FROM Commande cd, Details cd, Article ar
WHERE cd.NumComm = dt.NumComm AND ar.CodeArticle = dt.CodeArticle
AND ar.DesArticle = 'Cahier 48 Pages';
```
(coquille ? l'alias de Details doit être `dt` et non `cd` ; la colonne s'appelle `QteComm`)

### 4. Recherche de données avec tri

La forme générale de la commande de recherche est la suivante :
```sql
SELECT [DISTINCT] expression [, liste _colonnes ou *] [[AS] alias]
FROM nom_table1 [[AS] alias], nom_table2 [[AS] alias], …
[WHERE condition]
ORDER BY nom_colonne1 [ASC/DESC] [, nom_colonne2 [ASC/DESC] …] ;
```
- Les colonnes à trier doivent figurer dans la liste des noms de colonnes à afficher ;
- Par défaut c'est l'ordre croissant qui est pris en considération ;
- Le tri peut être associé à n'importe quelle opération de projection, sélection et jointure.

*Activité14 :* Afficher la date de chaque commande ainsi que le nom et le prénom du client qui a fait la commande. Le résultat doit être trié par ordre croissant des noms des clients et par ordre décroissant des dates de commandes.
```sql
-- Solution 1 :
SELECT cd DateComm, cl.NomClient, cl.PrenomClient
FROM Client cl, Commande cd
WHERE cl.CodeClient = cd.CodeClient
ORDER BY cd.DateComm DESC, cl NomClient ASC;

-- Solution 2 :
SELECT cd DateComm, cl.NomClient, cl.PrenomClient
FROM Client cl, Commande cd
WHERE cl.CodeClient = cd.CodeClient
ORDER BY 1 DESC, 2 ASC;
```
(coquille ? il manque le point dans `cd.DateComm` et `cl.NomClient`)

### 5. Utilisation des fonctions de calcul dans les opérations de recherche (les fonctions agrégat)

SQL offre certaines fonctions standards de calculs appelées « **Fonctions agrégat** ». Ces fonctions ne peuvent être utilisées qu'avec la commande **SELECT** et en dehors de la clause **WHERE**.
- La fonction **COUNT** : sert à compter le nombre de lignes du résultat obtenu.
- La fonction **SUM** : faire la somme des valeurs numériques d'une colonne.
- La fonction **MIN** : détermine la valeur minimale d'une colonne.
- La fonction **MAX** : détermine la valeur maximale d'une colonne.
- La fonction **AVG** : détermine la moyenne des valeurs numériques d'une colonne.

*Activité15 :* Afficher le nombre de clients qui existent dans la base de données.
```sql
SELECT COUNT (*) AS 'Nombre de clients'
FROM Client
```

*Activité16 :* Afficher le nombre de clients qui ont déjà passé des commandes.
```sql
SELECT COUNT (DISTINCT CodeClient) 'Nombre de clients'
FROM Commande ;
```

*Activité17 :* Afficher le nombre de clients qui ont un chiffre d'affaires encours > 1500.
```sql
SELECT COUNT (CodeClient) AS 'Nombre de clients'
FROM Client
WHERE CAEncours >1500 ;
```

*Activité18 :* Afficher la somme des chiffres d'affaires encours des clients qui ont un cumul des chiffres d'affaires >10000
```sql
SELECT SUM (CAEncours) AS "Somme des chiffres d'affaires"
FROM Client
WHERE CumulCA >10000 ;
```

*Activité19 :* Pour les clients qui ont un cumul des chiffres d'affaires compris entre 10000 et 50000, afficher le plus haut et le plus bas chiffre d'affaires encours ainsi que leur moyenne.
```sql
SELECT MAX(CAEncours) 'Plus haut chiffre affaires', MIN(CAEncours) 'Plus bas
chiffres affaires', AVG(CAEncours) 'Moyenne chiffres affaires'
FROM Client
WHERE CumulCA BETWEEN 10000 AND 50000 ;
```

### 6. La commande GROUP BY

La commande GROUP BY est utilisée en SQL pour grouper plusieurs résultats selon un ou plusieurs critères et utiliser les fonctions agrégats (COUNT, SUM, AVG, MIN, MAX) sur ce groupe de résultats. La forme générale de la commande est la suivante :
```sql
SELECT [DISTINCT] expression [, liste__colonnes ou *] [[AS] alias]
FROM nom_table1 [[AS] alias], nom_table2 [[AS] alias], …
[WHERE condition]
GROUP BY nom_colonne1, nom_colonne2, …
ORDER BY nom_colonne1 [ASC/DESC] [, nom_colonne2 [ASC/DESC] …]
```

*Activité20 :* Afficher pour chaque client le nombre de ses commandes.
```sql
SELECT CodeClient, COUNT (NumComm) 'Nombre de commandes'
FROM Commande
GROUP BY CodeClient ;
```

*Activité21 :* Afficher le nombre d'articles par commande.
```sql
-- Solution1 :
SELECT NumComm, COUNT(CodeArticle) 'Nombre articles'
FROM Details
GROUP BY NumComm ;

-- Solution2 :
SELECT NumComm, COUNT(NumLigne) 'Nombre articles'
FROM Details
GROUP BY NumComm ;
```

*Activité22 :* Calculer le montant total de chaque commande. On affichera le numéro de la commande ainsi que le montant total.
```sql
SELECT dt.NumComm, SUM(ar.PrixUnit*dt.QteComm) 'Montant Total'
FROM Article ar, Details dt
WHERE ar.CodeArticle = dt.CodeArticle
GROUP BY dtNumComm ;
```
(coquille ? `dt.NumComm`)

### 7. La clause HAVING

La clause HAVING est presque similaire à WHERE, à la seule différence que HAVING aide à récupérer les valeurs pour les groupes qui remplissent certaines conditions en utilisant des fonctions telles que SUM, COUNT, AVG, MIN ou MAX. La forme générale de la commande est la suivante :
```sql
SELECT [DISTINCT] expression [, liste__colonnes ou *] [[AS] alias]
FROM nom_table1 [[AS] alias], nom_table2 [[AS] alias], …
[WHERE condition]
[GROUP BY nom_colonne1, nom_colonne2, …]
[HAVING condition]
[ORDER BY nom_colonne1 [ASC/DESC] [, nom_colonne2 [ASC/DESC] …]
```

*Activité23 :* Afficher les numéros des commandes qui ont plus que 2 articles.
```sql
SELECT NumComm
FROM Details
GROUP BY NumComm ;
HAVING COUNT(CodeArticle)>2;
```
(coquille ? le `;` après `GROUP BY NumComm` termine la requête trop tôt)

*Activité24 :* Afficher la liste des clients (CodeClient, NomClient, PrenomClient) ayant effectué plus que 10 commandes durant l'année 2023.
```sql
SELECT cl.CodeClient, cl.NomClient, cl.PrenomClient
FROM Client cl, Commande cd
WHERE cl.CodeClient = cd.CodeClient
AND YEAR(cd.DateComm)=2023
GROUP BY cd.CodeClient
HAVING COUNT(cd.NumComm) >10 ;
```

### 8. Les fonctions définies sur le type date

- **La fonction DAY()** : renvoie le jour du mois pour une date spécifiée. Le jour renvoyé sera compris entre 1 et 31.

*Activité 25 :* Afficher les numéros des commandes qui ont été effectuées le 15 de chaque mois.
```sql
SELECT NumComm
FROM Commande
WHERE DAY(DateComm) = 15 ;
```

- **La fonction MONTH()** : permet d'extraire le numéro de mois à partir d'une date.

*Activité 26 :* Afficher les numéros des commandes qui ont été effectuées durant le mois de février.
```sql
SELECT NumComm
FROM Commande
WHERE MONTH(DateComm) = 2 ;
```

- **La fonction YEAR()** : permet d'extraire une année à partir d'une date.

*Activité 27 :* Afficher les numéros des commandes qui ont été effectuées durant l'année 2023.
```sql
SELECT NumComm
FROM Commande
WHERE YEAR(DateComm) = 2 023;
```
(coquille ? `2023` sans espace)

- **La fonction NOW()** : permet de retourner la date et l'heure du système.

*Activité 28 :* Écrire la requête SQL permettant d'insérer la ligne suivante dans la table commande.

| NumComm | DateComm | CodeClient |
|---|---|---|
| "1230-2024" | Date système | CL019 |

```sql
INSERT INTO Commande VALUES ('1230-2024', NOW(), 'CL019');
```

- **La fonction DATE()** : retourne une date extraite à partir d'une chaîne contenant une valeur au format DATE ou DATETIME.

*Activité 29 :* Afficher la liste des commandes qui ont été effectuées aujourd'hui.
```sql
SELECT *
FROM Commande
WHERE DateComm = DATE(NOW());
```

- **La fonction ADDDATE()** : ajoute un nombre de jours ou un intervalle de temps à une date.

*Exemple1 :* Ajouter 15 minutes à une date et renvoyer la date.
```sql
SELECT ADDDATE("2024-11-13 08:15:45", INTERVAL 15 MINUTE)
```
➔ Le résultat sera : 2024-11-13 08:30:45

*Exemple2 :* Ajouter 10 jours à une date et renvoyer la date.
```sql
SELECT ADDDATE("2024-11-13", INTERVAL 10 DAY)
```
➔ Le résultat sera : 2024-11-23

- **La fonction DATEDIFF()** : retourne la différence entre deux dates en jours.

*Exemple1 :* Afficher le nombre de jours entre deux dates
```sql
SELECT DATEDIFF("2024-11-13", "2024-11-03")
```
➔ Le résultat sera : 10

*Exemple2 :* Afficher la liste des commandes ayant été commandées depuis 10 jours.
```sql
SELECT *
FROM commande
WHERE DATEDIFF(DATE(NOW()), DateComm)=10;
```

### 9. Les sous-requêtes ou requêtes imbriquées

#### a) Définition

Dans le langage SQL, une sous-requête, appelée aussi requête imbriquée, consiste à exécuter une requête à l'intérieur d'une autre requête. Une requête imbriquée est souvent utilisée au sein de la clause WHERE pour remplacer une ou plusieurs constantes. Les sous-requêtes constituent un moyen simple et efficace de gérer les requêtes qui dépendent des résultats d'une autre requête. La forme générale de la commande est la suivante :
```sql
SELECT liste_nom_colonnes
FROM nom_table
WHERE Condition (SELECT liste_nom_colonnes
                 FROM nom_table WHERE Condition) ;
```

On distingue principalement deux types de sous-requêtes :
- Les sous-requêtes corrélées.
- Les sous-requêtes non corrélées (indépendantes).

#### b) Les sous-requêtes non corrélées

Dans les sous-requêtes non corrélées, l'exécution de la requête commence de la requête la plus interne vers la plus externe. L'exécution d'une requête interne est indépendante de la requête externe, mais le résultat de la requête interne est utilisé dans l'exécution de la requête externe. Divers opérateurs sont utilisés tels que : IN, NOT IN, ANY, ALL, etc.

*Activité 30 :* Afficher la liste des clients (code, nom et prénom) ayant réalisé un chiffre d'affaires supérieur à la moyenne des chiffres d'affaires réalisés par tous les clients.
```sql
SELECT CodeClient, NomClient, PrenomClient
FROM Client
WHERE CAEncours > (SELECT AVG(CAEncours)
                   FROM Client);
```

*Activité 31 :* Afficher les articles (code et désignation) qui n'ont pas été commandés.
```sql
SELECT CodeArticle, DesArticle
FROM Article
WHERE CodeArticle NOT IN (SELECT DISTINCT CodeArticle
                          FROM Details);
```

*La page 30 est la couverture arrière (Magazines), sans contenu de cours.*
