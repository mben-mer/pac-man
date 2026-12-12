# Bilan personnel — contribution de mben-mer

**Ce qui a bien marché**
- Le BFS et la structure des fantômes : un comportement de plus ne coûte
  qu'une petite sous-classe.
- La robustesse de la configuration : aucun des cas cassés testés ne produit
  de traceback.
- Le test du packaging, qui a révélé un vrai bug avant le rendu.

**Ce que je ferais autrement**
- Tester le packaging dès la première semaine, comme prévu dans le planning.
- Créer une branche avant chaque grosse modification, pour éviter les
  conflits sur `main`.
- Extraire une classe dédiée au labyrinthe (grille, recherche de case libre,
  BFS) : aujourd'hui, ce code est réparti entre `Level` et `Ghost`, avec un
  doublon.
- Écrire moi-même davantage de code au lieu de le déléguer à l'IA : c'est sur
  les parties que j'ai écrites seul que j'ai le plus appris.
