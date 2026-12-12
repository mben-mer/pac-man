# Organisation et outils — contribution de mben-mer

## Périmètre de ma contribution

| Domaine | Ce que j'ai pris en charge |
|---|---|
| Analyse | Lecture et traduction du sujet, première estimation, identification des risques |
| Générateur de labyrinthe | Analyse du package A-Maze-ing attribué (`mazegenerator` 2.1.0) |
| Configuration | Parsing du fichier JSON avec commentaires, validation, valeurs par défaut |
| IA des fantômes | Plus court chemin (BFS), classe abstraite `Ghost`, quatre comportements, fuite, retour au coin |
| Mécanique de jeu | Collisions, pacgums et super-pacgums, mode mangeable, sortie échelonnée des fantômes |
| Partie et niveaux | Séparation `Game` / `Level`, chargement d'un niveau à la fois, nouvelle partie, enchaînement des niveaux |
| Packaging | Point d'entrée `pac-man.py`, premier build PyInstaller, correction des chemins |
| Organisation | Dépôt GitHub, tableau Kanban, invitation du binôme, résolution des conflits Git |

## Organisation et outils

- **Dépôt GitHub** `pac-man`, créé et partagé avec le binôme.
- **Tableau Kanban** (GitHub Projects) : colonnes Backlog, Todo, In Progress,
  Review, Done ; étiquettes par module (`config`, `maze`, `ghosts`, `engine`,
  `ui`, `packaging`, `docs`, `bug`, `blocked`).
- **Répartition** : je me suis occupé principalement de l'IA des fantômes, de la
  configuration, de la mécanique de jeu (pacgums, mode mangeable) et de la
  structure partie / niveau. Mon code des fantômes est isolé dans
  `src/ghosts.py` pour limiter les conflits.
- **Vérifications** : flake8 et mypy (options du sujet) sur chaque fichier
  modifié.
- **Usage de l'IA** : j'ai utilisé un assistant IA pour relire mon code, expliquer
  des concepts et des erreurs, et estimer les charges de travail. Il a aussi
  écrit certaines parties à ma demande (notamment la correction des cibles,
  les collisions par position à l'écran, le chargement des niveaux, une
  réécriture du parsing, le mode mangeable dans `Ghost` et le `Patroller`).
  Je les ai relues et testées, et je les retravaille pour pouvoir les expliquer
  et les modifier moi-même pendant la défense.
