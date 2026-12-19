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

(À COMPLÉTER : une ligne par fichier, à quoi il sert)
