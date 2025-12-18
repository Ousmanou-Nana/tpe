#Exercice 23

print("Jeu du pendu !!")

mot = "PYTHON"
mot = mot.upper()
taille = len(mot)

affichage = ["#" for _ in range(taille)]

for essai in range(6):
    lettre = input("Entrez une lettre : ").upper()
    trouve = False
    for i in range(taille):
        if mot[i] == lettre:
            affichage[i] = lettre
            trouve = True

    if not trouve:
        print(" ".join(["#" for _ in range(taille)]))
    else:
        print(" ".join(affichage))

proposition = input("Proposez le mot complet : ").upper()

if proposition == mot:
    print("GAGNE")
else:
    print("PERDU")