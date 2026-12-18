import os
import utils

def verifier():
    if not os.path.exists("data/sauvegarde"):
        return False

    else:
        sauvegarde = utils.charger_fichier("sauvegarde.json")

        if sauvegarde["detective"] is None:
            print("ahhhh")

    print("sauvegarde")


verifier().