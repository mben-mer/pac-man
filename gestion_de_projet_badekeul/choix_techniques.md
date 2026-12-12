# Choix techniques et leurs raisons — contribution de badekeul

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
| Image manquante : **`OSError` avec le chemin**, message, sortie propre | Laisser planter | Jamais de traceback. Pendant un niveau, retour au menu principal. |
