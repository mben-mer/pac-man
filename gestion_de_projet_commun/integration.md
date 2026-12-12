# Intégration, conflits et bugs trouvés à deux

## Méthode Git

1. Travail sur `main`, chacun surtout dans ses propres fichiers.
2. Commit local avant de récupérer le travail de l'autre.
3. `git fetch`, puis `git merge-tree` pour voir les conflits avant de
   fusionner.
4. `git pull --no-rebase` (merge plutôt que rebase, pour ne pas réécrire
   l'historique partagé).
5. Lancer le jeu et `make lint` après chaque merge.
6. Prévenir l'autre avec la liste des changements, surtout quand on a touché
   à ses fichiers.

## Conflits rencontrés

| Date | Conflit | Résolution |
|---|---|---|
| 17 – 18 nov. | Restructuration du projet : le point d'entrée passe de `src/app.py` à `pac-man.py` alors que `src/app.py` avait été modifié de l'autre côté | Nouvelle version gardée, changements reportés, jeu relancé |
| 18 nov., 27 nov., 1er déc. | Gros merges (commits « Merge branch 'main' ») après des modifications des deux côtés de `config.json`, `game.py`, `level.py`, `entities.py` | Vérification avec `git merge-tree`, fusion, jeu relancé, binôme prévenu |

**Leçon** : une branche par grosse modification aurait évité la plupart de
ces conflits.

## Bugs trouvés à l'intégration

Ces bugs n'apparaissaient qu'une fois nos deux parties branchées ensemble.

| Bug | Cause | Correction |
|---|---|---|
| Dernier niveau jamais joué | Victoire déclarée à `len(levels) - 1`, `return` manquant | `index >= len(levels)` puis `return` |
| Points de la dernière pacgum perdus | Score recopié avant la mise à jour du niveau | Recopie après `level.update()` |
| Accélération des fantômes sans effet | Appliquée aux fantômes du niveau terminé | Appelée dans `Level.__init__` sur les nouveaux fantômes |
| Invincible empêchait de manger les fantômes | Le test d'invincibilité couvrait tout le contact | Ne bloque que la perte de vie |
| Pacgums toujours au même endroit | Le générateur réinitialise le hasard global | `random.Random()` propre au niveau |
| Labyrinthe par défaut trop grand pour l'écran | Bornes du parsing différentes des limites du rendu | Bornes ramenées à 14..28 |
