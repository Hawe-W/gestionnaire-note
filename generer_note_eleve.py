import random

def est_admis(note):
    return note >= 10

def resultat(note):
    if est_admis(note):
        return "Admis"
    else:
        return "Refusé"

nom = input("Nom de l'élève : ")

note = random.randint(0, 20)

decision = resultat(note)

print()
print("---------- RESULTAT ----------")
print("Nom :", nom)
print("Note générée ", note)
print("Décision :", decision)

fichier = open("eleves.txt", "a")

fichier.write(
    f"Nom : {nom} | Note : {note} | Résultat : {decision}\n"
)

fichier.close()

print()
print("Informations enregistées.")