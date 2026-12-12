# Bilan

## Ensemble

**Ce qui a bien marché**
- La répartition par domaine : chacun travaillait surtout dans ses propres
  fichiers, ce qui a limité les conflits.
- La robustesse : aucun cas cassé testé (config, highscores, images
  manquantes, générateur, touches au hasard) ne produit de traceback.
- Le cheat mode, qui a fait gagner beaucoup de temps pour tester les derniers
  niveaux, et qui servira à l'évaluateur.

**Ce qu'on ferait autrement**
- Tester le packaging dès la première semaine, comme prévu dans le planning :
  les problèmes de chemins, de double-clic et de highscores n'apparaissent
  qu'une fois packagé.
- Créer une branche avant chaque grosse modification, pour éviter les
  conflits sur `main`.
- Écrire des tests automatiques (pytest) au fur et à mesure, au lieu de tests
  à la main et de scripts jetables.
- Écrire nous-mêmes davantage de code au lieu de le déléguer à l'IA : c'est
  sur les parties écrites seuls qu'on a le plus appris.

## mben-mer

- **Bien marché** : le BFS et la structure des fantômes (un comportement de
  plus ne coûte qu'une petite sous-classe), la robustesse de la
  configuration, et le premier test du packaging, qui a révélé un vrai bug
  avant le rendu.
- **À refaire autrement** : extraire une classe dédiée au labyrinthe (grille,
  recherche de case libre, BFS) ; aujourd'hui, ce code est réparti entre
  `Level` et `Ghost`, avec un doublon.

## badekeul

- **Bien marché** : la couche de rendu (une fois `Image` et `Screen` en place,
  tous les écrans, le HUD et le texte se sont construits dessus sans toucher
  aux fonctions interdites), et les images de fond faites sur des coordonnées
  imposées, qui permettent au code d'écrire exactement dans les cadres.
- **À refaire autrement** : commencer le packaging plus tôt, et écrire les
  tests automatiques en même temps que le code.
