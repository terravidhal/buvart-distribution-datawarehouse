# Guide Power BI — étape par étape (pour nous, pas à remettre)

Ce guide explique comment construire le fichier Power BI tout seul, avec
seulement 6 fichiers, 5 relations, 2 hiérarchies et 7 mesures. Chaque étape
dit **quoi faire**, **pourquoi**, et **ce qu'on doit obtenir** à la fin.
Compter environ **1h à 1h30**.

Dossier des données : `livrables_debutants\ressources\` (les 6 fichiers
sont déjà copiés ici, pas besoin d'aller les chercher ailleurs)
Fichier à créer : `livrables_debutants\powerbi\Buvart_Etoile.pbix`

---

## Étape 1 — Ouvrir Power BI et importer les 6 fichiers

**Quoi faire**
1. Ouvrir Power BI Desktop, fermer l'écran d'accueil.
2. Ruban **Accueil** → **Obtenir les données** → **Texte/CSV**.
3. Importer, un par un, ces 6 fichiers (dans `livrables_debutants\ressources\`) :
   `dim_temps.csv`, `dim_produit.csv`, `dim_client.csv`, `dim_livreur.csv`,
   `dim_depot.csv`, `fait_vente_livraison.csv`.
4. Pour chacun, cliquer **Transformer les données** (pas « Charger »
   directement, on a encore une modification à faire sur un fichier).

**Pourquoi**
Ces 6 fichiers sont exactement les 5 dimensions et la table des
livraisons du modèle en étoile. Il existe 4 autres fichiers ailleurs dans le
projet (`dim_famille`, `dim_categorie`, `dim_ville`, `dim_region`) : ils ne
servent qu'au flocon, qu'on ne construit pas dans Power BI, donc ils ne sont
pas dans ce dossier `ressources`.

**Résultat attendu**
L'éditeur Power Query s'ouvre, avec les 6 tables dans la liste de gauche.

> **Repère : l'éditeur Power Query est une fenêtre à part**, séparée de la
> fenêtre principale de Power BI (celle avec les pages de rapport en bas).
> Tout en haut de cette fenêtre, il y a une rangée d'onglets à cliquer :
> `Fichier` · `Accueil` · `Transformer` · `Ajouter une colonne` ·
> `Affichage` · `Outils` · `Aide`. Ce sont des onglets, pas un clic droit.
> Si cette rangée n'apparaît pas, le ruban est réduit : cliquer sur la
> petite flèche en haut à droite de la fenêtre, puis « Épingler le
> ruban » (ou double-cliquer sur le mot « Accueil »).

---

## Étape 2 — Ajouter 3 colonnes de calcul (dans Power Query)

**Quoi faire**
Dans l'éditeur Power Query, cliquer sur la table **fait_vente_livraison**
(dans la liste « Requêtes » à gauche), puis cliquer sur l'onglet **Ajouter
une colonne** tout en haut de la fenêtre, puis sur le bouton **Colonne
personnalisée** (icône `fx`). Faire ça trois fois de suite, une fois par
colonne du tableau ci-dessous :

| Nom de la colonne | Formule à coller |
|---|---|
| `montant_ligne` | `[quantite_caisses] * [prix_unitaire] - [remise]` |
| `montant_ligne_connu` | `if [cout_unitaire] = null then null else [quantite_caisses] * [prix_unitaire] - [remise]` |
| `cout_ligne` | `if [cout_unitaire] = null then null else [quantite_caisses] * [cout_unitaire]` |

**Pourquoi**
`montant_ligne` est le chiffre d'affaires d'une ligne (quantité × prix,
moins la remise). Les deux autres colonnes ne se remplissent que quand le
coût d'achat est connu (environ 99 % des lignes) : ça évite de compter une
marge sur une ligne dont on ne connaît pas le coût. Faire ce calcul ici,
plutôt qu'avec une formule Power BI compliquée, est plus simple à
expliquer : *« on calcule la valeur de chaque ligne avant de l'additionner »*.

**Résultat attendu**
La table `fait_vente_livraison` a maintenant 3 colonnes de plus, à droite.
Clic sur **Fermer et appliquer** (ruban Accueil) pour revenir à Power BI.

> **Si les 3 colonnes affichent « Error » partout :** c'est un problème de
> format des nombres, pas la formule. Le CSV écrit les prix avec un point
> (`3900.00`) ; si Windows est en français, Power Query attend une virgule
> et lit la colonne comme du texte, donc `texte × nombre` échoue partout.
> Pour corriger : supprimer les 3 colonnes, sélectionner `quantite_caisses`,
> `prix_unitaire`, `remise`, `cout_unitaire` (Ctrl + clic), clic droit →
> **Changer de type** → **Utilisation des paramètres régionaux...** →
> Type de données **Décimal**, Paramètres régionaux **Anglais (États-Unis)**.
> Puis recréer les 3 colonnes.

---

## Étape 3 — Vérifier les types de colonnes

> **D'abord, sortir de Power Query.** En haut à gauche de l'éditeur Power
> Query, onglet **Accueil** → bouton **Fermer et appliquer**. Ça ferme la
> fenêtre Power Query et revient à la fenêtre principale de Power BI — ce
> n'est pas une perte, le travail est gardé.
>
> **Ensuite, trouver la vue Données.** Tout à gauche de la fenêtre
> principale de Power BI, il y a une bande verticale fine avec 3 icônes
> empilées (pas le ruban du haut, une colonne sur le bord gauche de
> l'écran) :
> 1. une icône de type graphique = **Vue Rapport** (celle qui s'ouvre par
>    défaut, avec les pages en bas) ;
> 2. une icône de tableau = **Vue Données** (c'est celle-ci) ;
> 3. une icône avec des cases reliées par des traits = **Vue Modèle**
>    (on s'en servira à l'étape 4).
>
> Cliquer sur l'icône du tableau (la 2e) pour arriver dans la vue Données.

**Quoi faire**
Dans la vue **Données**, le panneau **« Champs »** à droite liste **le nom
de toutes les tables** (`dim_temps`, `dim_produit`, `dim_client`,
`dim_livreur`, `dim_depot`, `fait_vente_livraison`), chacune avec une
petite icône de tableau. Le tableau au centre ne montre qu'**une seule
table à la fois** : clique sur un nom de table dans cette liste pour
l'afficher, puis vérifie ses colonnes ; recommence pour chacune des 6
tables. Vérifier que :
- `id_temps`, `id_produit`, `id_client`, `id_livreur`, `id_depot` sont en
  **Nombre entier** ;
- `date_complete` (dans `dim_temps`) est en **Date** ;
- `quantite_caisses`, `prix_unitaire`, `remise`, `cout_unitaire` et les 3
  nouvelles colonnes sont en **Nombre décimal**.

Pour changer un type : cliquer sur la colonne, puis ruban **Outils de
colonnes** (en haut) → liste déroulante **Type de données**.

**Pourquoi**
Les relations entre tables ne marchent que si les colonnes-clés ont le même
type des deux côtés. Un mauvais type donne des totaux faux sans message
d'erreur.

**Résultat attendu**
Aucune icône d'avertissement à côté des noms de colonnes.

---

## Étape 4 — Vérifier (ou créer) les 5 relations

**Quoi faire**
Aller dans la vue **Modèle** (la 3e icône de la bande verticale à gauche :
des cases reliées par des traits). Vérifier qu'il existe bien un trait
entre chaque dimension et la table de faits :

| De | Vers |
|---|---|
| `dim_temps.id_temps` | `fait_vente_livraison.id_temps` |
| `dim_produit.id_produit` | `fait_vente_livraison.id_produit` |
| `dim_client.id_client` | `fait_vente_livraison.id_client` |
| `dim_livreur.id_livreur` | `fait_vente_livraison.id_livreur` |
| `dim_depot.id_depot` | `fait_vente_livraison.id_depot` |

**Si les 5 traits sont déjà là, pourquoi ?**
Un fichier CSV est juste un tableau de texte : il ne contient aucune
« liaison » enregistrée nulle part, contrairement à une vraie base de
données. Power BI les a devinées tout seul, à l'import, en remarquant que
`id_temps` (par exemple) porte **le même nom** dans `dim_temps` et dans
`fait_vente_livraison`, et que les valeurs correspondent bien. C'est une
aide automatique, pas une liaison qui existait dans les fichiers. C'est
pour ça que l'étape 3 (vérifier les types) est importante : si une
colonne-clé a un mauvais type, Power BI peut rater la relation ou la créer
dans le mauvais sens.

**Si un trait manque, comment le créer à la main**
Dans la vue Modèle, cliquer sur la colonne `id_temps` de `dim_temps` (dans
l'en-tête de la table), maintenir le clic, glisser jusqu'à la colonne
`id_temps` de `fait_vente_livraison`, puis relâcher. Power BI affiche une
fenêtre de confirmation : vérifier que les deux bonnes colonnes sont
choisies, valider. Refaire pour les 4 autres.

**Comment on sait que c'est « 1 vers plusieurs », et pas l'inverse**
Ça ne se décide pas au hasard : ça se lit dans les données elles-mêmes.

- Dans `dim_temps`, la colonne `id_temps` **ne se répète jamais** : il y a
  exactement une ligne par jour (730 lignes pour 730 jours). C'est une
  **clé primaire** : elle identifie une seule ligne, de façon unique.
- Dans `fait_vente_livraison`, la même valeur d'`id_temps` **revient sur
  des milliers de lignes** : toutes les livraisons faites ce jour-là. C'est
  une **clé étrangère** : elle pointe vers une ligne de `dim_temps`, mais
  elle peut se répéter.

**La règle générale** : la table où la clé ne se répète jamais est le
côté « **1** » ; la table où la clé se répète est le côté « **plusieurs**
(`*`) ». On applique exactement le même raisonnement aux 4 autres
relations : un produit (`dim_produit`), un client (`dim_client`), un
livreur (`dim_livreur`) et un dépôt (`dim_depot`) sont chacun une seule
ligne dans leur table, mais apparaissent sur de nombreuses lignes de
livraison.

**Le but de tout ça**
Une relation dit à Power BI : « ces lignes de `fait_vente_livraison`
appartiennent à cette ligne de `dim_produit` ». Sans elle, impossible de
répondre à une question comme « le chiffre d'affaires du dépôt de
Douala » : Power BI ne saurait pas quelles lignes de livraison compter.
Grâce aux 5 relations, cliquer sur un élément d'une dimension (un dépôt,
un mois, un produit) filtre automatiquement toutes les lignes concernées
dans la table de faits, sur toutes les pages du rapport. C'est aussi ce
qui évite de recopier le nom du client ou du produit sur chaque ligne de
livraison : cette information reste une seule fois dans sa dimension.

**Résultat attendu**
5 traits visibles, tous en « 1 vers plusieurs » (un symbole 1 du côté de la
dimension, un symbole * du côté de la table de faits).

---

## Étape 5 — Marquer la table de dates

**Quoi faire**
Pas besoin de changer de vue : rester dans la vue Modèle (ou la vue
Données, les deux marchent). Clic droit sur le titre de la table
`dim_temps` → **Marquer en tant que table de dates**. Dans la fenêtre qui
s'ouvre (version récente de Power BI) : faire glisser l'interrupteur sur
**« Activé »**, choisir `date_complete` dans la liste qui apparaît, puis
**Enregistrer**.

**Pourquoi**
Ça dit à Power BI que cette table sert de calendrier, ce qui est
nécessaire pour comparer deux années plus tard si besoin.

**Résultat attendu**
Selon la version de Power BI, un petit calendrier peut apparaître à côté
du nom de `dim_temps` — mais ce n'est pas toujours visible. La vérification
fiable : rouvrir le clic droit → **Marquer en tant que table de dates** ;
si l'interrupteur est déjà sur **« Activé »** avec `date_complete`
sélectionné, c'est que ça a bien été enregistré.

---

## Étape 6 — Créer les 2 hiérarchies

**Quoi faire**
1. Dans `dim_temps`, faire un clic droit sur `annee` → **Créer une
   hiérarchie**. La nommer `Calendrier`. Puis glisser `trimestre`, `mois`
   et `jour` dedans, dans cet ordre.
2. Dans `dim_produit`, faire la même chose avec `famille` → **Créer une
   hiérarchie**, la nommer `Produit`, puis glisser `categorie` et
   `nom_produit` dedans.

**Pourquoi**
Une hiérarchie permet, pendant la démonstration, de cliquer pour descendre
du détail général (l'année) au détail fin (le jour), puis de remonter.
C'est ce qu'on appelle le *drill-down* et le *roll-up*.

**Résultat attendu**
Deux hiérarchies visibles dans la liste des champs, avec une petite flèche
pour les déplier.

---

## Étape 7 — Créer les 7 mesures

**Quoi faire**
Clic droit sur `fait_vente_livraison` → **Nouvelle mesure**, et coller
chaque ligne, une par une :

```
ca_net = SUM(fait_vente_livraison[montant_ligne])

quantite_livree = SUM(fait_vente_livraison[quantite_caisses])

marge_brute = SUM(fait_vente_livraison[montant_ligne_connu]) - SUM(fait_vente_livraison[cout_ligne])

taux_marge = DIVIDE([marge_brute], SUM(fait_vente_livraison[montant_ligne_connu]))

nombre_bons = DISTINCTCOUNT(fait_vente_livraison[no_bon])

panier_moyen = DIVIDE([ca_net], [nombre_bons])

taux_retour = DIVIDE(SUM(fait_vente_livraison[caisses_retournees]), [quantite_livree])
```

**Pourquoi**
Ce sont les 7 chiffres annoncés dans le cahier des charges. `SUM` additionne
une colonne ; `DIVIDE` fait une division qui n'affiche pas d'erreur si le
nombre du bas est zéro ; `DISTINCTCOUNT` compte les bons sans les compter
deux fois (un bon a plusieurs lignes).

**Résultat attendu**
Les 7 mesures apparaissent dans la liste des champs, avec une petite icône
calculatrice. Les afficher une fois dans une carte pour vérifier les
totaux de contrôle :

| Mesure | Valeur attendue (sans filtre) |
|---|---:|
| `ca_net` | 1 768 280 250 |
| `quantite_livree` | 314 685 |
| `marge_brute` | 455 699 850 |
| `nombre_bons` | 9 660 |

Si un chiffre est très différent, revoir l'étape 2 (les 3 colonnes) avant
de continuer.

---

## Étape 8 — Construire les 4 pages du rapport

Sur chaque page : un titre simple, et **3 à 4 visuels maximum**, pas plus.
Renommer les pages en double-cliquant sur leur onglet, en bas.

### Page 1 — Vue d'ensemble
- 4 cartes (visuel **Carte**) : `ca_net`, `marge_brute`, `nombre_bons`,
  `quantite_livree`.
- 1 graphique en courbe : `ca_net` par `annee`/`mois` de `dim_temps`
  (utiliser la hiérarchie Calendrier).
- 1 graphique en barres : `ca_net` par `nom_depot` de `dim_depot`.

*Répond à : le chiffre d'affaires par mois, et par dépôt.*

### Page 2 — Produits
- 1 graphique en barres : `ca_net` et `marge_brute` par `famille` de
  `dim_produit`.
- 1 tableau : `nom_produit`, `ca_net`, trié du plus grand au plus petit (10
  lignes).

*Répond à : quelle famille rapporte le plus.*

### Page 3 — Clients
- 1 tableau : `nom_client`, `ca_net`, `nombre_bons`, trié du plus grand au
  plus petit (10 à 20 lignes).
- 1 graphique en barres : `panier_moyen` par `type_client` de `dim_client`.

*Répond à : qui sont les meilleurs clients.*

### Page 4 — Livreurs et qualité
- 1 graphique en barres : `quantite_livree` par `nom_livreur` de
  `dim_livreur`.
- 1 graphique en barres : `taux_retour` par `nom_depot` de `dim_depot`.

*Répond à : comment se comparent les livreurs, et les retours par dépôt.*

**Pourquoi 4 pages et pas plus**
Chaque page répond à une ou deux questions précises du cahier des charges.
Pas besoin d'en ajouter : plus de pages, c'est plus dur à expliquer le jour
de l'oral.

---

## Étape 9 — Préparer la démonstration en direct

Pendant l'oral, montrer, dans cet ordre, sur la page 1 :
1. **Cliquer sur un dépôt** dans le graphique en barres → les autres
   visuels se filtrent tout seuls (c'est un **slice**).
2. **Cliquer sur l'année 2026 dans la hiérarchie Calendrier** du graphique
   en courbe, puis sur **+** pour descendre au trimestre, puis au mois
   (c'est le **drill-down**) ; cliquer sur **−** pour remonter (le
   **roll-up**).
3. **Cliquer sur un dépôt, puis sur une famille** dans la page 2 pour
   montrer qu'on peut croiser deux dimensions (c'est le **dice**).

**Pourquoi**
Ce sont les opérations d'analyse du cours (Chap. 2) : montrer qu'on sait
les refaire soi-même, en direct, compte davantage qu'une belle page figée.

---

## Étape 10 — Finitions et sécurité du jour J

**Quoi faire**
1. Enregistrer le fichier sous `livrables_debutants\powerbi\Buvart_Etoile.pbix`.
2. Exporter les 4 pages en PDF : ruban **Fichier** → **Exporter** →
   **Exporter au format PDF**.
3. Relire une fois les 7 mesures et les 4 pages, en se posant la question :
   *« est-ce que je sais expliquer ce chiffre avec mes mots ? »*

**Pourquoi**
Le PDF sert si Power BI ne s'ouvre pas le jour de l'oral (salle sans
logiciel, problème d'ordinateur). Se relire évite de bafouiller sur un
chiffre qu'on ne maîtrise pas.

**Ce qu'on fournit à la fin**
- Le fichier `Buvart_Etoile.pbix`.
- Son export PDF, en secours.
