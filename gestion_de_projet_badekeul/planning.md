# Planning : prévu et réalisé — contribution de badekeul

## Ma partie du planning commun

Le planning global (6 semaines) est dans
[`../gestion_de_projet_commun/planning.md`](../gestion_de_projet_commun/planning.md).
Ma part : tout ce que le joueur voit (rendu, écrans, texte, HUD) et ce qui
entoure la partie (highscores, score, chrono, triches).

| Semaine | Objectif prévu pour moi |
|---|---|
| 1 | Fenêtre, affichage du labyrinthe, Pac-Man qui bouge |
| 2 | Sprites, animation, mise en page |
| 3 | Texte à l'écran, menus, highscores |
| 4 | Écran de fin avec saisie du nom, HUD |
| 5 | Score, chrono, cheat mode, robustesse |
| 6 | Makefile, packaging, README |

## Réalisé (ma partie)

| Date | Réalisé |
|---|---|
| 29 oct. | Premier commit : fenêtre et premiers tests pygame |
| 8 nov. | Couche de rendu « façon MLX » (`Image`, `Screen`), affichage des sprites, mise en page avec HUD latéral, animation de Pac-Man, version de Python pour uv |
| 13 nov. | Liste des tâches (`TO_DO.md`) |
| 18 nov. | Écran d'instructions, police bitmap (planche de caractères) |
| 22 nov. | Highscores (fichier, validation, top 10), écran des highscores, écran de fin avec saisie du nom, polices de couleur |
| 27 nov. | Panneaux HUD pendant la partie, suppression du bandeau d'aide des menus |
| 29 nov. | Score et chrono du niveau, valeurs du HUD, correction de la victoire au dernier niveau |
| 1er déc. | Menu de triche (6 options), Échap pour reprendre depuis la pause, vies en « xN » au-delà de 4, sprites clignotants des fantômes, flake8 et mypy propres, docstrings, ZQSD, chargement d'images sans plantage, nouvel écran d'instructions |
| 4 déc. | `Makefile`, vitesse des fantômes par niveau corrigée, config nettoyée, bannière pygame masquée |
| 12 déc. | Correction du hasard des pacgums (`random.Random()`), niveaux par défaut progressifs, config ajustée, dossier de gestion de projet |

## Écarts entre prévu et réel

- **Le rendu a pris plus de temps que prévu.** La règle d'équivalence MLX
  interdit `pygame.transform` et `pygame.font` : il a fallu écrire moi-même le
  redimensionnement des sprites et un système de police bitmap. En échange, le
  code se porterait directement sur la MLX.
- **La mise en page a été refaite une fois.** Une première version agrandissait
  les sprites par facteur entier : passer d'un labyrinthe 14×14 à 15×15 faisait
  tomber sa taille de 728 à 390 pixels. La taille de case est maintenant
  calculée librement, et le labyrinthe remplit toujours l'écran.
- **Le HUD est arrivé en semaine 5 au lieu de la semaine 4**, parce qu'il
  dépendait du score et du chrono, qui ont été faits juste après.
- **Le cheat mode n'était pas détaillé au départ.** Il est devenu un menu
  complet à six options, utile aussi pour tester vite et pour l'évaluateur.
- **Le packaging est en retard** : il reste à le rendre lançable par double-clic
  et à garder les highscores à côté de l'exécutable (voir `risques.md`).
