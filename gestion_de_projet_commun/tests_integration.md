# Tests d'intégration (partie complète)

Les tests propres à chaque partie sont dans `tests_acceptation.md` de chaque
dossier personnel. Ici : les parcours complets, qui touchent nos deux parties.

| Parcours testé | Résultat attendu | Résultat |
|---|---|---|
| `make run` : menu → partie → 10 niveaux → victoire → nom → highscores | Tout s'enchaîne, score final sauvegardé et affiché | ✅ (après correction du dernier niveau) |
| Perdre toutes les vies | Écran de fin « perdu », score proposé au top 10 | ✅ |
| Pause → triche → reprise | Triches appliquées immédiatement, chrono arrêté pendant la pause | ✅ |
| Nouvelle partie après une partie finie | Score, vies et niveau remis à zéro, triches activées gardées | ✅ |
| Config cassée (fichier absent, JSON invalide, valeurs hors bornes) | Messages, valeurs par défaut, le jeu démarre | ✅ |
| Erreur du générateur de labyrinthe ou image manquante en cours de partie | Message, retour au menu principal | ✅ |
| 30 tailles de labyrinthe différentes | Toutes les cases accessibles, affichage correct | ✅ |
| Touches au hasard pendant 60 000 images (test automatique) | Aucun plantage | ✅ |
| `make lint` / `make lint-strict` sur tout le projet | 0 erreur | ✅ |
| Exécutable lancé depuis un autre dossier | Images trouvées | ✅ |
| Exécutable lancé par double-clic, highscores conservés | Fonctionne sans argument | À faire |
| Build et lancement sur Linux (machine de l'école) | Fonctionne | À faire |
