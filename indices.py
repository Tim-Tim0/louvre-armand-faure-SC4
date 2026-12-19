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
        else :
            implique.append(coupable_pricipal)

    elif role == "empreinte_gants" or role == "chronologie_trou" :
        implique.append(coupable_pricipal)

    elif role == "extrait_camera":
        if type_affaire == "mise en scene" :
            implique.append(visiteur_piege)
        else :
            implique.append(coupable_pricipal)


    elif role == "mise_en_scene":
        implique.append(visiteur_piege)

    elif role == "alibi_solide":
        innocente.append(visiteur_piege)



    elif role == "faux_vol":



    return(implique, innocente)




def analyser(detective,verite) :
    scores={}
    hypothese=[]

    for code in ["scores_de_base"] :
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

        if scores[code] >= 70:
            hypothese.append(nom , " : tres suspect")

        elif scores[code] >= 45:
            hypothese.append(nom , " : suspect")

        elif scores[code] <= 10:
            hypothese.append(nom , " : quasiment innocente")

    detective["hypotheses"] = hypotheses

    return scores


def afficher_cartes(detective,verite):

def afficher_scores(scores)








