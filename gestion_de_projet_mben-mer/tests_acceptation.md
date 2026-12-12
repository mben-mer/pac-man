# Tests d'acceptation — contribution de mben-mer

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
| Début de niveau | Fantômes relâchés à 0, 2, 4 et 6 secondes | ✅ |
| Patroller sans Pac-Man proche | Fait le tour des quatre coins | ✅ |
| Patroller entre ses deux seuils | Garde sa décision, pas d'oscillation | ✅ |
| Enchaînement des niveaux | Les 10 niveaux joués, victoire après le dernier | ✅ (après correction) |

## Packaging

| Cas testé | Résultat |
|---|---|
| Exécutable lancé depuis la racine du projet | ✅ |
| Exécutable lancé depuis un autre dossier | ✅ (après correction des chemins) |
| Build sur une machine Linux de 42 | À faire |
