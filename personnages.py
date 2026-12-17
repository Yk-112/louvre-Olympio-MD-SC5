from utils import charger_fichier


def _lire_personnages(nom_fichier):
    personnages = []
    for personne in charger_fichier(nom_fichier):
        personnages.append((personne["code"], personne["nom"], personne["role"]))
    return tuple(personnages)


VISITEURS = _lire_personnages("visiteurs.json")
EMPLOYES = _lire_personnages("employes.json")

CODES = {}
for personne in VISITEURS + EMPLOYES:
    CODES[personne[0]] = personne[1]
