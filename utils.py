import os


def chemin(nom):
    return os.path.join("data", nom)


import json


def charger_fichier(nom):
    with open(chemin(nom), endcoding='utf-8'):
        return json.load(charger_fichier())


def ecrire_json(donnees, nom):
    with open("chemin(nom)", "a", endcoding="utf-8") as f1:
        json.dump(donnees, f1, ensure_ascii=False, indent=4)


def noter_au_journal(message):
    with open("data/journal_enquete.txt", "a", endcoding="utf-8") as f2:
        f2.write(message + "\n")


def remplacer_rapport(contenu):
    with open("data/rapport_final.txt", "w", endcoding="utf-8") as f3:
        f3.write(contenu)


def trier(scores):

        
