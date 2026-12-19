import random
from utils import charger_fichier
def _charger_enigme(identifiant):
    for enigme in charger_fichier("enigmes.json"):
        if enigme["id"] == identifiant:
    return enigme
    return {}

def _normaliser(texte):
    texte = texte.strip().lower()
    accents = {"a": "àâäáã", "e": "éèêë", "i": "îïíì","o": "ôöóòõ", "u": "ùûüú", "c": "ç","y": "ÿ", "n": "ñ"}
    for lettre in accents:
        for accent in accents[lettre]:
            texte = texte.replace(accent, lettre)
    return texte

def enigme_logique(detective):
    enigme = _charger_enigme("E01")
    if enigme == {}:
        return False
    print(enigme["question"])
    for i in range(3):
        reponse = input("Code : ").strip()
        if reponse == enigme["reponse"]:
            detective["score"] += 10
            return True
        print("Mauvaise réponse.")
        if i < 2:
            print(enigme["indice"])
    detective["score"] -= 10
    return False


def mots_cles(detective):
    enigme = _charger_enigme("E02")
    if enigme == {}:
        return False
    print(enigme["texte"])
    print(enigme["question"])
    for i in range(3):
        reponse = _normaliser(input("Mot-clé : "))
        if reponse == _normaliser(enigme["reponse"]):
            detective["score"] += 10
            return True
        detective["score"] -= 2
        print("Mauvaise réponse.")
    print("Bonne réponse :", enigme["reponse"])
    return False


def incoherence(detective, verite):
    enigme = _charger_enigme("E03")
    if enigme == {}:
        return False

    type_affaire = verite["type_affaire"]
    if type_affaire not in enigme["versions"]:
        return False
    version = enigme["versions"][type_affaire]
    print(version["question"])
    for lettre in version["choix"]:
        print(lettre, version["choix"][lettre])
    tentatives = 0
    while tentatives < 3:
        reponse = input("Votre choix : ").strip().upper()
        if reponse not in version["choix"]:
            print("Choix invalide.")
        elif reponse == version["reponse"].upper():
            detective["score"] += 10
            return True
        else:
            tentatives += 1
            detective["score"] -= 3
            print("Mauvaise réponse.")
    print("Bonne réponse :", version["reponse"])
    return False



