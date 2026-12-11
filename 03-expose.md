## Slide: Buvart Distribution
- Construire un entrepôt de données pour suivre les ventes
- Projet Data Warehouse — MP5 SIGL
- NGUEA ELAME Marsile-Vidhal et KAMGANG SAKUE Ralph Braiton — 11 décembre 2026
Notes: Bonjour à tous. Nous présentons notre projet d'entrepôt de données pour Buvart Distribution, une entreprise fictive de distribution de boissons. Les données utilisées sont entièrement simulées.

## Slide: Le problème
- Les chiffres de Buvart sont dispersés dans plusieurs fichiers
- Faire un rapport prend plusieurs jours
- Impossible de comparer facilement deux années
Notes: Aujourd'hui, le chiffre d'affaires, les retours et les coûts sont chacun dans un fichier différent. Construire un rapport demande plusieurs jours de travail manuel, et il n'y a pas de vision simple sur deux ans.

## Slide: Ce que le projet doit faire
- Rassembler deux années de livraisons dans une seule table
- Avoir une seule façon de calculer chaque chiffre
- Regarder les ventes par temps, produit, client, livreur et dépôt
- Construire un tableau de bord dans Power BI
Notes: Le cahier des charges fixe quatre objectifs simples : centraliser les données, les calculer d'une seule façon, les analyser selon cinq axes, et les présenter dans Power BI.

## Slide: Le fait et la granularité
- Le fait analysé : la livraison d'un produit
- Une ligne = une ligne d'un bon de livraison
- Un bon de 3 produits donne 3 lignes
Notes: Le fait, c'est l'événement qu'on étudie : ici, la livraison d'un produit. Chaque ligne de notre table représente une ligne de bon de livraison, avec son produit, sa quantité, son prix et sa remise.

## Slide: Les cinq dimensions
- Temps : la date de la livraison
- Produit : le produit livré
- Client : le client livré
- Livreur : qui a livré
- Dépôt : d'où part la livraison
Notes: Une dimension est un axe selon lequel on regarde les chiffres. Nous en avons retenu cinq : le temps, le produit, le client, le livreur et le dépôt.

## Slide: Les chiffres qu'on suit
- Chiffre d'affaires net et quantité livrée
- Marge brute et taux de marge
- Nombre de bons et panier moyen
Notes: Ces six chiffres répondent aux questions posées dans le cahier des charges. Le chiffre d'affaires s'additionne sans problème, mais un taux comme le taux de marge se recalcule toujours sur les totaux, il ne s'additionne jamais.

## Slide: Le modèle en étoile
- La table des livraisons au centre
- Les cinq dimensions autour
- C'est ce modèle qu'on utilise dans Power BI
Image: schemas/etoile.png
Notes: Le modèle en étoile place la table des livraisons au centre, entourée des cinq dimensions. C'est un modèle simple, avec peu de liaisons, donc rapide à interroger dans Power BI.

## Slide: Le modèle en flocon
- Les produits rangés par catégorie puis par famille
- Les dépôts rangés par ville puis par région
- Montre qu'on sait aussi construire ce modèle
Image: schemas/flocon.png
Notes: Le modèle en flocon reprend la même idée, mais sépare encore les dimensions produit et dépôt en plusieurs tables. C'est plus de tables et de liaisons ; nous avons choisi l'étoile pour Power BI, plus simple.

## Slide: Le tableau de bord Power BI
- Les données sont importées puis reliées entre elles
- Une page : chiffres clés, chiffre d'affaires par mois, par dépôt, par famille
- Démonstration en direct
Notes: Dans Power BI, nous avons importé les données, créé les liaisons entre les dimensions et la table des livraisons, puis construit les sept chiffres et la page du rapport. Nous allons maintenant le montrer en direct.

## Slide: Résultats et conclusion
- 23 149 lignes de livraison, sur deux ans
- Chiffre d'affaires net : 1 768 280 250 FCFA
- Dépôt de Douala : la moitié du chiffre d'affaires
- Un entrepôt de données simple, qui répond aux questions posées
Notes: Sur les deux années simulées, l'entrepôt contient 23 149 lignes de livraison pour un chiffre d'affaires net de 1 768 280 250 FCFA, dont la moitié pour le dépôt de Douala. Ce projet montre qu'un entrepôt de données simple, bien pensé, suffit à répondre aux questions d'une entreprise. Merci de votre attention.
