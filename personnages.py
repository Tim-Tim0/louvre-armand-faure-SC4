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

VISITEURS = print(_lire_personnages("visiteurs"))
EMPLOYES = print(_lire_personnages("employes"))

CODES={}
for i in _lire_personnages("codes"):
    CODES[VISITEURS]=(personnage["code"],personnage["nom"])


