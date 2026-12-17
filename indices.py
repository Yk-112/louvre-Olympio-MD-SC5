from personnages import VISITEURS, CODES
from utils import charger_fichier, trier


def choisir_indices(type_affaire):
    if type_affaire == "faux_vol":
        return ["I01", "I07", "I09", "I10"]
    indices = ["I01", "I02", "I03", "I04", "I05", "I06", "I07"]
    if type_affaire == "mise_en_scene":
        indices.append("I08")
    return indices


def _cibles(role, verite):
    implique = []
    innocente = []
    coupable = verite["coupable_principal"]
    complice = verite["complice"]
    piegee = verite["innocente"]
    type_affaire = verite["type_affaire"]
    if role in ("contournement_alarme", "temoignage_contradictoire"):
        cible = complice if complice is not None else coupable
        if cible is not None:
            implique.append(cible)
    elif role in ("empreinte_gants", "chronologie_trou"):
        if coupable is not None:
            implique.append(coupable)
    elif role == "extrait_camera":
        if type_affaire == "mise_en_scene":
            if piegee is not None:
                implique.append(piegee)
        elif coupable is not None:
            implique.append(coupable)
    elif role == "mise_en_scene":
        if piegee is not None:
            implique.append(piegee)
    elif role == "alibi_solide":
        for visiteur in VISITEURS:
            if visiteur[0] != coupable and visiteur[0] != piegee:
                innocente.append(visiteur[0])
    elif role == "faux_vol":
        for visiteur in VISITEURS:
            innocente.append(visiteur[0])
    return implique, innocente


def cartes_trouvees(detective, verite):
    cartes = []
    for carte in charger_fichier("indices.json"):
        if carte["id"] in detective["indices_trouves"]:
            implique, innocente = _cibles(carte["role"], verite)
            carte_enrichie = dict(carte)
            carte_enrichie["implique"] = implique
            carte_enrichie["innocente"] = innocente
            cartes.append(carte_enrichie)
    return cartes


def analyser(detective, verite):
    scores = dict(verite["scores_de_base"])
    for carte in cartes_trouvees(detective, verite):
        for code in carte["implique"]:
            if code in scores:
                scores[code] = min(100, scores[code] + 15)
        for code in carte["innocente"]:
            if code in scores:
                scores[code] = max(0, scores[code] - 20)
    hypotheses = []
    for code, score in trier(scores):
        nom = CODES[code]
        if score >= 70:
            hypotheses.append(f"{nom} : très suspect — concentrez vos recherches.")
        elif score >= 45:
            hypotheses.append(f"{nom} : suspect — il doit être interrogé en priorité.")
        elif score <= 10:
            hypotheses.append(f"{nom} : quasiment innocenté.")
    detective["hypotheses"] = hypotheses
    return scores


def afficher_cartes(detective, verite):
    for carte in cartes_trouvees(detective, verite):
        print(f"\n  ◈ {carte['titre']}")
        print(f"    {carte['texte']}")


def afficher_scores(scores):
    for rang, (code, score) in enumerate(trier(scores)):
        marque = " ◄" if rang == 0 else ""
        print(f"  {CODES[code]:<25}{score:>3}{marque}")
