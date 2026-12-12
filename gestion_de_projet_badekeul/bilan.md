# Bilan personnel — contribution de badekeul

**Ce qui a bien marché**
- La couche de rendu : une fois `Image` et `Screen` en place, tous les écrans,
  le HUD et le texte se sont construits dessus sans toucher aux fonctions
  interdites.
- Les images de fond faites sur des coordonnées imposées : le code écrit
  exactement dans les cadres prévus.
- La robustesse : aucun cas cassé testé (config, highscores, images
  manquantes, touches au hasard) ne produit de traceback.
- Le cheat mode, qui m'a fait gagner beaucoup de temps pour tester les
  derniers niveaux.

**Ce que je ferais autrement**
- Commencer le packaging plus tôt : le double-clic et le chemin des
  highscores ne posent problème qu'une fois packagé.
- Travailler sur des branches plutôt que directement sur `main`, pour limiter
  les conflits avec mon binôme.
- Écrire des tests automatiques (pytest) au fur et à mesure, au lieu de tests
  à la main et de scripts jetables.
- Écrire moi-même davantage de code au lieu de le déléguer à l'IA, pour mieux
  le maîtriser pendant la défense.
