import random
from personnages import VISITEURS, EMPLOYES
from utils import charger_fichier


def trouver_personne(code):
    for personne in VISITEURS:
        if personne[0] == code:
            return ("visiteur", personne[1], personne[2])
    for personne in EMPLOYES:
        if personne[0] == code:
            return ("employe", personne[1], personne[2])
    return (None, None, None)


def interroger(detective, code, verite, contexte):
    categorie, nom, role = trouver_personne(code)
    if categorie is None:
        print("Personne inconnue.")
        return
    impliquee = code == verite["coupable_principal"] or code == verite["complice"]
    fiche = {}
    for entree in charger_fichier("temoignages.json"):
        if entree["code"] == code:
            fiche = entree
    branche = fiche["coupable"] if impliquee else fiche["innocent"]
    temoignage = random.choice(branche)
    nerveux = impliquee
    if random.randint(1, 10) <= 3:
        nerveux = not nerveux
    print(f"\nVous interrogez {nom}, {role} (présent(e) hier soir).")
    print(f"  {nom} déclare : « {temoignage} »")
    if nerveux:
        print("  (Micro-attitude : le témoin semble nerveux et hésite.)")
    else:
        print("  (Micro-attitude : le témoin est calme et répond avec précision.)")
    if code not in contexte["interroges"]:
        contexte["interroges"].append(code)
        detective["score"] += 5
    if categorie == "visiteur" and code not in detective["suspects_identifies"]:
        detective["suspects_identifies"].append(code)
