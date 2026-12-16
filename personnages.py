from utils import charger_fichier


def _lire_personnages(nom_fichier):
    donnees = charger_fichier(nom_fichier)

    personnages = []
    for personnage in donnees:

        code=personnage['code']
        nom=personnage['nom']
        role=personnage['role']


        informations = (personnage["code"], personnage["nom"], personnage["role"])
        personnages.append(informations)

    return tuple(personnages)

print(_lire_personnages("employes"))
print(_lire_personnages("visiteurs"))

