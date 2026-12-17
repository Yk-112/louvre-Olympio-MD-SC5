import copy
import os
import time
from utils import chemin, charger_fichier, ecrire_json


def verifier():
    if not os.path.exists(chemin("sauvegarde.json")):
        return False
    if os.path.getsize(chemin("sauvegarde.json")) == 0:
        return False
    donnees = charger_fichier("sauvegarde.json")
    for cle in ("detective", "contexte", "verite"):
        if donnees.get(cle) is None:
            return False
    return True


def charger():
    donnees = charger_fichier("sauvegarde.json")
    return donnees["detective"], donnees["contexte"], donnees["verite"]


def sauvegarder(detective, contexte, verite):
    donnees = {
        "detective": copy.deepcopy(detective),
        "contexte": copy.deepcopy(contexte),
        "verite": copy.deepcopy(verite),
        "sauvegarde_le": time.strftime("%d/%m/%Y %H:%M:%S"),
    }
    ecrire_json(donnees, "sauvegarde.json")


def effacer():
    ecrire_json({"detective": None, "contexte": None, "verite": None, "sauvegarde_le": None}, "sauvegarde.json")
