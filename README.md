# L'Évasion du Donjon

Projet de Jules DUFLOS (A) 40% et Vianney FAZILLEAU (B) 60% - TD13-16 Structures de données & Algorithmique, EIGSI

## Le jeu

C'est un jeu terminal dans lequel un héros doit traverser un labyrinthe jusqu'à la sortie tout en survivant aux combats et en gérant ses points de vie grâce aux potions. Le joueur choisit parmi trois classes (Guerrier, Archer ou Magicien), chacune disposant de sa propre attaque et de ses caractéristiques, pour affronter les monstres présents dans les couloirs en mode normal dans le noir ou en mode lumière. Par ailleurs, un agent automatique peut prendre le relais en explorant la carte sous forme d'arbre afin de suivre le plus court chemin ou de calculer un chemin sûr lui garantissant de sortir vivant même au pire cas.

## Installation

    python -m venv .venv
    .venv\Scripts\activate
    python -m pip install -r requirements.txt

## Lancer le jeu

python main.py

## Commandes

z (nord), q (ouest), s (sud), d (est), x (quitter)

## Organisation du code

## Organisation du code

- `main.py` : point d'entrée du jeu (menu, choix du niveau et lancement du mode manuel ou de l'agent).
- `personnage.py` : classe abstraite `Personnage` servant de modèle commun aux héros et aux monstres (PV, dégâts, soins, potions).
- `guerrier.py` : classe `Guerrier` (attaque basée sur la force et armure réduisant les dégâts subis).
- `archer.py` : classe `Archer` (tir à l'arc avec gestion des flèches et de la dextérité, ou coup de dague à court de flèches).
- `magicien.py` : classe `Magicien` (boule de feu consommant du mana, rechargé par les potions, ou coup de bâton).
- `monstre.py` : classe `Monstre` (dégâts aléatoires) et création des ennemis de la carte (gobelin, squelette, dragon).
- `labyrinthe.py` : classe `Labyrinthe` (chargement d'une carte texte, accès aux cases et aux voisins, affichage en mode normal et en mode lumière).
- `jeu.py` : règles de déroulement des tours avec les fonctions `combat()` et `entrer_case()`.
- `noeud.py` : classe `Noeud` structurant l'arbre des chemins (position, lien vers le parent, liste des enfants et profondeur).
- `agent.py` : classe `Agent` permettant la résolution automatique (parcours en largeur, plus court chemin, calcul des pertes au pire et recherche d'un chemin sûr).
- `tests.py` : tests de vérification du fonctionnement des classes du projet.
- `niveaux/` : dossier contenant les cartes des niveaux au format texte (`niveau1.txt`, `niveau2.txt`).
- `requirements.txt` : liste des dépendances Python nécessaires au projet (`colorama`).
- `.gitignore` : fichiers et dossiers exclus du suivi Git (`.venv/`, `__pycache__/`).
- `README.md` : présentation du projet, commandes et organisation des fichiers.
- `PROMPTS.md` : journal de suivi de l'utilisation de l'IA.
- `AGENTS.md` : consignes d'encadrement fournies à l'IA pour le projet.