# Cahier des charges — Buvart Distribution

Projet Data Warehouse, MP5 SIGL. Buvart Distribution est une entreprise
fictive ; les données sont simulées.

## 1. L'entreprise

Buvart Distribution achète, stocke et livre des boissons. Elle a 3 dépôts
(Douala, Yaoundé, Bafoussam), 18 livreurs et environ 60 clients
professionnels (boutiques, restaurants, hôtels). Elle vend 27 produits
(sodas, eaux, jus, énergisants), rangés en 4 familles.

Le travail suivi est simple : un client commande, un dépôt prépare les
caisses, un livreur les apporte, le client signe un bon de livraison.

## 2. Le problème

Aujourd'hui, les chiffres de Buvart sont dispersés : le chiffre d'affaires
est dans un logiciel, les retours et la casse dans des fichiers Excel, les
coûts ailleurs. Faire un rapport prend plusieurs jours de copier-coller, et
personne ne compare facilement une année à l'autre.

**Le but du projet est de rassembler toutes ces données dans un seul
entrepôt de données**, pour pouvoir répondre vite à des questions simples
sur les ventes.

## 3. Ce que le projet doit permettre

- Regrouper toutes les livraisons des deux dernières années (2025 et 2026)
  dans une seule table.
- Avoir une seule façon de calculer chaque chiffre (par exemple, le chiffre
  d'affaires se calcule toujours de la même manière).
- Pouvoir regarder les ventes selon le temps, le produit, le client, le
  livreur et le dépôt.
- Avoir un petit tableau de bord dans Power BI pour voir ces chiffres.

## 4. Qui s'en sert

- La direction : pour voir le chiffre d'affaires et la marge globale.
- Les responsables de dépôt : pour voir les ventes de leur dépôt.
- Le responsable logistique : pour voir les retours, la casse et les
  livreurs.

## 5. Les questions auxquelles le projet doit répondre

1. Quel est le chiffre d'affaires total, mois par mois, sur les deux ans ?
2. Quel est le chiffre d'affaires de chaque dépôt ?
3. Quelle famille de produits rapporte le plus (chiffre d'affaires et
   marge) ?

Ces trois questions sont celles qu'on montre dans Power BI. D'autres
chiffres (les meilleurs clients, les retours par dépôt, la comparaison
entre livreurs) sont aussi calculés dans le modèle : on peut les sortir
sur demande, même s'ils n'ont pas leur propre graphique.

## 6. Les chiffres qu'on suit

| Chiffre | Ce qu'il mesure |
|---|---|
| Chiffre d'affaires net | L'argent gagné sur les ventes, remise déjà enlevée |
| Quantité livrée | Le nombre de caisses livrées |
| Marge brute | Ce qui reste du chiffre d'affaires une fois le coût d'achat payé |
| Taux de marge | La marge, en pourcentage du chiffre d'affaires |
| Nombre de bons | Le nombre de livraisons faites |
| Panier moyen | Le chiffre d'affaires moyen d'une livraison |
| Taux de retour | La part des caisses retournées par les clients |

Une règle simple à retenir : **un chiffre total (comme le chiffre
d'affaires) s'additionne**, mais **un pourcentage (comme un taux) ne
s'additionne jamais** ; il se recalcule sur les totaux.

## 7. D'où viennent les données

Les données sont simulées sur deux années complètes (2025 et 2026), ce qui
donne 23 149 lignes de livraison, pour un chiffre d'affaires net de
1 768 280 250 FCFA.

## 8. Ce que le projet fait, et ce qu'il ne fait pas

**Il couvre** : les livraisons de boissons, sur 2 ans, pour les 3 dépôts,
avec un tableau de bord Power BI.

**Il ne couvre pas** : la gestion des stocks, les achats, la comptabilité,
les ressources humaines. Ce n'est pas l'objet du cours.

## 9. Ce qu'on remet

- Ce cahier des charges.
- Les faits, les dimensions et les deux modèles (étoile et flocon).
- Le fichier Power BI, avec sa page de tableau de bord.
