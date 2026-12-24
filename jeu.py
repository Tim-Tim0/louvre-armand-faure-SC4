import random
import utils
import personnages
import indices
from mini_jeux import enigme_logique

verite= utils.charger_fichier("verite_partie.json")
objets = utils.charger_fichier("objets_voles.json")
indice = utils.charger_fichier("indices.json")
visiteur= utils.charger_fichier("visiteurs.json")
employes = utils.charger_fichier("employes.json")

def entrer():
    print("Appuyez sur Entrée pour continuer")

def _generer_partie():
                              #choisir affaire aleatoire
    type_affaires=["voleur_unique","voleur_complice","mise_en_scene","faux_vol"]
    affaires=random.choice(type_affaires)
                             #Choisir un coupable princiapl parmis les visiteurs
    if affaires=="faux_vol":
        coupable_principal=None

    else:
        coupable_principal=random.choice(utils.charger_fichier("visiteurs.json"))
        coupable_principal=coupable_principal["code"]

                                  #chosir si necessaire un complice parmi les emplyés si affaire a un vol avec complice
    if affaires=="voleur_complice":
        complice=random.choice(utils.charger_fichier("employes.json"))
        complice=complice["code"]

    else:
        complice=None

                                #choisir une personne innconcente parmi les visiteurs lorsque c une mise en scene
    if affaires=="mise_en_scene":
        innocente = coupable_principal
        while innocente == coupable_principal:
            innocente=random.choice(utils.charger_fichier("visiteurs.json"))
            innocente = innocente["code"]
    else:
        innocente=None
                        #attribuer un socre aleatoire à chaque perso
    score_de_base={}
    for personnage in personnages.CODES:
        score=random.randint(5,30)
        score_de_base[personnage]=score

                        #valeur objets volés
    liste_objet=utils.charger_fichier("objets_voles.json")
    vol_au_depart=0
    for bijoux in liste_objet:
        vol_au_depart+=bijoux['valeur_estimee']

                        #dictionnaire verite
    verite = {"coupable_principal": coupable_principal,"complice": complice,"type_affaire": affaires,"innocente": innocente,"vol_au_depart": vol_au_depart,"scores_de_base": score_de_base}
    utils.ecrire_json(verite, "verite_partie.json")
    return verite

_generer_partie()

def _afficher_etat(detective, verite):
    nombre_suspects = len(detective["suspects_identifies"])
    nombre_indice=len(detective["indices_trouves"])
    print("--- État de l'enquête — Chapitre", detective["chapitre"], "---")
    print("Score du détective :", detective["score"])
    print("Suspets identifiés(","",nombre_suspects,"/7)",detective["suspects_identifies"])
    print("Indices trouvés(","",nombre_indice,"/7)",detective["indices_trouves"])

def _relever_indice(detective, code, verite):
    affaire = verite["type_affaire"]
    indices_disponibles = indices.choisir_indices(affaire)
    if code in indices_disponibles and code not in detective["indices_trouves"]:
        detective["indices_trouves"].append(code)

def chapitre1(detective,contexte,verite):
    print("==============================================================")
    print("CHAPITRE 1 — DÉCOUVERTE DU VOL")
    print("==============================================================")
    print("Paris, 8 h 05. Une nuit froide de mars vient de s'achever.")
    print("Le téléphone sonne : le directeur du musée du Louvre est au bout du fil.")
    print(detective["nom"],", il faut venir immédiatement ! Cette nuit, la Galerie d'Apollon a été dérobée. Quatre pièces majeures ont disparu »")
    print("Liste des piéces disparues:")
    print(objets[0])
    print(objets[1])
    print(objets[2])
    print(objets[3])
    print("• O002 — Diadème impérial — vitrine V14, Galerie d'Apollon — 6 200 000 €")
    print("• O003 — Broche des Bourbon — vitrine V16, Galerie d'Apollon — 3 100 000 €")
    print("• O004 — Bracelet de l'Impératrice — vitrine V18, Galerie d'Apollon — 2 800 000 €")
    print("Valeur totale estimée :",verite["vol_au_depart"])
    print("Vous gagnez la Galerie d'Apollon : quatre vitrines vides, un sas d'alarme neutralisé, et un personnel sous le choc. L'enquête commence.")
    utils.noter_au_journal("Chapitre 1 : découverte de la disparition des quatre bijoux.")
    detective["chapitre"]=2
    entrer()

def chapitre2(detective,contexte,verite):
    print("==============================================================")
    print("CHAPITRE 2 — INSPECTION DE LA SCÈNE")
    print("==============================================================")
    print("La scène est bouclée, rubalises déployées. Vous examinez les vitrines :")
    print("les serrures",objets[0]["vitrine"],",",objets[1]["vitrine"],",",objets[2]["vitrine"],",",objets[3]["vitrine"],indice[0]["texte"])
    _relever_indice(detective, "I01", verite)
    if enigme_logique(detective) == False:
        print("la port est forcée vous accedez aux caméras : vous perdez des points")
    else:
        print("Bien vu, la porte s'ouvre , vous accedez aux caméras")
    print("La salle des caméras est ouverte. Les images sont copiées ; leur analyse demandera quelques heures (elle sera disponible au chapitre 4).")
    utils.noter_au_journal("Chapitre 2 : entrée dans la salle des caméras.")
    detective["chapitre"]=3
    entrer()

def chapitre3(detective,contexte,verite):
    print("==============================================================")
    print("CHAPITRE 3 — INTEROGATOIRES")
    print("==============================================================")
    print("Sept visiteurs étaient présents au musée durant la nuit :")
    print(f"{visiteur[0]["code"]}-{visiteur[0]["nom"]}  ({visiteur[0]["role"]})")
    print(f"{visiteur[1]["code"]}-{visiteur[1]["nom"]}  ({visiteur[1]["role"]})")
    print(f"{visiteur[2]["code"]}-{visiteur[2]["nom"]}  ({visiteur[2]["role"]})")
    print(f"{visiteur[3]["code"]}-{visiteur[3]["nom"]}  ({visiteur[3]["role"]})")
    print(f"{visiteur[4]["code"]}-{visiteur[4]["nom"]}  ({visiteur[4]["role"]})")
    print(f"{visiteur[5]["code"]}-{visiteur[5]["nom"]}  ({visiteur[5]["role"]})")
    print(f"{visiteur[6]["code"]}-{visiteur[6]["nom"]}  ({visiteur[6]["role"]})")
    print("Cinq employés étaient de service :")
    print(f"{employes[0]["code"]}-{employes[0]["nom"]}  ({employes[0]["role"]})")
    print(f"{employes[1]["code"]}-{employes[1]["nom"]}  ({employes[1]["role"]})")
    print(f"{employes[2]["code"]}-{employes[2]["nom"]}  ({employes[2]["role"]})")
    print(f"{employes[3]["code"]}-{employes[3]["nom"]}  ({employes[3]["role"]})")
    print(f"{employes[4]["code"]}-{employes[4]["nom"]}  ({employes[4]["role"]})")

























