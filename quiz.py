import json
import time

difficulte_temps = {"facile": 15.00, "moyen": 10.00, "difficile": 5.00}

def charger_quizz(difficulte):

    difficulte_questions = {"facile": "questions_faciles.json", "moyen": "questions_moyennes.json", "difficile": "questions_difficiles.json"}

    with open(difficulte_questions[difficulte], "r", encoding="utf-8") as f:
        quizz = json.load(f)

    return quizz

def choisir_difficulte():
    difficulte = input("Choisissez la difficulté (Facile/Moyen/Difficile) : ").lower()

    while difficulte not in difficulte_temps:
        difficulte = input("Difficulté invalide. Veuillez choisir entre Facile, Moyen ou Difficile : ").lower()

    return difficulte.lower()


def jouer(quizz, temps_limite):
    score =0
    for question in quizz:
        print(question["question"])
        debut = time.time()
        reponse = input("Votre réponse (Vrai/Faux) : ")
        fin = time.time()
        duree = fin - debut
        if duree > temps_limite:
            print("Temps écoulé ! La bonne réponse est :", question["reponse"])
            print("Vous avez mis", round(duree, 2), "secondes.")
        elif reponse.lower() == question["reponse"].lower():
            print("Correct !")
            print("Vous avez répondu en", round(duree, 2), "secondes.")
            score += 1
        else:        
            print("Incorrect ! La bonne réponse est :", question["reponse"])
            print("Vous avez répondu en", round(duree, 2), "secondes.")

    return score

def afficher_score(score, total):  
    print("Votre score est de", score, "sur", total)

if __name__ == "__main__":
    difficulte = choisir_difficulte()
    temps_limite = difficulte_temps[difficulte]
    quizz = charger_quizz(difficulte)
    score = jouer(quizz, temps_limite)
    afficher_score(score, len(quizz))

    