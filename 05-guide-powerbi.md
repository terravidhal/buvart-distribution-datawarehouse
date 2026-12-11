# Guide Power BI — étape par étape (pour nous, pas à remettre)

Ce guide explique comment construire le fichier Power BI tout seul, avec
seulement 6 fichiers, 5 relations, 2 hiérarchies, 7 mesures et **une seule
page** de rapport (7 visuels). Chaque étape dit **quoi faire**,
**pourquoi**, et **ce qu'on doit obtenir** à la fin. Compter environ
**45 minutes à 1h**.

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

> **Piège fréquent : les 3 colonnes créées à l'étape 2 restent souvent en
> type Texte**, même si elles contiennent des chiffres. Ça ne se voit pas
> tout de suite : l'erreur n'apparaît que plus tard, à l'étape 8, quand on
> essaie d'afficher une mesure (message *« La fonction SUM ne peut pas
> fonctionner avec des valeurs de type String »*). Vérifier précisément
> `montant_ligne`, `montant_ligne_connu` et `cout_ligne` : clic sur
> l'en-tête de la colonne, ruban **Outils de colonnes** → **Type de
> données**, choisir **Nombre décimal**. Si ce n'était pas déjà fait au
> moment de cette étape, pas besoin de retourner dans Power Query : le
> changement se fait directement ici, et se répercute tout seul sur les
> mesures et les visuels déjà créés.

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

## Étape 8 — Construire la page du rapport

**Une seule page.** Pas besoin de la renommer : laisser « Page 1 » ou
l'appeler « Buvart Distribution ». On construit **7 visuels, un par un** :
4 cartes, puis 3 graphiques. Compter 3-4 minutes par visuel.

**Pour chaque visuel, le geste est toujours le même :**
1. Cliquer sur un endroit vide de la page (pour désélectionner).
2. Dans le panneau **Visualisations** (à droite), cliquer sur l'icône du
   type de visuel souhaité (voir le tableau ci-dessous).
3. Un cadre vide apparaît sur la page. Glisser le ou les champs demandés
   depuis le panneau **Champs** vers les zones indiquées (« Valeurs »,
   « Axe X », « Légende »...) du panneau Visualisations.
4. Redimensionner le cadre à la souris si besoin, avant de passer au
   visuel suivant.

| N° | Type de visuel | Champs à glisser | Ce que ça montre |
|---|---|---|---|
| 1 | Carte | `ca_net` dans Valeurs | Le chiffre d'affaires total |
| 2 | Carte | `marge_brute` dans Valeurs | La marge totale |
| 3 | Carte | `nombre_bons` dans Valeurs | Le nombre de livraisons |
| 4 | Carte | `quantite_livree` dans Valeurs | La quantité totale livrée |
| 5 | Graphique en courbes (ou en colonnes) | la hiérarchie **Calendrier** de `dim_temps` dans Axe X, `ca_net` dans Valeurs | Le chiffre d'affaires mois par mois |
| 6 | Graphique à barres groupées | `nom_depot` de `dim_depot` dans Axe Y, `ca_net` dans Valeurs | Le chiffre d'affaires par dépôt |
| 7 | Graphique à barres groupées | `famille` de `dim_produit` dans Axe Y, `ca_net` dans Valeurs | Le chiffre d'affaires par famille de produit |

*Ces 3 graphiques répondent aux 3 questions principales du cahier des
charges (CA par mois, par dépôt, par famille), et le visuel n°5 sert aussi
à la démonstration du drill-down à l'étape 9.*

**Pourquoi une seule page**
Le professeur n'a jamais demandé un nombre précis de pages : la consigne
dit seulement « implémenter sur Power BI ». Une page avec 7 visuels simples
montre déjà tout ce qu'il faut, et c'est beaucoup plus facile à présenter
sans se perdre que 4 pages séparées. Les autres chiffres qu'on a calculés
(`panier_moyen`, `taux_retour`...) restent dans le modèle : s'ils sont
demandés à l'oral, on peut toujours construire un visuel en direct pour
les montrer.

> **Qui choisit Axe X / Axe Y ?** Power BI reconnaît le *type* du champ
> (texte ou date → catégorie, nombre → valeur), mais le nom de la zone
> dépend du visuel choisi, pas de nos données. Sur un graphique en courbe
> ou en colonnes verticales : Axe X = la catégorie (le temps), Valeurs =
> la mesure — exactement la règle du collège (la variable qui varie en X,
> le résultat mesuré en Y). Sur un graphique à **barres groupées**
> (horizontales, comme nos visuels 6 et 7), Power BI inverse les noms :
> la catégorie s'appelle « Axe Y » et la valeur « Axe X », simplement
> parce que les barres sont couchées. La logique ne change pas, seul le
> nom de la zone change.
>
> **Le design par défaut suffit.** Pas besoin de changer les couleurs ni
> le style : des visuels sobres sont plus faciles à défendre à l'oral
> qu'un thème personnalisé qu'on devrait justifier. Vérifier juste que
> rien ne se chevauche et que le texte reste lisible.

---

## Étape 9 — Préparer la démonstration en direct

**La seule chose à montrer en direct : le clic qui filtre tout.**
Cliquer sur un dépôt dans le graphique en barres par dépôt → les 4 cartes
et les autres graphiques se filtrent tout seuls, sans rien reconstruire.
Cliquer une seconde fois sur la même barre pour enlever le filtre. C'est
tout ce qu'on prépare comme manipulation en direct — pas besoin
d'enchaîner drill-down et dice si on n'est pas à l'aise avec.

**Pourquoi tout bouge quand on clique**
C'est exactement la conséquence des 5 relations de l'étape 4. En cliquant
sur un dépôt dans `dim_depot`, Power BI ne garde que les lignes de
`fait_vente_livraison` reliées à ce dépôt (grâce à la relation
`dim_depot.id_depot` → `fait_vente_livraison.id_depot`) ; comme les 7
mesures et tous les visuels sont calculés sur cette même table de faits,
ils se recalculent tous automatiquement sur ce sous-ensemble. C'est ce
qu'on appelle un **slice** (une tranche) dans le cours.

**Ce qu'on dit sur chaque visuel pendant la présentation**

| Visuel | Ce qu'on dit |
|---|---|
| 4 cartes | « Voici nos quatre chiffres clés sur toute la période : le chiffre d'affaires, la marge, le nombre de livraisons et la quantité livrée. » |
| Courbe CA par mois | « On voit l'évolution du chiffre d'affaires mois par mois sur les deux années. » |
| Barres CA par dépôt | « On compare le chiffre d'affaires des trois dépôts — c'est aussi ce qu'on utilise pour montrer le filtrage. » |
| Barres CA par famille | « On voit quelle famille de produits rapporte le plus. » |

**Si le drill-down ou le dice sont demandés à l'oral**
Pas besoin de les faire en direct : il suffit de savoir les **définir**
avec ses mots (déjà dans `04-questions-oral.md`) — par exemple : « le
drill-down, c'est descendre du détail général au détail fin, comme de
l'année au mois ; on ne l'a pas démontré en direct pour rester simple,
mais la hiérarchie Calendrier le permettrait. »

---

## Étape 10 — Finitions et sécurité du jour J

**Quoi faire**
1. Enregistrer le fichier sous `livrables_debutants\powerbi\Buvart_Etoile.pbix`.
2. Exporter la page en PDF : ruban **Fichier** → **Exporter** →
   **Exporter au format PDF**.
3. Relire une fois les 7 mesures et les 7 visuels, en se posant la question :
   *« est-ce que je sais expliquer ce chiffre avec mes mots ? »*

**Pourquoi**
Le PDF sert si Power BI ne s'ouvre pas le jour de l'oral (salle sans
logiciel, problème d'ordinateur). Se relire évite de bafouiller sur un
chiffre qu'on ne maîtrise pas.

**Ce qu'on fournit à la fin**
- Le fichier `Buvart_Etoile.pbix`.
- Son export PDF, en secours.
