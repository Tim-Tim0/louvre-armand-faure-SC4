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

VISITEURS = _lire_personnages("visiteurs")
EMPLOYES = _lire_personnages("employes")

CODES={}
for personnage in VISITEURS :
    CODES[personnage[0]] = personnage[1]

for personnage in EMPLOYES :
    CODES[personnage[0]] = personnage[1]




