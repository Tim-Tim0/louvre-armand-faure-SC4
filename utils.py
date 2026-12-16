import os
import json


def chemin(nom):
    return os.path.join("./data/"+ nom+".json")


def charger_fichier(nom):
    with open(chemin(nom), encoding='utf-8') as f:
        return json.load(f)


def ecrire_json(donnees, nom):
    with open("chemin(nom)", "a", encoding="utf-8") as f1:
        json.dump(donnees, f1, ensure_ascii=False, indent=4)


def noter_au_journal(message):
    with open("data/journal_enquete.txt", "a", encoding="utf-8") as f2:
        f2.write(message + "\n")


def remplacer_rapport(contenu):
    with open("data/rapport_final.txt", "w", encoding="utf-8") as f3:
        f3.write(contenu)


def trier(scores):
    pass
        
