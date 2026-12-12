# Choix techniques et leurs raisons

## Configuration et labyrinthe (mben-mer)

| Choix | Alternative écartée | Raison |
|---|---|---|
| Validation de la config par un **dictionnaire de règles** (`RULES`) | Pydantic | Le sujet demande de **remplacer** une valeur invalide par une valeur par défaut ; Pydantic est conçu pour **rejeter**. Le dictionnaire est plus simple à expliquer, et ajouter une clé tient en une ligne. |
| Une valeur invalide donne un **message + valeur par défaut** | Arrêter le programme | Exigence du sujet (chapitre V.3) : jamais de traceback, on continue. |
| Fichier de config illisible : **configuration par défaut** | Arrêt du programme | Cohérent avec le reste du parsing : un fichier manquant revient à toutes les valeurs manquantes. |
| **Un niveau créé à la fois** | Créer les 10 niveaux au démarrage | Démarrage plus rapide, erreur du générateur gérée au bon moment, nouvelle partie possible. |
| `try/except Exception` autour du générateur | Ne rien protéger | Le package vient d'un autre groupe, n'a aucun `raise` documenté, et sera réinstallé tel quel à l'évaluation. |

## Fantômes et mécanique de jeu (mben-mer)

| Choix | Alternative écartée | Raison |
|---|---|---|
| **Classe abstraite `Ghost`**, une sous-classe par comportement | Un BFS par fantôme | Seule la cible change d'un fantôme à l'autre (patron *template method*) : le BFS, la correction des cibles et le déplacement sont écrits une seule fois. |
| **Cibles différentes** pour chaque fantôme | Interdire aux fantômes les cases déjà prises par les autres | Interdire des cases bloque les fantômes dans les couloirs (le joueur n'a que deux voisins). Varier la cible répartit les fantômes sans ce risque. |
| Deux seuils de distance pour les fantômes qui changent de mode | Un seul seuil | Avec un seuil unique, le fantôme oscille sur place à la limite (hystérésis). |
| Collisions sur la **position à l'écran** | Comparer les cases logiques | Les positions logiques changent d'un coup à la fin d'un pas : collisions trop tôt, ou croisements non détectés. |
| Pacgums tirées avec `random.Random().sample` | `random.choice` en boucle, module `random` global | `sample` évite les doublons ; une instance propre n'est pas réinitialisée par le générateur de labyrinthe (qui appelle `random.seed`). |
| Pacgums stockées dans un **`set` de positions** | Un objet par pacgum | Une pacgum n'a ni état ni comportement ; le `set` rend la recherche et la suppression immédiates. |
| Mode mangeable géré **par chaque fantôme** | Géré par le niveau | Un objet ne doit pas modifier l'état interne d'un autre ; le niveau ne fait que déclencher le mode. |

## Rendu et mise en page (badekeul)

| Choix | Alternative écartée | Raison |
|---|---|---|
| Couche de rendu **à nous** (`Image`, `Screen`) qui ne manipule que des pixels | Appeler directement les fonctions de dessin de pygame | Règle du sujet : seules les fonctions qui ont un équivalent MLX sont autorisées. `Screen` correspond à une image MLX, `Image` à une image chargée depuis un fichier. |
| **Redimensionnement fait à la main** (plus proche voisin, facteur non entier) | `pygame.transform.scale` | Pas d'équivalent MLX. Une petite irrégularité des pixels est acceptée. |
| **Fenêtre fixe 1280×768** | Fenêtre redimensionnable | La MLX ne gère pas le redimensionnement avec proportions, et les images des menus ont une taille fixe. 768 de haut pour que la marge et le labyrinthe tiennent. |
| **Deux panneaux HUD de 200 px**, labyrinthe centré entre les deux | HUD au-dessus ou en dessous | L'écran est en 16:9 et les labyrinthes sont presque carrés : l'espace sur les côtés était perdu. Le sujet demande un HUD toujours visible. |
| **Taille de case libre** : le plus grand entier qui tient | Agrandir par facteur entier | Le labyrinthe garde toujours à peu près la même taille à l'écran, sans saut entre deux tailles. |
| **Sprite = 62 % de la case** | Sprite qui remplit la case | À 89 %, les sprites semblaient toucher les murs de 1 pixel. |
| **Case minimum de 26 px** (16 / 0,62) | Laisser rétrécir les sprites | Un sprite plus petit que 16 px serait déformé. Cela limite les labyrinthes à 28×28, borne reprise dans le parsing. |
| **Police bitmap** : une planche PNG de caractères ASCII | `pygame.font` | Pas d'équivalent MLX (la MLX n'a qu'une seule taille de texte), et le rendu pixel art va avec le jeu. |
| **Couleur dans l'image** (une planche blanche, une jaune) | Recolorer le texte au dessin | Plus simple : dessiner du texte revient à copier des pixels. |
| **Une `Font` par taille**, regroupées dans une classe `Fonts` | Un dictionnaire de polices | Le redimensionnement est lent, donc fait une seule fois au chargement. Une classe permet à mypy de repérer une faute de frappe dans un nom. |

## Highscores, partie et triches (badekeul)

| Choix | Alternative écartée | Raison |
|---|---|---|
| Highscores en **liste de (nom, score)** | Dictionnaire nom → score | Le même nom peut apparaître deux fois. Tri stable : à score égal, le plus ancien reste devant. |
| **Score maximum 99 999 999** | Pas de limite | Le cadre affiche 24 caractères. Comme sur les bornes d'arcade, le compteur s'arrête. Appliqué partout : fichier, écran de fin, HUD. |
| **Chemin fixe** du fichier de highscores | Clé `highscore_filename` dans la config | Le sujet ne fait que la suggérer. Un chemin fixe évite de perdre les scores en changeant de config. |
| Saisie du nom avec **`event.key`** | `event.unicode` | Correspond aux codes de touches de la MLX. SDL2 traduit la rangée des chiffres AZERTY. |
| Chrono **compté en images** (60 par seconde) | Horloge système | La pause arrête le chrono sans code en plus, et il n'y a besoin que de la boucle MLX. |
| Fin du chrono : **une vie perdue**, tout le monde replacé, chrono relancé | Partie perdue directement | Le sujet laisse le choix. Plus juste pour le joueur. |
| Triches dans une **classe d'état** (`Cheats`) lue par le niveau | Variables globales | Règle « tout en classes ». Le menu modifie l'état, le niveau le lit à chaque image. |
| Triche vitesse = **Pac-Man mis à jour 2 fois par image** | Diminuer son `MOVE_DELAY` | Changer le délai en plein pas peut bloquer Pac-Man (le test est `==`). Manger les pacgums est fait dans la même boucle, rien n'est sauté. |
| Highscores **sauvegardés même avec les triches** | Les désactiver | L'évaluateur doit pouvoir tester tout le parcours rapidement. |
| Fantôme en attente **atténué** (couleurs × 0,45) qui clignote | Le faire disparaître, ou le passer en blanc | Il reste visible même figé. Le blanc veut déjà dire « mangeable ». |
| Accélération des fantômes avec un **plancher de 16 images par case** | Pas de limite, ou 14 | Les fantômes restent toujours plus lents que Pac-Man (14 images par case). |
| Image manquante : **`OSError` avec le chemin**, message, sortie propre | Laisser planter | Jamais de traceback. Pendant un niveau, retour au menu principal. |

## Packaging (les deux)

| Choix | Alternative écartée | Raison |
|---|---|---|
| **Un seul exécutable** PyInstaller qui embarque les images | Un dossier avec tous les fichiers | Plus simple à télécharger et à lancer. |
| Jeu packagé sans argument : **`config.json` à côté de l'exécutable** | Exiger l'argument, ou une config cachée dans l'exécutable | Le joueur peut lancer par double-clic et modifier la config. `python3 pac-man.py config.json` ne change pas. |
| **Highscores à côté de l'exécutable** | Dans le dossier de PyInstaller (`_MEIPASS`) | `_MEIPASS` est un dossier temporaire recréé à chaque lancement : les scores seraient perdus. |
