import random
import utils
import personnages


def trouver_personne(code):
    for visiteur in personnages.VISITEURS:
        if visiteur[0] == code:
            return "visiteur", visiteur[1], visiteur[2]
    for employe in personnages.EMPLOYES:
        if employe[0] == code:
            return "employe", employe[1], employe[2]
    return None, None, None



def interroger(detective, code, verite, contexte):
    categorie, nom, role = trouver_personne(code)

    if categorie == None:
        print("Personnage inconnu.")
        return

    if code == verite["coupable_principal"] or code == verite["complice"]:
        statut = "coupable"
        attitude = "nerveux"
    else:
        statut = "innocent"
        attitude = "calme"
    if random.randint(1, 10) <= 3:
        if attitude == "calme":
            attitude = "nerveux"
        else:
            attitude = "calme"
    for temoignage in utils.charger_fichier("temoignages.json"):
        if temoignage["code"] == code:
            print(nom, "-", role)
            print(random.choice(temoignage[statut]))
            print("Micro-attitude :", attitude)

            if code not in contexte["interroges"]:
                contexte["interroges"].append(code)
                detective["score"] += 5

            if categorie == "visiteur":
                if code not in detective["suspects_identifies"]:
                    detective["suspects_identifies"].append(code)
            return
        print("Aucun témoignage trouvé.")