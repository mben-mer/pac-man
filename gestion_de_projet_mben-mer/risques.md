# Analyse des risques — contribution de mben-mer

| Risque | Probabilité | Impact | Mesure prise | État |
|---|---|---|---|---|
| Packaging qui ne fonctionne pas sur la plateforme | Moyenne | Élevé | Build de test, puis lancement depuis un autre dossier | Traité sur Mac ; à valider sur Linux |
| Package de labyrinthe d'un autre groupe défaillant | Moyenne | Élevé | Analyse complète du package, `try/except`, validation des tailles dans le parsing | Traité |
| Traceback pendant la défense (config modifiée) | Élevée | Élevé | Tests sur une série de configs cassées | Traité |
| Conflits Git en travaillant à deux | Élevée | Moyen | Travail dans des fichiers séparés (`ghosts.py`), merge plutôt que rebase | Un conflit rencontré et résolu |
| Erreurs mypy accumulées en fin de projet | Moyenne | Moyen | Vérification mypy et flake8 à chaque fichier modifié | En cours |
| Jeu trop difficile | Moyenne | Faible | Sortie échelonnée des fantômes, fantôme patrouilleur, fantômes en attente inoffensifs | Traité |

## Points découverts dans le package `mazegenerator`

- Le README du package est faux : la taille se donne avec `size=(largeur, hauteur)`,
  pas `width=` / `height=`.
- Les murs sont encodés en bits (nord 1, est 2, sud 4, ouest 8) ; les cases à 15
  forment le motif « 42 » et sont inaccessibles.
- Le package réinitialise le hasard **global** de Python à chaque génération.
- Il plante (`IndexError`) pour une taille nulle ou négative, et renvoie une
  grille fausse pour `(1, 1)`, sans lever d'erreur.
- Il affiche des messages dans le terminal en dessous de 14×10.
