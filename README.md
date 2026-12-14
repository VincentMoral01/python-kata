# Stage de 3ème — Découverte Python chez Delair

Bienvenue ! Ce dépôt contient les exercices pratiques (*katas*) pour découvrir la programmation en Python avec des outils professionnels.

> **Pour débuter en Python :** [Apprenez les bases du langage Python (OpenClassrooms)](https://openclassrooms.com/fr/courses/7168871-apprenez-les-bases-du-langage-python) — cours gratuit en français. Suivre **uniquement les parties 1 et 2** (variables, conditions, boucles et fonctions ; la partie 3 est optionnelle et n'est pas nécessaire pour les katas).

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

## 2. Comment travailler sur un kata

Chaque dossier dans `katas/` contient :
- `README.md` : l'énoncé du problème.
- Un fichier `.py` : le code à compléter.
- Un fichier `test_*.py` : des tests automatisés pour vérifier votre solution.

Commandes utiles dans le terminal (ou via le menu *Terminal → Exécuter la tâche* dans VS Code) :
- Lancer tous les tests : `pixi run test`
- Vérifier le style du code : `pixi run lint`
- Exécuter ou déboguer un fichier : ouvrir le fichier `.py` et appuyer sur `F5`.
- Lancer ou déboguer les tests visuellement : ouvrir le panneau **Testing** (icône fiole dans la barre latérale de VS Code) pour exécuter ou déboguer chaque test un par un.

## 3. Règle d'or avec l'IA

Vous avez le droit de poser des questions à une IA (pour comprendre une erreur ou une syntaxe), **mais tout code écrit dans vos fichiers doit pouvoir être expliqué ligne par ligne à l'oral**. Ne copiez jamais du code que vous ne comprenez pas.
