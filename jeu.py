import random
import utils
import personnages
import indices
from sauvegarde import verifier,charger,sauvegarder,effacer
from mini_jeux import enigme_logique, mots_cles
from enquete import interroger

objets = utils.charger_fichier("objets_voles.json")
indice = utils.charger_fichier("indices.json")
visiteur = utils.charger_fichier("visiteurs.json")
employes = utils.charger_fichier("employes.json")


def entrer():
    input("Appuyez sur Entrée pour continuer…")


def _generer_partie():
    type_affaires = ["voleur_unique", "voleur_complice", "mise_en_scene", "faux_vol"]
    affaires = random.choice(type_affaires)

    if affaires == "faux_vol":
        coupable_principal = None
    else:
        coupable_principal = random.choice(visiteur)
        coupable_principal = coupable_principal["code"]

    if affaires == "voleur_complice":
        complice = random.choice(employes)
        complice = complice["code"]
    else:
        complice = None

    if affaires == "mise_en_scene":
        innocente = coupable_principal
        while innocente == coupable_principal:
            innocente = random.choice(visiteur)
            innocente = innocente["code"]
    else:
        innocente = None

    score_de_base = {}

    for personnage in personnages.CODES:
        score = random.randint(5, 30)
        score_de_base[personnage] = score

    vol_au_depart = 0

    for bijoux in objets:
        vol_au_depart += bijoux["valeur_estimee"]

    verite = {
        "coupable_principal": coupable_principal,
        "complice": complice,
        "type_affaire": affaires,
        "innocente": innocente,
        "vol_au_depart": vol_au_depart,
        "scores_de_base": score_de_base
    }

    utils.ecrire_json(verite, "verite_partie.json")
    return verite


def _afficher_etat(detective, verite):
    nombre_suspects = len(detective["suspects_identifies"])
    nombre_indices = len(detective["indices_trouves"])
    total_indices = len(indices.choisir_indices(verite["type_affaire"]))

    print("--- État de l'enquête — Chapitre", detective["chapitre"], "---")
    print("Score du détective :", detective["score"])

    print("Suspects identifiés", nombre_suspects, "/7")
    for code in detective["suspects_identifies"]:
        print(personnages.CODES[code])

    print("Indices trouvés", nombre_indices, "/", total_indices)
    for code in detective["indices_trouves"]:
        print(code)


def _relever_indice(detective, code, verite):
    affaire = verite["type_affaire"]
    indices_disponibles = indices.choisir_indices(affaire)

    if code in indices_disponibles and code not in detective["indices_trouves"]:
        detective["indices_trouves"].append(code)


def _chapitre1(detective, contexte, verite):
    print("=" * 60)
    print("CHAPITRE 1 — DÉCOUVERTE DU VOL")
    print("=" * 60)

    print("Paris, un matin de mars.")
    print("Le directeur du Louvre vous contacte en urgence.")
    print("Détective", detective["nom"], ", quatre bijoux ont disparu du musée.")
    print("Liste des pièces disparues :")

    for bijou in objets:
        print(f"{bijou['id']} — {bijou['nom']} — vitrine {bijou['vitrine']}, {bijou['emplacement']} — {bijou['valeur_estimee']} €")

    print("Valeur totale estimée :", verite["vol_au_depart"], "€")
    print("Vous arrivez au musée. L'enquête commence.")

    utils.noter_au_journal("Chapitre 1 : découverte de la disparition des quatre bijoux.")

    detective["chapitre"] = 2
    entrer()


def _chapitre2(detective, contexte, verite):
    print("=" * 60)
    print("CHAPITRE 2 — INSPECTION DE LA SCÈNE")
    print("=" * 60)

    print("Vous examinez les vitrines concernées :")

    for bijou in objets:
        print(bijou["vitrine"])

    print(indice[0]["texte"])

    _relever_indice(detective, "I01", verite)

    print("Le directeur vous invite à consulter les enregistrements.")

    if enigme_logique(detective) == False:
        print("Échec de l'énigme. Vous pouvez néanmoins consulter les images.")
    else:
        print("Bien joué ! Vous accédez aux enregistrements.")

    print("Les images sont récupérées et seront analysées au chapitre 4.")

    utils.noter_au_journal("Chapitre 2 : entrée dans la salle des caméras.")

    detective["chapitre"] = 3
    entrer()


def _chapitre3(detective, contexte, verite):
    print("=" * 60)
    print("CHAPITRE 3 — INTERROGATOIRES")
    print("=" * 60)

    print("Liste des visiteurs :")

    for personne in visiteur:
        print(f"{personne['code']} - {personne['nom']} ({personne['role']})")

    print("Liste des employés :")

    for personne in employes:
        print(f"{personne['code']} - {personne['nom']} ({personne['role']})")

    identifiant = input("Entrez un code, 'aide' ou 'suite' : ")

    while identifiant != "suite":
        if identifiant == "aide":
            print("Liste des visiteurs :")

            for personne in visiteur:
                print(f"{personne['code']} - {personne['nom']} ({personne['role']})")

            print("Liste des employés :")

            for personne in employes:
                print(f"{personne['code']} - {personne['nom']} ({personne['role']})")

        elif identifiant in personnages.CODES:
            interroger(detective, identifiant, verite, contexte)

        else:
            print("Code invalide.")

        identifiant = input("Entrez un code, 'aide' ou 'suite' : ")

    print("Un gardien vous remet le registre de la nuit.")

    _relever_indice(detective, "I03", verite)

    if mots_cles(detective):
        _relever_indice(detective, "I04", verite)
    else:
        print("Le registre reste inexploitable.")

    _relever_indice(detective, "I05", verite)

    utils.noter_au_journal("Chapitre 3 : fin des interrogatoires.")

    detective["chapitre"] = 4
    entrer()

def debuter_enquete(detective):
    if verifier() == False:
        verite = _generer_partie()
        contexte = {"interroges": []}
    else:
        choix = ""
        while choix not in ["oui", "non"]:
            choix = input("Voulez-vous reprendre votre partie ? (oui/non) : ")
            if choix == "oui":
                print("Chargement de votre partie !")
                detective, contexte, verite = charger()
                _afficher_etat(detective, verite)
            elif choix == "non":
                print("Chargement d'une nouvelle partie !")
                verite = _generer_partie()
                contexte = {"interroges": []}
    if detective["chapitre"] == 1:
        _chapitre1(detective, contexte, verite)
        sauvegarder(detective, contexte, verite)
    if detective["chapitre"] == 2:
        _chapitre2(detective, contexte, verite)
        sauvegarder(detective, contexte, verite)
    if detective["chapitre"] == 3:
        _chapitre3(detective, contexte, verite)
        sauvegarder(detective, contexte, verite)
    if detective["chapitre"] == 4:
        _chapitre4(detective, contexte, verite)
        sauvegarder(detective, contexte, verite)
    if detective["chapitre"] == 5:
        _chapitre5(detective, contexte, verite)
        sauvegarder(detective, contexte, verite)
    if detective["chapitre"] == 6:
        _chapitre6(detective, contexte, verite)
        effacer()




