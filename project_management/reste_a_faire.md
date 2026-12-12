# Reste à faire avant le rendu

## Packaging (chapitre VII)

- [x] Lancement par double-clic : sans argument, le jeu packagé utilise le
      `config.json` placé à côté de l'exécutable (`python3 pac-man.py
      config.json` reste inchangé pour l'évaluation).
- [x] Highscores à côté de l'exécutable (`sys.executable`), pas dans le
      dossier temporaire de PyInstaller.
- [x] Petit fichier d'instructions livré avec le jeu (contrôles, options,
      configuration).
- [x] Règle `package` dans le `Makefile` (`uv run pyinstaller pacman.spec`).
- [ ] Un build par système (au moins Mac et Linux).
- [ ] Page itch.io non listée ou privée, jeu gratuit.

## README (chapitre IX)

- [x] Description, Instructions, Resources (avec l'usage de l'IA).
- [x] Configuration : chaque clé, valeur par défaut, bornes, commentaires `#`.
- [x] Highscore, Maze Generation, Implementation, Architecture.
- [x] Project Management, avec un lien vers ce dossier.

## Avant le rendu

- [x] Vider `highscore.json` des scores de test (retiré du dépôt, ignoré par git).
- [x] Supprimer `to_do.txt` ou le déplacer ici.
- [x] Un seul dossier de gestion de projet (dossiers personnels fusionnés ici).
- [ ] Relecture croisée : chacun sait expliquer le code de l'autre.
