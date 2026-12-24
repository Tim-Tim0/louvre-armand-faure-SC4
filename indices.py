import personnages
import utils
def choisir_indices(type_affaire):
    if type_affaire == "faux_vol":
        l_indices=["I01","I07","I09","I10"]
    else:
        l_indices=["I01","I02","I03","I04","I05","I06","I07"]
        if type_affaire == "mise_en_scene":
            l_indices.append("I08")
    return(l_indices)

def _cibles(role, verite):

    implique = []
    innocente = []

    complice = verite["complice"]
    coupable_pricipal = verite["coupable_principal"]
    visiteur_piege = verite["innocente"]
    type_affaire = verite["type_affaire"]

    if role == "contournement_alarme" or role == "temoignage_contradictoire":
        if complice != None :
            implique.append(complice)
        elif coupable_pricipal != None :
            implique.append(coupable_pricipal)

    elif role == "empreinte_gants" or role == "chronologie_trou" :
        if coupable_pricipal != None :
            implique.append(coupable_pricipal)

    elif role == "extrait_camera":
        if type_affaire == "mise_en_scene":
            if visiteur_piege != None :
                implique.append(visiteur_piege)
        elif coupable_pricipal != None :
            implique.append(coupable_pricipal)


    elif role == "mise_en_scene":
        if visiteur_piege != None :
            implique.append(visiteur_piege)

    elif role == "alibi_solide":
        for visiteur in personnages.VISITEURS :
            if visiteur[0] != coupable_pricipal and visiteur[0] != visiteur_piege :
                innocente.append(visiteur[0])



    elif role == "faux_vol":
        for visiteur in personnages.VISITEURS :
            innocente.append(visiteur[0])

    return implique, innocente


def cartes_trouvees(detective,verite) :
    cartes = []
    donnees = utils.charger_fichier("indices.json")

    for code in detective["indices_trouves"]:
        for indices in donnees :
            if indices["id"] == code :
                implique,innocente = _cibles(indices["role"],verite)
                indices["implique"] = implique
                indices["innocente"] = innocente
                cartes.append(indices)

    return cartes





def analyser(detective,verite) :
    scores={}
    hypothese=[]

    for code in verite["scores_de_base"] :
        scores[code]= verite["scores_de_base"][code]

    for indice in cartes_trouvees(detective,verite) :
        for code in indice["implique"]:
            scores[code] += 15

        for code in indice["innocente"]:
            scores[code] -= 20

    for code in scores:
        if scores[code] > 100:
            scores[code] = 100
        elif scores[code] < 0:
            scores[code] = 0

        nom = personnages.CODES[code]

        if scores[code] >= 70:
            hypothese.append(nom + " : très suspect, concentrer les recherches.")

        elif scores[code] >= 45:
            hypothese.append(nom + " : suspect, à interroger en priorité.")

        elif scores[code] <= 10:
            hypothese.append(nom + " : quasiment innocenté.")

    detective["hypotheses"] = hypothese
    return scores


def afficher_cartes(detective,verite):
    for indice in cartes_trouvees(detective,verite) :
        print(indice["titre"])
        print(indice["texte"])
        print()

def afficher_scores(scores):
    for code,score in utils.trier(scores) :
        print(personnages.CODES[code], ":", score, "/100")









