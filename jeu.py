import random
import sauvegarde
from enquete import interroger
from indices import choisir_indices
from mini_jeux import enigme_logique, mots_cles
from personnages import VISITEURS, EMPLOYES, CODES
from utils import charger_fichier, ecrire_json, noter_au_journal

TYPES_AFFAIRE = ["voleur_unique", "voleur_complice", "mise_en_scene", "faux_vol"]

def entrer():
    input("\nAppuyez sur Entrée pour continuer… ")


def _entete(titre):
    print("=" * 62)
    print(titre)
    print("=" * 62)


def _montant(valeur):
    return f"{valeur:,}".replace(",", " ") + " €"


def _generer_partie():
    type_affaire = random.choice(TYPES_AFFAIRE)
    codes_visiteurs = [personne[0] for personne in VISITEURS]
    codes_employes = [personne[0] for personne in EMPLOYES]
    coupable = None
    complice = None
    innocente = None
    if type_affaire != "faux_vol":
        coupable = random.choice(codes_visiteurs)
    if type_affaire == "voleur_complice":
        complice = random.choice(codes_employes)
    if type_affaire == "mise_en_scene":
        innocente = random.choice([code for code in codes_visiteurs if code != coupable])
    scores_de_base = {}
    for code in codes_visiteurs + codes_employes:
        scores_de_base[code] = random.randint(5, 30)
    vol_au_depart = 0
    for objet in charger_fichier("objets_voles.json"):
        vol_au_depart += objet["valeur_estimee"]
    verite = {
        "coupable_principal": coupable,
        "complice": complice,
        "type_affaire": type_affaire,
        "innocente": innocente,
        "vol_au_depart": vol_au_depart,
        "scores_de_base": scores_de_base,
    }
    ecrire_json(verite, "verite_partie.json")
    return verite


def _afficher_etat(detective, verite):
    print(f"\n--- État de l'enquête — Chapitre {detective['chapitre']} ---")
    print(f"Score du détective : {detective['score']}")
    suspects = [CODES[code] for code in detective["suspects_identifies"]]
    print(f"Suspects identifiés ({len(suspects)}/{len(VISITEURS)}) : {', '.join(suspects)}")
    total_indices = len(choisir_indices(verite["type_affaire"]))
    print(f"Indices trouvés ({len(detective['indices_trouves'])}/{total_indices}) : {', '.join(detective['indices_trouves'])}")


def _relever_indice(detective, code, verite):
    if code in choisir_indices(verite["type_affaire"]) and code not in detective["indices_trouves"]:
        detective["indices_trouves"].append(code)
        print(f"  [+ Indice {code} ajouté à votre dossier]")


def _chapitre1(detective, contexte, verite):
    _entete("CHAPITRE 1 — DÉCOUVERTE DU VOL")
    print("\nParis, 8 h 05. Une nuit froide de mars vient de s'achever.")
    print("Le téléphone sonne : le directeur du musée du Louvre est au bout du fil.")
    print(f"\n« Détective {detective['nom']}, il faut venir immédiatement ! Cette nuit, la Galerie d'Apollon a été dérobée. Quatre pièces majeures ont disparu. »")
    print("\nListe des pièces disparues :")
    for objet in charger_fichier("objets_voles.json"):
        print(f"  • {objet['id']} — {objet['nom']} — vitrine {objet['vitrine']}, {objet['emplacement']} — {_montant(objet['valeur_estimee'])}")
    print(f"  Valeur totale estimée : {_montant(verite['vol_au_depart'])}")
    print("\nVous gagnez la Galerie d'Apollon : quatre vitrines vides, un sas d'alarme neutralisé, et un personnel sous le choc. L'enquête commence.")
    noter_au_journal(f"Chapitre 1 — découverte du vol. Valeur estimée : {_montant(verite['vol_au_depart'])}.")
    detective["chapitre"] = 2
    entrer()


def _chapitre2(detective, contexte, verite):
    _entete("CHAPITRE 2 — INSPECTION DE LA SCÈNE")
    print("\nLa scène est bouclée, rubalises déployées. Vous examinez les vitrines :")
    print("les serrures V12, V14, V16 et V18 présentent des micro-rayures récentes,")
    print("et le système d'alarme a été neutralisé de 23 h 52 à 00 h 01.")
    _relever_indice(detective, "I01", verite)
    print("\nSeule une personne connaissant le code de maintenance a pu agir ainsi.")
    print("Le directeur vous confie les accès : « Ouvrez la salle des caméras pour consulter les enregistrements de la nuit. »")
    if enigme_logique(detective):
        print("\nLa salle des caméras est ouverte.")
    else:
        print("\nLa porte est forcée, mais vous accédez quand même aux images.")
    print("Les images sont copiées ; leur analyse demandera quelques heures (elle sera disponible au chapitre 4).")
    noter_au_journal("Chapitre 2 — inspection de la scène. Accès aux caméras obtenu.")
    detective["chapitre"] = 3
    entrer()


def _chapitre3(detective, contexte, verite):
    _entete("CHAPITRE 3 — INTERROGATOIRES")
    print(f"\n{len(VISITEURS)} visiteurs étaient présents au musée durant la nuit :")
    for code, nom, role in VISITEURS:
        print(f"  {code} — {nom} ({role})")
    print(f"\n{len(EMPLOYES)} employés étaient de service :")
    for code, nom, role in EMPLOYES:
        print(f"  {code} — {nom} ({role})")
    print("\nInterrogez les personnes une à une. Tapez un code (V01 à V07, E01 à E05), 'aide' pour rappeler la liste, ou 'suite' pour passer au chapitre suivant.")
    while True:
        saisie = input("\nCode : ").strip()
        if saisie.lower() == "suite":
            break
        if saisie.lower() == "aide":
            print(f"  Visiteurs : {VISITEURS[0][0]} à {VISITEURS[-1][0]}. Employés : {EMPLOYES[0][0]} à {EMPLOYES[-1][0]}.")
        elif saisie.upper() in CODES:
            interroger(detective, saisie.upper(), verite, contexte)
        else:
            print("Code inconnu. Tapez 'aide' pour voir les codes disponibles.")
    disponibles = choisir_indices(verite["type_affaire"])
    if "I03" in disponibles:
        print("\nAvant de quitter le musée, un gardien vous remet le registre de nuit retrouvé sur une clé USB dans le bureau de la sécurité.")
    _relever_indice(detective, "I03", verite)
    if mots_cles(detective):
        _relever_indice(detective, "I04", verite)
    else:
        print("Le registre reste inexploitable sans le bon mot-clé.")
    if "I05" in disponibles:
        print("\nEn recoupant les déclarations, vous repérez une contradiction nette.")
    _relever_indice(detective, "I05", verite)
    noter_au_journal(f"Chapitre 3 — interrogatoires. Personnes interrogées : {', '.join(contexte['interroges'])}.")
    detective["chapitre"] = 4
    entrer()


def debuter_enquete(detective):
    verite = None
    contexte = None

    if sauvegarde.verifier():
        reponse = input("Une partie sauvegardee a ete trouvee. La reprendre ? (o/n) : ").strip().lower()
        if reponse == "o":
            sauvegarde_detective, contexte, verite = sauvegarde.charger()
            detective.clear()
            detective.update(sauvegarde_detective)
            print("")
            print("Partie reprise, Detective " + detective["nom"] + ".")
            _afficher_etat(detective, verite)
            entrer()

    if verite is None:
        verite = _generer_partie()
        contexte = {"interroges": []}
        noter_au_journal("Nouvelle enquete ouverte.")

    chapitres = [_chapitre1, _chapitre2, _chapitre3]
    for numero in range(detective["chapitre"], 4):
        chapitres[numero - 1](detective, contexte, verite)
        sauvegarde.sauvegarder(detective, contexte, verite)

    print("")
    print("Fin de la version intermediaire : les chapitres 4 a 6 seront ajoutes dans le depot final.")
