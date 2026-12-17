# Stage de 3ème — Découverte Python chez Delair

Bienvenue ! Ce dépôt contient les exercices pratiques (*katas*) pour découvrir la programmation en Python avec des outils professionnels.

> **Pour débuter en Python :** [Un zeste de Python (Zeste de Savoir)](https://zestedesavoir.com/tutoriels/2514/un-zeste-de-python/) — cours gratuit en français, **sans inscription**.
> À lire avant les katas (inutile de suivre le chapitre *Installation*, votre environnement est déjà prêt) :
> - **Premiers pas avec Python** : *Prise en main de l'interpréteur*, *Écrire du code dans des fichiers*
> - **Manipuler des données** : *Retour sur la calculatrice*, *Des variables pour sauvegarder nos résultats*, *Manipuler du texte*, *Interactions*
> - **Des programmes moins déterminés** : *Les conditions (if/elif/else)*, *Expressions booléennes*, *Les listes*, *Itérer sur nos listes avec des boucles for*, *Boucler sur une condition (while)*
> - **Les fonctions** : *Des fonctions pour factoriser*, *Fonctions paramétrées*, *Retours de fonctions*

## 1. Installer l'environnement (une seule fois)

1. Installer **VS Code** et **Git** sur Ubuntu :
   ```bash
   sudo apt update && sudo apt install -y git
   ```
2. Installer **Pixi** (gestionnaire d'environnement) :
   ```bash
   curl -fsSL https://pixi.sh/install.sh | bash
   ```
   *(Fermer puis rouvrir le terminal après l'installation.)*
3. Cloner ce dépôt et installer les dépendances Python :
   ```bash
   git clone https://github.com/VincentMoral01/python-kata.git
   cd python-kata
   pixi run setup
   ```
4. Ouvrir le dossier dans VS Code :
   ```bash
   code .
   ```
   Quand VS Code propose d'installer les **extensions recommandées**, cliquer sur **Installer** (si la notification disparaît, ouvrir l'onglet Extensions avec `Ctrl + Shift + X` et taper `@recommended`).

> **Astuce lecture :** pour afficher un fichier `.md` (comme celui-ci) de façon lisible dans VS Code, appuyer sur `Ctrl + Shift + V`.

## 2. Pratiquer le tutoriel dans VS Code

Inutile de suivre le chapitre *Installation* du tutoriel : votre environnement est déjà prêt. Pour tester les exemples et exercices du cours directement dans VS Code :

- **Avec l'interpréteur interactif (`>>>`)** : ouvrir le terminal intégré de VS Code (*Terminal → Nouveau terminal*) et lancer `python` (taper `exit()` pour quitter).
- **Avec un fichier Python** : créer un fichier d'essai (par exemple `essai.py`), écrire votre code, puis appuyer sur **`F5`** pour l'exécuter dans le terminal. *(On peut aussi le lancer avec `python essai.py`.)*

*(Si `python` n'est pas reconnu dans un terminal externe, utiliser `pixi run uv run python` à la place.)*

## 3. Comment travailler sur un kata

Chaque dossier dans `katas/` contient :
- `README.md` : l'énoncé du problème.
- Un fichier `.py` : le code à compléter.
- Un fichier `test_*.py` : des tests automatisés pour vérifier votre solution.

Commandes utiles dans le terminal (ou via le menu *Terminal → Exécuter la tâche* dans VS Code) :
- Lancer tous les tests : `pixi run test`
- Vérifier le style du code : `pixi run lint`
- Exécuter ou déboguer un fichier : ouvrir le fichier `.py` et appuyer sur `F5`.
- Lancer ou déboguer les tests visuellement : ouvrir le panneau **Testing** (icône fiole dans la barre latérale de VS Code) pour exécuter ou déboguer chaque test un par un.

## 4. Atelier simulation (QGroundControl)

Un atelier dédié pour découvrir le pilotage en simulation : [Plan de vol au-dessus de Grenoble](./ateliers/simulation_grenoble/README.md).

## 5. Règle d'or avec l'IA

Vous avez le droit de poser des questions à une IA (pour comprendre une erreur ou une syntaxe), **mais tout code écrit dans vos fichiers doit pouvoir être expliqué ligne par ligne à l'oral**. Ne copiez jamais du code que vous ne comprenez pas.
