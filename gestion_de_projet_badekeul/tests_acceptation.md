# Tests d'acceptation — contribution de badekeul

## Rendu et mise en page

| Cas testé | Résultat attendu | Résultat |
|---|---|---|
| Labyrinthes de 14×10 à 28×28 | Tous affichés entre les deux panneaux HUD, sans débordement | ✅ |
| Labyrinthe plus grand que 28 | Refusé par le parsing, ou retour au menu sans traceback | ✅ |
| Image manquante ou corrompue | Message avec le chemin, sortie propre | ✅ (après correction) |
| Caractère hors ASCII dans un texte | Affiché comme `?` | ✅ |

## Menus et écrans

| Cas testé | Résultat attendu | Résultat |
|---|---|---|
| Navigation flèches / ZQSD dans chaque menu | Ligne sélectionnée en jaune, Entrée valide | ✅ |
| Échap dans la pause | Reprise de la partie | ✅ |
| Écran de fin, nom vide ou que des espaces | Entrée ne fait rien | ✅ |
| Écran de fin, nom de plus de 10 caractères | Saisie bloquée à 10 | ✅ |
| Écran de fin, Échap | Retour sans sauvegarder | ✅ |

## Highscores

| Cas testé | Résultat attendu | Résultat |
|---|---|---|
| Fichier absent | Liste vide, sans message, fichier créé à la première sauvegarde | ✅ |
| JSON invalide ou mauvaise forme | Message, liste vide | ✅ |
| Entrée invalide (score négatif, booléen, nom trop long) | Entrée ignorée | ✅ |
| Plus de 10 scores | Seuls les 10 meilleurs gardés, tri décroissant | ✅ |
| Deux scores égaux | Le plus ancien reste devant | ✅ |
| Score au-dessus de 99 999 999 | Plafonné partout (fin, fichier, HUD) | ✅ |
| Sauvegarde impossible (droits) | Message, pas de plantage | ✅ |

## Partie, HUD et triches

| Cas testé | Résultat attendu | Résultat |
|---|---|---|
| HUD | Score, meilleur score, vies, niveau, temps, pacgums restantes à jour à chaque image | ✅ |
| Plus de 4 vies | Une icône et « xN » | ✅ |
| Dernière pacgum mangée | Ses points comptés avant le niveau suivant | ✅ (après correction) |
| Chrono à zéro | Une vie perdue, tout le monde replacé, chrono relancé | ✅ |
| Pause | Chrono arrêté | ✅ |
| Invincible | Pas de vie perdue par un fantôme, fantômes mangeables toujours mangeables, chrono toujours mortel | ✅ (après correction) |
| Fantômes figés | Fantômes et leurs minuteurs arrêtés | ✅ |
| Vitesse | Pac-Man deux fois plus rapide, aucune pacgum sautée | ✅ |
| Temps infini | Chrono arrêté | ✅ |
| +1 vie, niveau suivant | Appliqués une fois, remis à zéro pour une nouvelle partie | ✅ |
| « CHEAT ON » | Affiché dès qu'une triche est active | ✅ |
| Test automatique : touches au hasard pendant 60 000 images | Aucun plantage | ✅ |

## Outils

| Cas testé | Résultat |
|---|---|
| `make lint` (flake8 + mypy) | ✅ 0 erreur |
| `make lint-strict` | ✅ 0 erreur |
| `make run` avec une autre config (`CONFIG=`) | ✅ |
| Jeu packagé lancé par double-clic | À faire |
