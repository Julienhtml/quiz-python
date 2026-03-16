# Quiz Informatique — Python

Un quiz en terminal sur la culture informatique générale, avec niveaux de difficulté et minuterie par question.

C'est mon tout premier "mini projet" en Python. J'aime réaliser différents types de projets comme celui-ci, 
ils me permettent de m'exercer et de continuer à faire ce que j'aime : coder !


## Fonctionnalités

- 3 niveaux de difficulté : Facile, Moyen, Difficile
- Questions différentes selon le niveau choisi
- Minuterie par question (15s / 10s / 5s)
- Score final affiché à la fin
- Insensible à la casse (Vrai = vrai = VRAI)
- Gestion des erreurs de saisie


## Technologies utilisées

- Python 3
- Module `json` — chargement des questions
- Module `time` — minuterie



## Structure du projet


quiz-python/
│
├── quiz.py                   # Programme principal
├── questions_faciles.json    # Questions niveau Facile
├── questions_moyennes.json   # Questions niveau Moyen
├── questions_difficiles.json # Questions niveau Difficile
└── README.md



## Installation et lancement

**1. Cloner le dépôt**
```bash
git clone https://github.com/julienhtml/quiz-python.git
cd quiz-python
```

**2. Lancer le programme**
```bash
python quiz.py
```

> Aucune installation de bibliothèque externe nécessaire — Python suffit !



## Exemple d'utilisation


Choisissez la difficulté (Facile/Moyen/Difficile) : moyen
Un octet contient combien de bits ?
Votre réponse (Vrai/Faux) : Vrai
Correct !
Vous avez répondu en 3.42 secondes.
...
Votre score est de 7 sur 10
```



## Auteur

**Julien Saulu** — Étudiant BTS SIO option SLAM  
juliensaulu28170@gmail.com  
[Portfolio](https://julienhtml.github.io)  
[LinkedIn](https://www.linkedin.com/in/julien-saulu-328a8a35b/)