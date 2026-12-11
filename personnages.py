from utils import charger_fichier

def _lire_personnages(nom_fichier):
    donnees = charger_fichier(nom_fichier)
    nom=
    code=
    roles=

    for personnage in donnees:
        informations = (personnage["code"], personnage["nom"], personnage["role"])
        personnages.append(informations)

    return tuple(personnages)
