# Faits, dimensions et modèles — Buvart Distribution

## 1. Le fait

Le **fait**, c'est l'événement qu'on analyse. Ici, c'est **la livraison d'un
produit**. Chaque ligne de notre table principale représente **une ligne
d'un bon de livraison** : un produit, une quantité, un prix, une remise,
pour un client, une date, un livreur et un dépôt donnés.

Exemple : un bon qui contient 3 produits différents donne donc 3 lignes
dans la table.

C'est le niveau de détail le plus fin dont on dispose (c'est ce qu'on
appelle la **granularité**). On peut toujours regrouper ces lignes (par
mois, par dépôt, par client...), mais on ne pourrait pas faire l'inverse si
on partait d'un total.

## 2. Les cinq dimensions

Une **dimension**, c'est un axe selon lequel on regarde les chiffres.

| Dimension | Ce qu'elle décrit | Exemple |
|---|---|---|
| Temps | La date de la livraison | 15 janvier 2026 |
| Produit | Le produit livré | Soda, famille « Sodas » |
| Client | Le client livré | Une boutique de Douala |
| Livreur | Le livreur qui a fait la livraison | Jean Mbarga |
| Dépôt | Le dépôt d'où part la livraison | Dépôt de Yaoundé |

## 3. Les mesures (les chiffres calculés)

| Mesure | Comment on la calcule |
|---|---|
| Chiffre d'affaires net | Quantité × prix, moins la remise |
| Quantité livrée | Somme des caisses livrées |
| Marge brute | Chiffre d'affaires net moins le coût d'achat |
| Taux de marge | Marge brute divisée par le chiffre d'affaires net |
| Nombre de bons | Nombre de livraisons différentes |
| Panier moyen | Chiffre d'affaires net divisé par le nombre de bons |

Le chiffre d'affaires s'additionne sans problème (janvier + février =
les deux mois). Le taux de marge, lui, ne s'additionne pas : il se
recalcule toujours à partir des totaux.

## 4. Le modèle en étoile

Le **schéma en étoile** place la table des livraisons (le fait) au centre,
entourée des cinq dimensions.

![Modèle en étoile](schemas/etoile.png)

- La table du centre contient les chiffres (quantité, prix, remise...).
- Les cinq tables autour contiennent les informations descriptives (nom du
  client, nom du produit...).
- C'est ce modèle qu'on a construit dans Power BI, car il est simple et
  rapide à interroger.

## 5. Le modèle en flocon

Le **schéma en flocon** reprend la même idée, mais sépare encore un peu
plus certaines dimensions : les produits sont rangés par catégorie puis par
famille, et les dépôts par ville puis par région.

![Modèle en flocon](schemas/flocon.png)

- Il évite de répéter certaines informations.
- Il demande plus de tables et plus de liaisons.
- On l'a dessiné pour montrer qu'on sait aussi faire ce modèle, mais c'est
  l'étoile, plus simple, qu'on utilise dans Power BI.

## 6. Ce qu'on a fait dans Power BI

1. On a importé les fichiers de données (un par dimension, un pour les
   livraisons).
2. On a relié chaque dimension à la table des livraisons.
3. On a créé les six chiffres de la section 3.
4. On a construit 4 pages de rapport : vue d'ensemble, produits, clients,
   livreurs et qualité.

Les quatre pages permettent de répondre aux six questions posées dans le
cahier des charges.
