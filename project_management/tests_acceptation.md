# Tests d'acceptation

« Après correction » indique un bug trouvé par le test, puis corrigé (voir
[`problemes_rencontres.md`](problemes_rencontres.md)).

## Configuration

| Cas testé | Résultat attendu | Résultat |
|---|---|---|
| Fichier absent | Message, configuration par défaut | ✅ |
| JSON invalide | Message avec ligne et colonne, configuration par défaut | ✅ |
| Racine `42` ou `[1, 2]` | Message, configuration par défaut | ✅ (après correction) |
| Commentaire `#` indenté | Ignoré | ✅ |
| `"lives": true` | Refusé (booléen), valeur par défaut | ✅ |
| Valeur hors bornes | Message, valeur par défaut | ✅ |
| Clé manquante / inconnue | Message, valeur par défaut / clé ignorée | ✅ |
| Moins de 10 niveaux | Complété avec les niveaux par défaut | ✅ |
| Niveau invalide dans la liste | Niveau ignoré avec son numéro dans le message | ✅ |
| Labyrinthe plus grand que 28 | Refusé par le parsing, ou retour au menu sans traceback | ✅ |

## Fantômes et gameplay

| Cas testé | Résultat attendu | Résultat |
|---|---|---|
| Fantôme sur la case de Pac-Man | Pas de crash, fantôme immobile | ✅ |
| Cible hors grille ou dans le « 42 » | Ramenée à la case libre la plus proche | ✅ |
| Pincer (3 positions connues) | Cibles `(10, 5)`, `(6, 2)`, `(7, 7)` | ✅ |
| Contact avec un fantôme | Une seule vie perdue, tout le monde replacé | ✅ |
| Pacgums demandées > cases libres | Toutes les cases remplies, message | ✅ |
| Super-pacgum | Fantômes mangeables, clignotement à la fin, retour à la normale | ✅ |
| Fantôme mangeable | S'éloigne de Pac-Man | ✅ |
| Fantôme mangé | Retour au coin, attente avant de repartir | ✅ |
| Fantôme en attente | Clignote, ne peut pas tuer Pac-Man | ✅ |
| Début de niveau | Fantômes relâchés à 1, 2, 4 et 5 secondes | ✅ |
| Patroller sans Pac-Man proche | Fait le tour des quatre coins | ✅ |
| Patroller entre ses deux seuils | Garde sa décision, pas d'oscillation | ✅ |
| Vitesse des fantômes | 24 images par case au niveau 1, une de moins par niveau, jamais moins de 16 | ✅ (après correction) |
| Enchaînement des niveaux | Les 10 niveaux joués, victoire après le dernier | ✅ (après correction) |
| Dernière pacgum mangée | Ses points comptés avant le niveau suivant | ✅ (après correction) |
| Chrono à zéro | Une vie perdue, tout le monde replacé, chrono relancé | ✅ |

## Rendu, menus et HUD

| Cas testé | Résultat attendu | Résultat |
|---|---|---|
| Labyrinthes de 14×10 à 28×28 | Tous affichés entre les deux panneaux HUD, sans débordement | ✅ |
| Image manquante ou corrompue | Message avec le chemin, sortie propre | ✅ (après correction) |
| Caractère hors ASCII dans un texte | Affiché comme `?` | ✅ |
| Navigation flèches / WASD / ZQSD dans chaque menu | Ligne sélectionnée en jaune, Entrée valide | ✅ |
| Pause | Chrono arrêté ; Échap reprend la partie | ✅ |
| HUD | Score, meilleur score, vies, niveau, temps, pacgums restantes à jour à chaque image | ✅ |
| Plus de 4 vies | Une icône et « xN » | ✅ |

## Highscores et écran de fin

| Cas testé | Résultat attendu | Résultat |
|---|---|---|
| Fichier absent | Liste vide, sans message, fichier créé à la première sauvegarde | ✅ |
| JSON invalide ou mauvaise forme | Message, liste vide | ✅ |
| Entrée invalide (score négatif, booléen, nom trop long) | Entrée ignorée | ✅ |
| Plus de 10 scores | Seuls les 10 meilleurs gardés, tri décroissant | ✅ |
| Deux scores égaux | Le plus ancien reste devant | ✅ |
| Score au-dessus de 99 999 999 | Plafonné partout (fin, fichier, HUD) | ✅ |
| Sauvegarde impossible (droits) | Message, pas de plantage | ✅ |
| Nom vide ou que des espaces | Entrée ne fait rien | ✅ |
| Nom de plus de 10 caractères | Saisie bloquée à 10 | ✅ |
| Échap sur l'écran de fin | Retour sans sauvegarder | ✅ |

## Cheat mode

| Cas testé | Résultat attendu | Résultat |
|---|---|---|
| Invincible | Pas de vie perdue par un fantôme, fantômes mangeables toujours mangeables, chrono toujours mortel | ✅ (après correction) |
| Fantômes figés | Fantômes et leurs minuteurs arrêtés | ✅ |
| Vitesse | Pac-Man deux fois plus rapide, aucune pacgum sautée | ✅ |
| Temps infini | Chrono arrêté | ✅ |
| +1 vie, niveau suivant | Appliqués une fois, remis à zéro pour une nouvelle partie | ✅ |
| « CHEAT ON » | Affiché dès qu'une triche est active | ✅ |

## Parcours complets

| Parcours testé | Résultat attendu | Résultat |
|---|---|---|
| `make run` : menu → partie → 10 niveaux → victoire → nom → highscores | Tout s'enchaîne, score final sauvegardé et affiché | ✅ (après correction du dernier niveau) |
| Perdre toutes les vies | Écran de fin « perdu », score proposé au top 10 | ✅ |
| Pause → triche → reprise | Triches appliquées immédiatement, chrono arrêté pendant la pause | ✅ |
| Nouvelle partie après une partie finie | Score, vies et niveau remis à zéro, triches activées gardées | ✅ |
| Erreur du générateur ou image manquante en cours de partie | Message, retour au menu principal | ✅ |
| 30 tailles de labyrinthe différentes (test automatique) | Toutes les cases accessibles, affichage correct | ✅ |
| Touches au hasard pendant 60 000 images (test automatique) | Aucun plantage | ✅ |

## Outils et packaging

| Cas testé | Résultat |
|---|---|
| `make lint` (flake8 + mypy) | ✅ 0 erreur |
| `make lint-strict` | ✅ 0 erreur |
| `make run` avec une autre config (`CONFIG=`) | ✅ |
| `make package` : exécutable + `config.json` + `HOW_TO_PLAY.txt` + zip | ✅ |
| Exécutable lancé depuis la racine du projet | ✅ |
| Exécutable lancé depuis un autre dossier | ✅ (après correction des chemins) |
| Jeu packagé sans argument : lit le `config.json` à côté de lui | ✅ |
| Jeu packagé : lit le `highscore.json` à côté de lui | ✅ |
| Jeu packagé : score sauvegardé, toujours là au lancement suivant | À faire |
| Build et lancement sur une machine Linux de 42 | À faire |
