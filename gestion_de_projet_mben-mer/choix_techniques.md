# Choix techniques et leurs raisons — contribution de mben-mer

| Choix | Alternative écartée | Raison |
|---|---|---|
| Validation de la config par un **dictionnaire de règles** (`RULES`) | Pydantic | Le sujet demande de **remplacer** une valeur invalide par une valeur par défaut ; Pydantic est conçu pour **rejeter**. Le dictionnaire est plus simple à expliquer, et ajouter une clé tient en une ligne. |
| Une valeur invalide donne un **message + valeur par défaut** | Arrêter le programme | Exigence du sujet (chapitre V.3) : jamais de traceback, on continue. |
| Fichier de config illisible : **configuration par défaut** | Arrêt du programme | Cohérent avec le reste du parsing : un fichier manquant revient à toutes les valeurs manquantes. |
| **Classe abstraite `Ghost`**, une sous-classe par comportement | Un BFS par fantôme | Seule la cible change d'un fantôme à l'autre (patron *template method*) : le BFS, la correction des cibles et le déplacement sont écrits une seule fois. |
| **Cibles différentes** pour chaque fantôme | Interdire aux fantômes les cases déjà prises par les autres | Interdire des cases bloque les fantômes dans les couloirs (le joueur n'a que deux voisins). Varier la cible répartit les fantômes sans ce risque. |
| Deux seuils de distance pour les fantômes qui changent de mode | Un seul seuil | Avec un seuil unique, le fantôme oscille sur place à la limite (hystérésis). |
| Collisions sur la **position à l'écran** | Comparer les cases logiques | Les positions logiques changent d'un coup à la fin d'un pas : collisions trop tôt, ou croisements non détectés. |
| Pacgums tirées avec `random.Random().sample` | `random.choice` en boucle, module `random` global | `sample` évite les doublons ; une instance propre n'est pas réinitialisée par le générateur de labyrinthe (qui appelle `random.seed`). |
| Pacgums stockées dans un **`set` de positions** | Un objet par pacgum | Une pacgum n'a ni état ni comportement ; le `set` rend la recherche et la suppression immédiates. |
| Mode mangeable géré **par chaque fantôme** | Géré par le niveau | Un objet ne doit pas modifier l'état interne d'un autre ; le niveau ne fait que déclencher le mode. |
| **Un niveau créé à la fois** | Créer les 10 niveaux au démarrage | Démarrage plus rapide, erreur du générateur gérée au bon moment, nouvelle partie possible. |
| `try/except Exception` autour du générateur | Ne rien protéger | Le package vient d'un autre groupe, n'a aucun `raise` documenté, et sera réinstallé tel quel à l'évaluation. |
