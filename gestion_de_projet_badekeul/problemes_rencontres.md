# Problèmes rencontrés et solutions — contribution de badekeul

## Fonctions pygame interdites

Beaucoup de fonctions pratiques de pygame (`transform.scale`, `font`,
`draw.rect`, `key.get_pressed`…) n'ont pas d'équivalent dans la MiniLibX, et
le sujet les interdit.
**Solution** : une couche de rendu qui ne fait que copier des pixels
(`Image`, `Screen`), un redimensionnement écrit à la main et une police
bitmap. Chaque nouvelle fonction pygame est vérifiée avant d'être utilisée.

## Labyrinthe qui changeait brutalement de taille

Avec un agrandissement par facteur entier, un labyrinthe 15×15 s'affichait
à 390 px alors qu'un 14×14 en faisait 728.
**Solution** : taille de case calculée librement (`(zone - 1) // nombre de
cases`, le `- 1` garde la place du dernier mur), sprites redimensionnés à
62 % de la case.

## Sprites collés aux murs

Les sprites 16×16 n'ont pas de bord transparent : à 89 % de la case, ils
semblaient toucher les murs.
**Solution** : ratio ramené à 62 %, et taille de case minimum pour ne jamais
rétrécir un sprite sous 16 px.

## Police lente à charger

Redimensionner la planche de caractères à chaque affichage ralentissait les
menus.
**Solution** : une `Font` créée une fois par taille au démarrage, partagée par
tous les écrans via `Fonts`.

## Points de la dernière pacgum perdus

Le score du niveau était recopié dans la partie avant la mise à jour du
niveau : en mangeant la dernière pacgum, le niveau se terminait et ses points
n'étaient jamais comptés.
**Solution** : `Game` recopie le score et les vies juste après
`level.update()`.

## Dernier niveau et victoire

La victoire arrivait un niveau trop tôt, puis le jeu tentait de charger un
niveau qui n'existait pas (`return` manquant).
**Solution** : victoire quand `index >= len(levels)` suivie d'un `return`, et
`if not self.load_level(): return`. Trouvé en même temps que mon binôme
(voir le dossier commun).

## Invincible contre fantômes mangeables

Avec la triche invincible, les fantômes mangeables ne pouvaient plus être
mangés : le test de l'invincibilité court-circuitait tout le contact.
**Solution** : l'invincibilité ne bloque que la perte de vie
(`elif not self.cheats.invincible`).

## Accélération des fantômes sans effet

L'accélération par niveau était appliquée aux fantômes du niveau qui se
terminait, qui étaient ensuite remplacés : elle ne servait à rien.
**Solution** : `increase_difficulty(index)` appelée sur les nouveaux fantômes
dans `Level.__init__`, en repartant de la valeur de la classe pour ne pas
accumuler.

## Pacgums toujours placées au même endroit

Le générateur de labyrinthe appelle `random.seed` : en utilisant le module
`random` global, les pacgums dépendaient de la seed du labyrinthe.
**Solution** : une instance `random.Random()` propre au niveau.

## Conflits de merge

En travaillant à deux sur `main`, plusieurs pulls ont créé des conflits,
surtout quand l'un de nous touchait aux fichiers de l'autre.
**Solution** : commit local, `git fetch` puis `git merge-tree` pour voir les
conflits avant de fusionner, `git pull --no-rebase`, et une liste de mes
changements envoyée à mon binôme à chaque push.
