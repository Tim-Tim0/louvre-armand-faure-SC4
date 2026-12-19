import os
import utils
import time


def verifier():
    if not os.path.exists("data/sauvegarde.json"):
        return False
    else:
        with open("data/sauvegarde.json", "r") as fichier:
            if fichier.read() == "":
                return False
        sauvegarde = utils.charger_fichier("sauvegarde.json")

    if "detective" not in sauvegarde or sauvegarde["detective"] is None:
        return False
    elif "contexte" not in sauvegarde or sauvegarde["contexte"] is None:
        return False
    elif "verite" not in sauvegarde or sauvegarde["verite"] is None:
        return False
    else:
        return True

def charger():
    sauvegarde = utils.charger_fichier("sauvegarde.json")
    detective = sauvegarde["detective"]
    contexte = sauvegarde["contexte"]
    verite = sauvegarde["verite"]
    information =(detective,contexte,verite)
    return information

def sauvegarder(detective, contexte, verite):
    date_heure = time.strftime("%d/%m/%Y %H:%M:%S")
    save={"detective":detective, "contexte":contexte, "verite":verite, "sauvegarde_le":date_heure}
    utils.ecrire_json(save, "sauvegarde.json")

def effacer():
    delete={"detective":None, "contexte":None, "verite":None, "sauvegarde_le":None}
    utils.ecrire_json(delete, "sauvegarde.json")















