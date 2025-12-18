#Exercice 1

def palindromes(liste):
    resultat = []
    for n in liste:
        texte = str(n)
        if texte == texte[::-1]:
            resultat.append(n)
    return resultat



nombres = [121, 345, 44, 10, 909, 87]
print(palindromes(nombres))  # Output: [121, 44, 909]