import os
def chemin(nom) :
    return os.path.join("data",nom)

import json

def charger_fichier(nom) :
    with open( chemin(nom), endcoding='utf-8')
        return json.load(charger_fichier())
    


def ecrire_json(donnees,nom):
    with open("chemin(nom","a")as donnees:
        
