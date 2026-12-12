# Reste à faire avant le rendu

## Packaging (chapitre VII)

- [ ] Lancement par double-clic : sans argument, le jeu packagé utilise le
      `config.json` placé à côté de l'exécutable (`python3 pac-man.py
      config.json` reste inchangé pour l'évaluation).
- [ ] Highscores à côté de l'exécutable (`sys.executable`), pas dans le
      dossier temporaire de PyInstaller.
- [ ] Petit fichier d'instructions livré avec le jeu (contrôles, options,
      configuration).
- [ ] Règle `package` dans le `Makefile` (`uv run pyinstaller pacman.spec`).
- [ ] Un build par système (au moins Mac et Linux).
- [ ] Page itch.io non listée ou privée, jeu gratuit.

## README (chapitre IX)

- [ ] Description, Instructions, Resources (avec l'usage de l'IA).
- [ ] Configuration : chaque clé, valeur par défaut, bornes, commentaires `#`.
- [ ] Highscore, Maze Generation, Implementation, Architecture.
- [ ] Project Management, avec un lien vers ce dossier.

## Avant le rendu

- [ ] Vider `highscore.json` des scores de test.
- [ ] Supprimer `to_do.txt` ou le déplacer ici.
- [ ] Relecture croisée : chacun sait expliquer le code de l'autre.
