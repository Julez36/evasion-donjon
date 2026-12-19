# Journal d'utilisation de l'IA (prompt log) - L'Évasion du Donjon

Binôme : Jules DUFLOS (A) - Vianney FAZILLEAU (B)
Outil(s) d'IA utilisé(s) : (ex. Copilot, Claude, ChatGPT... dans VS Code ou dans le navigateur)
**AGENTS.md donné à l'IA (OBLIGATOIRE)** : comment ? (ex. lu automatiquement par Copilot / copié en CLAUDE.md /
collé au début de chaque conversation ChatGPT)

> Une entrée par échange **significatif** avec l'IA, écrite **au fil de l'eau** et committée avec le code
> concerné. Le plus important : ce que vous avez **gardé**, **rejeté**, **vérifié** et **appris**.
> Signalez aussi ce que vous avez codé **sans IA**.

---

## Entrée 1 - 11/12/2026 - Test lecture du AGENT.md (auteur : A)

- **Objectif** : Je voulais tester si Gemini lisait bien le fichier AGENT.md et était conscient qu'il devait le respecter
- **Prompt** (copier le prompt exact) : Quelles sont les consignes de AGENTS.md que tu dois respecter pour ce projet ?
  ```
  ...
  ```
- **Résultat** : Une réponse simple ét détaillée que oui il peut le lire, qu'il est conscient qu'il doit le respecter pour chaque prompt, et m'a résumé toute les consignes sous son point de vue du AGENT.md
- **Gardé / rejeté** : J'ai tout gardé car rien n'a été généré
- **Vérifié** : Je n'ai pas vraiment de moyen de vérifier 
- **Appris** : Gemini lit automatiquement le AGENT.md

---

## Entrée 2 - 11/12/2026 -  (auteur : B )

- **Objectif** : assitance pour la classe guerrier et rapelle des regles donné par le poly
- **Prompt** (copier le prompt exact) : 
agents.md,  je suis là pour apprendre, tu ne doit pas tout faire (une 
méthode à la fois), tu doit expliquer, rester au niveau du cours, et me rappeler de remplir 
(il m'a proposé de m'aider sur un programme)
PROMPTS.md (sans le remplir à ma place).
guerrier.py, def attaque
tu as acces en directe à tout changement que je fais ?
verifie guerrier.py
regard ce que j'ai fais et explique tout
- **Résultat** : Une réponse simple ét détaillée que oui il peut le lire, qu'il est conscient qu'il doit le respecter pour chaque prompt, et m'a résumé toute les consignes sous son point de vue du AGENT.md
en gros la meme chose que mon camarade sur son ordinateur
- **Gardé / rejeté** : rien, il m'a simplement corrigé et proposé
- **Vérifié** : ça marche
- **Appris** : approfondissment des classes et app de comment il marche

---

## Entrée 3 - 18/12/26 -  (auteur : B)

- **Objectif** : Assitance pour décrire() dans labyrithe, ne sachant pas comment s'y prendre
- **Prompt** utliser le dict DIRECTION pour decrire ?
donne moi la réponse pour decrire()
- **Résultat** : 
Oui, parcours les valeurs de DIRECTIONS (l. 15-20) comme ceci dans decrire :

Récupère la position : l, c = position et crée passages = [].
Boucle sur le dictionnaire :
python
for nom, dl, dc in DIRECTIONS.values():
(chaque valeur te donne le nom, le décalage en ligne dl et en colonne dc).
Appelle self.get_case(l + dl, c + dc) : si ce n'est pas MUR, ajoute nom dans passages.
Affiche le résultat avec ", ".join(passages).

⚠️ 3 petits bugs vus au passage plus haut dans labyrinthe.py :

Ligne 37 : len(lines) va planter (lines est un int) -> len(self._grille[lines]).
Ligne 39 : [lines][colonnes] n'est pas un tuple -> (lines, colonnes).
Ligne 46 : 0 > l > len(...) signifie l < 0 et l > len(...) (toujours faux !) et il manque len(...) sur self._grille[l]. Il faut : if l < 0 or l >= len(self._grille) or c < 0 or c >= len(self._grille[l]):.

(Pense à noter cet échange dans PROMPTS.md.)
Voici decrire pour labyrinthe.py :

python
    def decrire(self, position: tuple[int, int]) -> None:
        """Vue du héros, qui ne voit que immédiatement autour de sa case. Exemple d'affichage :
        Les passages possibles sont : nord, sud."""
        l, c = position
        passages: list[str] = []
        for nom, dl, dc in DIRECTIONS.values():
            if self.get_case(l + dl, c + dc) != MUR:
                passages.append(nom)
        print("Les passages possibles sont :", ", ".join(passages) + ".")
l, c = position extrait la ligne et la colonne actuelles.
La boucle teste les 4 cases voisines avec self.get_case(l + dl, c + dc) : si ce n'est pas un MUR, on garde le nom de la direction, puis ", ".join(passages) les assemble séparés par ", ".

Pour tester (une fois les 3 petits bugs de __init__ et get_case corrigés) : lab = Labyrinthe("niveaux/niveau1.txt"); lab.decrire(lab.get_depart()) doit afficher Les passages possibles sont : sud..

(Pense à noter cet échange dans PROMPTS.md.)

- **Gardé / rejeté** : Gardé
- **Vérifié** : Vianney
- **Appris** : utiliser les valeurs du dictionnaire dans ce cas particulier

---

## Entrée 4 - 19/12/26 -  (auteur : B)

- **Objectif** : compléter la boucle du jeu
- **Prompt** (copier le prompt exact) : 
détaille les étapes et fonctions appellé pour jouer dans main.py, je n'ai pas tout le programme en tete
verifie jouer()
reverifie
- **Résultat** : 
Voici l'enchaînement exact dans jouer() (main.py) :

Départ : position = labyrinthe.get_depart() (déjà fait).
Boucle : while heros.est_vivant():
Affichage (tes lignes 38-42 sont à mettre dedans) : labyrinthe.afficher(position) si lumiere sinon labyrinthe.decrire(position), puis print(heros).
Saisie : touche = choisir("Déplacement (z/q/s/d), x pour quitter : ", list(DIRECTIONS) + ["x"]). Si touche == "x", on quitte la boucle (return).
Case visée : récupère nom, dl, dc = DIRECTIONS[touche] et l, c = position, puis calcule nouvelle_pos = (l + dl, c + dc).
Action : appelle entrer_case(heros, labyrinthe, nouvelle_pos) (qui gère mur, monstre/combat, potion, couloir et renvoie True si le héros est entré).
Si True : mets à jour position = nouvelle_pos. Vérifie si labyrinthe.get_case(position[0], position[1]) == SORTIE : si oui, affiche la victoire et return.
Après le while : si on sort de la boucle, le héros est mort -> affiche "GAME OVER".

(Pense à noter cet échange dans PROMPTS.md.)
- **Gardé / rejeté** : complété moi meme apres la réponse
- **Vérifié** : 
- **Appris** : à lire le fichier mdr, je n'avais pas vu la fonction choisir juste avant

---

## Entrée 5 - // -  (auteur : )

- **Objectif** : 
- **Prompt** (copier le prompt exact) : 
  ```
  ...
  ```
- **Résultat** : 
- **Gardé / rejeté** : 
- **Vérifié** : 
- **Appris** : 

---

## Entrée 2 - // -  (auteur : )

- **Objectif** : 
- **Prompt** (copier le prompt exact) : 
  ```
  ...
  ```
- **Résultat** : 
- **Gardé / rejeté** : 
- **Vérifié** : 
- **Appris** : 

---

## Entrée 2 - // -  (auteur : )

- **Objectif** : 
- **Prompt** (copier le prompt exact) : 
  ```
  ...
  ```
- **Résultat** : 
- **Gardé / rejeté** : 
- **Vérifié** : 
- **Appris** : 

---

## Entrée 2 - // -  (auteur : )

- **Objectif** : 
- **Prompt** (copier le prompt exact) : 
  ```
  ...
  ```
- **Résultat** : 
- **Gardé / rejeté** : 
- **Vérifié** : 
- **Appris** : 

---

## Entrée 2 - AAAA-MM-JJ - Codé sans IA : ...

- **Ce que j'ai codé moi-même** : à 100%, rien en soi
- **Difficulté rencontrée et comment je l'ai résolue** :

---

## Bilan du jalon 1 (fin du TD13-14)

- Ce que l'IA nous a fait gagner :Compréhension du sujet, de la POO en pratique, ce qu'on devait écrire et comment. surtout de la verification de scripts (leurs bon fonctionnement)
- Ce qu'elle a mal fait / ce qu'on a dû corriger :Certaines réponses n'étaient pas claires ou détaillées, on a du prendre le meilleur de chaque réponse, beaucoup de choses nous étaient inutiles.

## Bilan du jalon 2 (fin du TD15-16)

- Ce que l'IA nous a fait gagner : du temps dans la compréhension mais surtout de la verification de scripts (leurs bon fonctionnement)
- Ce qu'elle a mal fait / ce qu'on a dû corriger : elle n'a rien ajouté par elle-meme, on s'est contenté de la compréhension et de la suggestion de correction donné par l'IA, certaines informations n'étaient pas claires.

