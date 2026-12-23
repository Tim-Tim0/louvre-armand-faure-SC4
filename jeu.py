import random
import utils
import personnages
import indices
import main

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
    print("Liste des pièces disparues :")
    print("• O001 — Collier de la Reine — vitrine V12, Galerie d'Apollon — 8 500 000 €")
    print("• O002 — Diadème impérial — vitrine V14, Galerie d'Apollon — 6 200 000 €")
    print("• O003 — Broche des Bourbon — vitrine V16, Galerie d'Apollon — 3 100 000 €")
    print("• O004 — Bracelet de l'Impératrice — vitrine V18, Galerie d'Apollon — 2 800 000 €")
    print("Valeur totale estimée : 20 600 000 €")
    print("Vous gagnez la Galerie d'Apollon : quatre vitrines vides, un sas d'alarme neutralisé, et un personnel sous le choc. L'enquête commence.")
    print("Appuyez sur Entrée pour continuer…")

def chapitre2(detective,contexte,verite):
    print("==============================================================")
    print("CHAPITRE 2 — INSPECTION DE LA SCÈNE")
    print("==============================================================")
    print("La scène est bouclée, rubalises déployées. Vous examinez les vitrines :")




























