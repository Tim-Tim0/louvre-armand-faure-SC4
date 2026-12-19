import random
import utils
import personnages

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




















