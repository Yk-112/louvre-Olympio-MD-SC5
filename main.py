import sys
import time
from jeu import debuter_enquete


def titre():
    print("=" * 62)
    print("            LE MYSTÈRE DU LOUVRE — Enquête au musée")
    print("=" * 62)
    print("Paris, une nuit de mars. Quatre bijoux majeurs disparaissent")
    print("de la Galerie d'Apollon du Louvre.")
    print("Un appel du musée vous confie la mission de résoudre l'affaire.")
    print("=" * 62)


def main():
    while True:
        nom = input("Entrez votre nom de détective (ou 'q' pour quitter) : ").strip()
        if nom.lower() == "q":
            print("Enquête abandonnée.")
            sys.exit()
        if nom and nom.replace(" ", "").replace("-", "").isalpha():
            break
        print("Nom invalide : utilisez uniquement des lettres, espaces ou tirets.")
    detective = {
        "nom": nom,
        "chapitre": 1,
        "score": 0,
        "suspects_identifies": [],
        "indices_trouves": [],
    }
    titre()
    time.sleep(1)
    print(f"\nBienvenue, Détective {nom}. L'enquête commence !")
    time.sleep(1)
    debuter_enquete(detective)


if __name__ == "__main__":
    main()
