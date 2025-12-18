
#Exercice 22

jours = int(input("Entrez le nombre de jours dans le mois : "))
debut = int(input("Entrez le premier jour du mois : 1 pour lundi, 7 pour dimanche : "))

jours_semaine = ["LUN", "MAR", "MER", "JEU", "VEN", "SAM", "DIM"]


for j in jours_semaine:
    print(j, end=" ")
print()

position = debut - 1

for _ in range(position*4):
         print(" ", end="")

for jour in range(1, jours + 1):
            print(f"{jour:2} ", end=" ")
            position += 1
            if position == 7:
                print()
                position = 0