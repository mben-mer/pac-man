# Problèmes rencontrés et solutions

## Fantômes et configuration (mben-mer)

### Coordonnées inversées

`is_open` déballait les clés de `WALLS` en `(dy, dx)` alors qu'elles sont en
`(dx, dy)`, et le BFS mélangeait `(x, y)` et `(y, x)`. Les fantômes bougeaient
de façon incohérente, sans planter.
**Solution** : convention unique `(x, y)` partout, seul l'accès à la grille
s'écrit `grid[y][x]`. Test sur une grille non carrée.

### Crashs du fantôme sur sa cible

`IndexError` quand le fantôme était déjà sur Pac-Man (chemin d'un seul
élément), `KeyError` quand la cible était inaccessible.
**Solution** : trois cas explicites dans `choose_step` (pas de chemin, déjà
arrivé, cas normal) et liste vide renvoyée par le BFS.

### Collisions incorrectes

Le jeu s'arrêtait sans contact visible, ou les entités se traversaient.
**Solution** : comparer les positions réellement dessinées
(`screen_pos`, `touches`), avec un seuil réglable.

### Configs qui plantaient

Un fichier contenant `42` ou `[1, 2]` provoquait une traceback, et le code
continuait après une erreur de lecture (`UnboundLocalError`).
**Solution** : données vidées au départ et remplies seulement en cas de succès,
`return` dans chaque cas d'erreur, message « using default configuration ».

## Rendu et interface (badekeul)

### Fonctions pygame interdites

Beaucoup de fonctions pratiques de pygame (`transform.scale`, `font`,
`draw.rect`, `key.get_pressed`…) n'ont pas d'équivalent dans la MiniLibX, et
le sujet les interdit.
**Solution** : une couche de rendu qui ne fait que copier des pixels
(`Image`, `Screen`), un redimensionnement écrit à la main et une police
bitmap. Chaque nouvelle fonction pygame est vérifiée avant d'être utilisée.

### Labyrinthe qui changeait brutalement de taille

Avec un agrandissement par facteur entier, un labyrinthe 15×15 s'affichait
à 390 px alors qu'un 14×14 en faisait 728.
**Solution** : taille de case calculée librement (`(zone - 1) // nombre de
cases`, le `- 1` garde la place du dernier mur), sprites redimensionnés à
62 % de la case.

### Sprites collés aux murs

Les sprites 16×16 n'ont pas de bord transparent : à 89 % de la case, ils
semblaient toucher les murs.
**Solution** : ratio ramené à 62 %, et taille de case minimum pour ne jamais
rétrécir un sprite sous 16 px.

### Police lente à charger

Redimensionner la planche de caractères à chaque affichage ralentissait les
menus.
**Solution** : une `Font` créée une fois par taille au démarrage, partagée par
tous les écrans via `Fonts`.

## Bugs trouvés en branchant nos deux parties

Ces bugs n'apparaissaient qu'une fois le code des deux membres réuni.

### Dernier niveau jamais joué

La victoire était déclarée un niveau trop tôt (`len(...) - 1`), puis le jeu
tentait de charger un niveau inexistant (`return` manquant).
**Solution** : victoire quand `index >= len(levels)` suivie d'un `return`, et
`if not self.load_level(): return`.

### Points de la dernière pacgum perdus

Le score du niveau était recopié dans la partie avant la mise à jour du
niveau : en mangeant la dernière pacgum, le niveau se terminait et ses points
n'étaient jamais comptés.
**Solution** : `Game` recopie le score et les vies juste après
`level.update()`.

### Invincible contre fantômes mangeables

Avec la triche invincible, les fantômes mangeables ne pouvaient plus être
mangés : le test de l'invincibilité court-circuitait tout le contact.
**Solution** : l'invincibilité ne bloque que la perte de vie
(`elif not self.cheats.invincible`).

### Accélération des fantômes sans effet

L'accélération par niveau était appliquée aux fantômes du niveau qui se
terminait, qui étaient ensuite remplacés : elle ne servait à rien.
**Solution** : `increase_difficulty(index)` appelée sur les nouveaux fantômes
dans `Level.__init__`, en repartant de la valeur de la classe pour ne pas
accumuler.

### Pacgums toujours placées au même endroit

Le générateur de labyrinthe appelle `random.seed` : en utilisant le module
`random` global, les pacgums dépendaient de la seed du labyrinthe.
**Solution** : une instance `random.Random()` propre au niveau.

### Labyrinthe par défaut trop grand pour l'écran

Les bornes du parsing autorisaient des tailles que le rendu ne pouvait pas
afficher.
**Solution** : bornes ramenées à 14..28, et niveaux par défaut progressifs
de 14×10 à 17×17.

## Packaging

### Images introuvables dans l'exécutable (mben-mer)

Lancé depuis un autre dossier, l'exécutable PyInstaller cherchait
`assets/menu/header_main.png` dans le dossier courant.
**Solution** : chemins construits à partir d'un dossier de base absolu
(`sys._MEIPASS` dans l'exécutable, racine du projet sinon).

### Jeu packagé impossible à lancer par double-clic (badekeul)

`pac-man.py` exige un argument, qu'un double-clic ne donne pas : le jeu
affichait le message d'usage et se fermait.
**Solution** : jeu packagé sans argument, on lit le `config.json` à côté de
l'exécutable (`sys.executable`).

### Highscores perdus à chaque lancement du paquet (badekeul)

Le fichier était dans `_MEIPASS`, un dossier temporaire recréé à chaque
lancement.
**Solution** : un dossier de données séparé (`DATA_DIR`), à côté de
l'exécutable, pour les fichiers écrits par le jeu.

## Conflits Git

| Date | Conflit | Résolution |
|---|---|---|
| 17 – 18 nov. | Restructuration du projet : le point d'entrée passe de `src/app.py` à `pac-man.py` alors que `src/app.py` avait été modifié de l'autre côté | Nouvelle version gardée, changements reportés, jeu relancé, binôme prévenu |
| 18 nov., 27 nov., 1er déc. | Gros merges (commits « Merge branch 'main' ») après des modifications des deux côtés de `config.json`, `game.py`, `level.py`, `entities.py` | Vérification avec `git merge-tree`, fusion, jeu relancé, binôme prévenu |

**Leçon** : une branche par grosse modification aurait évité la plupart de
ces conflits.
