import utils
def choisir_indices(type_affaire):
    if type_affaire == "faux vol":
        l_indices=["I01","I07","I09","I10"]
    else:
        l_indices=["I01","I02","I03","I04","I05","I06","I07"]
        if type_affaire == "mise_en_scene":
            l_indices.append("I08")
        return(l_indices)

