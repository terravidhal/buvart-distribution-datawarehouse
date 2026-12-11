# Questions probables à l'oral — pour se préparer (ne pas remettre)

Réponses courtes, à dire avec ses propres mots.

### 1. Qu'est-ce qu'un entrepôt de données ?
Un endroit unique où on range les données importantes d'une entreprise,
pour pouvoir les analyser facilement, sans toucher aux logiciels du
quotidien.

### 2. Pourquoi Buvart en avait besoin ?
Parce que ses chiffres étaient dispersés dans plusieurs fichiers, et que
faire un rapport prenait plusieurs jours.

### 3. Qu'est-ce qu'un fait ?
L'événement qu'on analyse. Ici, c'est la livraison d'un produit.

### 4. Qu'est-ce qu'une dimension ?
Un axe selon lequel on regarde les chiffres : le temps, le produit, le
client, le livreur, le dépôt.

### 5. Qu'est-ce que la granularité ?
Le niveau de détail d'une ligne de notre table. Chez nous, une ligne =
une ligne de bon de livraison.

### 6. Pourquoi avoir choisi ce niveau de détail, et pas le bon entier ?
Parce que c'est le niveau le plus fin disponible. On peut toujours
regrouper des lignes détaillées, mais on ne peut pas retrouver le détail
à partir d'un total.

### 7. Quelle différence entre le modèle en étoile et le modèle en flocon ?
L'étoile a une table de livraisons au centre et cinq dimensions autour,
sans lien entre elles. Le flocon sépare encore certaines dimensions en
plusieurs tables, pour éviter de répéter des informations.

### 8. Pourquoi avoir choisi l'étoile pour Power BI ?
Parce qu'elle est plus simple : moins de tables, moins de liaisons, donc
plus facile à construire et plus rapide à utiliser.

### 9. Pourquoi un taux (comme le taux de marge) ne s'additionne pas ?
Parce qu'un taux est déjà un rapport entre deux chiffres. Il faut toujours
le recalculer à partir des totaux, sinon le résultat est faux.

### 10. Comment avez-vous construit le tableau de bord ?
On a importé les fichiers de données dans Power BI, relié chaque
dimension à la table des livraisons, créé les chiffres à suivre, puis
construit les quatre pages du rapport.

### 11. Les données sont-elles réelles ?
Non, l'entreprise et toutes les données sont simulées pour l'exercice.
