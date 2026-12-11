# Lisez-moi — version simple, Buvart Distribution

## Ce qu'on remet au professeur

- **`Dossier-Buvart-Distribution.docx`** — le document écrit (cahier des
  charges, faits, dimensions, les deux modèles). Avant d'imprimer : compléter
  le groupe et la date sur la page de garde, et mettre à jour la table des
  matières si besoin.
- **`Expose-Buvart-Distribution.pptx`** — les diapositives de l'oral.
  Compléter les noms du groupe et la date sur la première diapo.
- **`powerbi\Buvart_Etoile.pbix`** (à construire avec le guide ci-dessous),
  avec ses 4 pages, et son export PDF en secours.

## Ce qu'on garde pour nous

- **`01-cahier-des-charges.md`** et **`02-faits-dimensions-modeles.md`** —
  le contenu du Word, à lire pour bien comprendre avant l'oral.
- **`03-expose.md`** — le contenu des diapositives, avec les notes de
  l'orateur : ce qu'il faut dire pour chaque diapo.
- **`04-questions-oral.md`** — pour s'entraîner aux questions du
  professeur. Pas à remettre.
- **`05-guide-powerbi.md`** — les étapes pour construire le fichier Power
  BI, du premier import jusqu'à la démonstration. Pas à remettre.
- **`ressources\`** — les 6 fichiers CSV à importer dans Power BI (les
  mêmes que dans `livrables\donnees\`, copiés ici pour les avoir sous la
  main pendant le guide).

## Pour régénérer les fichiers après une modification

```
cd livrables_debutants/outils
python build_office_debutant.py
```
