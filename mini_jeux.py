import unicodedata
from utils import charger_fichier, saisie_non_vide


def _charger_enigme(identifiant):
    for enigme in charger_fichier("enigmes.json"):
        if enigme["id"] == identifiant:
            return enigme
    return {}


def _normaliser(texte):
    texte = texte.strip().lower()
    decompose = unicodedata.normalize("NFD", texte)
    return "".join(caractere for caractere in decompose if unicodedata.category(caractere) != "Mn")


def enigme_logique(detective):
    enigme = _charger_enigme("E01")
    print("\n--- ÉNIGME LOGIQUE ---")
    print(enigme["question"])
    tentatives = 3
    while tentatives > 0:
        saisie = saisie_non_vide("Code (3 chiffres) : ")
        if not (saisie.isdigit() and len(saisie) == 3):
            print("Veuillez saisir exactement 3 chiffres.")
            continue
        if saisie == enigme["reponse"]:
            print("Bien vu ! Le voyant passe au vert.")
            detective["score"] += 10
            return True
        tentatives -= 1
        if tentatives > 0:
            print(f"Code refusé ({tentatives} tentative(s) restante(s)). Indice : {enigme['indice']}")
    print("Trois échecs : vous forcez la porte avec un pied-de-biche (−10 points).")
    detective["score"] -= 10
    return False


def mots_cles(detective):
    enigme = _charger_enigme("E02")
    print("\n--- RECHERCHE DE MOTS-CLÉS ---")
    print("Contenu du registre (clé USB trouvée dans le bureau de la sécurité) :")
    print(f"  « {enigme['texte']} »")
    print("Quel mot-clé revient le plus souvent dans ce registre ?")
    tentatives = 3
    while tentatives > 0:
        saisie = saisie_non_vide("Mot-clé : ")
        if _normaliser(saisie) == _normaliser(enigme["reponse"]):
            print("Exact. Ce détail confirme plusieurs présences.")
            detective["score"] += 10
            return True
        tentatives -= 1
        detective["score"] -= 2
        if tentatives > 0:
            print(f"Raté ({tentatives} tentative(s) restante(s)). Indice : {enigme['indice']}")
    print(f"La bonne réponse était : {enigme['reponse']}.")
    return False
