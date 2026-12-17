import json
import os


def chemin(nom):
    return os.path.join("data", nom)


def charger_fichier(nom):
    with open(chemin(nom), "r", encoding="utf-8") as fichier:
        return json.load(fichier)


def ecrire_json(donnees, nom):
    with open(chemin(nom), "w", encoding="utf-8") as fichier:
        json.dump(donnees, fichier, ensure_ascii=False, indent=4)


def noter_au_journal(message):
    with open(chemin("journal_enquete.txt"), "a", encoding="utf-8") as fichier:
        fichier.write(message + "\n")


def remplacer_rapport(contenu):
    with open(chemin("rapport_final.txt"), "w", encoding="utf-8") as fichier:
        fichier.write(contenu)


def trier(scores):
    liste = list(scores.items())
    for i in range(len(liste)):
        for j in range(i + 1, len(liste)):
            if liste[j][1] > liste[i][1]:
                liste[i], liste[j] = liste[j], liste[i]
    return liste


def saisie_non_vide(message):
    while True:
        saisie = input(message).strip()
        if saisie:
            return saisie
        print("La saisie ne peut pas être vide.")
