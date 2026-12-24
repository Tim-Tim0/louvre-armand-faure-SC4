from time import time

import utils
import time
def titre():
    print("="*20)
    time.sleep(0.1)
    print("Le mystere du Louvre")
    time.sleep(0.1)
    print("="*20)
    time.sleep(1)
    print("   ""Trouverez vous")
    print("     ""le voleur ?")
    time.sleep(0.1)
    print("-"*20)

def main():
    nom = input("choisir un nom : ")
    while nom == "":
        nom = input("choisir un nom : ")
    detective = {"nom": nom,"chapitre": 1,"score": 0,"suspects_identifies": [],"indices_trouves": []}
    titre()
    time.sleep(1)
    print("Bone chance detective",nom)
    utils.ecrire_json(detective, "detective_partie.json")
    return detective






