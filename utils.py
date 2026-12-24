import os
import json




def chemin(nom):
    return "data/" + nom


def charger_fichier(nom):
    with open(chemin(nom),"r", encoding='utf-8') as f:
        return json.load(f)


def ecrire_json(donnees, nom):
    with open(chemin(nom), "w", encoding="utf-8") as f1:
        json.dump(donnees, f1, ensure_ascii=False, indent=4)


def noter_au_journal(message):
    with open("data/journal_enquete.txt", "a", encoding="utf-8") as f:
        f.write(message + "\n")


def remplacer_rapport(contenu):
    with open("data/rapport_final.txt", "w", encoding="utf-8") as f:
        f.write(contenu)


def trier(scores):
        liste = []
        for code in scores:
            liste.append((code, scores[code]))
        for i in range(len(liste)):
            for j in range(i + 1, len(liste)):
                if liste[j][1] > liste[i][1]:
                    temp = liste[i]
                    liste[i] = liste[j]
                    liste[j] = temp
        return liste









        
