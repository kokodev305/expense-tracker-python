import csv
import os

FICHIER = "depenses_v2.txt"
CATEGORIES = ["nourriture", "transport", "logement", "loisirs", "autre"]
SEPARATEUR = ","
DECIMAL = "."
depenses = []

try:
    f = open(FICHIER, "r")
    for ligne in f:
        ligne = ligne.strip()
        if ligne != "":
            desc, cat, montant = ligne.split(";")
            depenses.append({"desc": desc, "cat": cat, "montant": float(montant)})
    f.close()
except FileNotFoundError:
    pass


def sauvegarder():
    f = open(FICHIER, "w")
    for d in depenses:
        f.write(d["desc"] + ";" + d["cat"] + ";" + str(d["montant"]) + "\n")
    f.close()


def total():
    somme = 0
    for d in depenses:
        somme = somme + d["montant"]
    return somme


def total_par_categorie():
    totaux = {}
    for d in depenses:
        cat = d["cat"]
        if cat in totaux:
            totaux[cat] = totaux[cat] + d["montant"]
        else:
            totaux[cat] = d["montant"]
    return totaux


def afficher():
    if len(depenses) == 0:
        print("Aucune dépense.")
    for i in range(len(depenses)):
        d = depenses[i]
        print(i + 1, "-", d["desc"], "(" + d["cat"] + ") :", d["montant"], "DA")


def choisir_categorie():
    for i in range(len(CATEGORIES)):
        print(i + 1, "=", CATEGORIES[i])
    try:
        n = int(input("Catégorie (numéro) : "))
        if 1 <= n <= len(CATEGORIES):
            return CATEGORIES[n - 1]
    except ValueError:
        pass
    return None


def exporter():
    dossiers = ["/storage/emulated/0/Download", "."]
    for dossier in dossiers:
        chemin = os.path.join(dossier, "depenses.csv")
        try:
            f = open(chemin, "w", newline="", encoding="utf-8-sig")
            ecrivain = csv.writer(f, delimiter=SEPARATEUR)
            ecrivain.writerow(["Description", "Catégorie", "Montant (DA)"])
            for d in depenses:
                ecrivain.writerow([d["desc"], d["cat"], str(d["montant"]).replace(".", DECIMAL)])
            ecrivain.writerow(["TOTAL", "", str(total()).replace(".", DECIMAL)])
            f.close()
            print("Fichier créé :", os.path.abspath(chemin))
            return
        except Exception as e:
            print("Impossible dans", dossier, ":", e)
    print("Export impossible")


while True:
    print("1=Ajouter 2=Voir 3=Total 4=Par catégorie")
    choix = input("5=Supprimer 6=Exporter q=Quitter : ")

    if choix == "q":
        break

    elif choix == "1":
        desc = input("Description : ").replace(";", ",")
        cat = choisir_categorie()
        if cat is None:
            print("Catégorie invalide !")
            continue
        try:
            montant = float(input("Montant (DA) : "))
        except ValueError:
            print("Montant invalide !")
            continue
        if montant <= 0:
            print("Le montant doit être positif !")
            continue
        depenses.append({"desc": desc, "cat": cat, "montant": montant})
        sauvegarder()
        print("Ajouté !")

    elif choix == "2":
        afficher()

    elif choix == "3":
        print("Total :", total(), "DA")

    elif choix == "4":
        totaux = total_par_categorie()
        for cat in totaux:
            print(cat, ":", totaux[cat], "DA")

    elif choix == "5":
        afficher()
        try:
            n = int(input("Numéro à supprimer : "))
            if 1 <= n <= len(depenses):
                depenses.pop(n - 1)
                sauvegarder()
                print("Supprimé !")
            else:
                print("Numéro inexistant")
        except ValueError:
            print("Numéro invalide !")

    elif choix == "6":
        exporter()

    else:
        print("Choix inconnu")

print("Au revoir !")