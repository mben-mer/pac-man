# Problèmes rencontrés et solutions — contribution de mben-mer

## Coordonnées inversées

`is_open` déballait les clés de `WALLS` en `(dy, dx)` alors qu'elles sont en
`(dx, dy)`, et le BFS mélangeait `(x, y)` et `(y, x)`. Les fantômes bougeaient
de façon incohérente, sans planter.
**Solution** : convention unique `(x, y)` partout, seul l'accès à la grille
s'écrit `grid[y][x]`. Test sur une grille non carrée.

## Crashs du fantôme sur sa cible

`IndexError` quand le fantôme était déjà sur Pac-Man (chemin d'un seul
élément), `KeyError` quand la cible était inaccessible.
**Solution** : trois cas explicites dans `choose_step` (pas de chemin, déjà
arrivé, cas normal) et liste vide renvoyée par le BFS.

## Images introuvables dans l'exécutable

Lancé depuis un autre dossier, l'exécutable PyInstaller cherchait
`assets/menu/header_main.png` dans le dossier courant.
**Solution** : chemins construits à partir d'un dossier de base absolu
(`sys._MEIPASS` dans l'exécutable, racine du projet sinon).

## Collisions incorrectes

Le jeu s'arrêtait sans contact visible, ou les entités se traversaient.
**Solution** : comparer les positions réellement dessinées
(`screen_pos`, `touches`), avec un seuil réglable.

## Configs qui plantaient

Un fichier contenant `42` ou `[1, 2]` provoquait une traceback, et le code
continuait après une erreur de lecture (`UnboundLocalError`).
**Solution** : données vidées au départ et remplies seulement en cas de succès,
`return` dans chaque cas d'erreur, message « using default configuration ».

## Dernier niveau jamais joué

La victoire était déclarée un niveau trop tôt (`len(...) - 1`), puis le jeu
tentait de charger un niveau inexistant.
**Solution** : condition `index >= len(levels)` suivie d'un `return`.

## Conflit de merge

Après la restructuration du projet, un conflit est apparu dans `src/app.py`
(le point d'entrée avait été déplacé dans `pac-man.py`, mon binôme avait
modifié l'ancien).
**Solution** : conservation de la nouvelle version, vérification que le jeu se
lance, puis information du binôme. Leçon retenue : créer une branche avant
toute grosse modification.
