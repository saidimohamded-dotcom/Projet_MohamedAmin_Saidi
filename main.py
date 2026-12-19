# Demander un nombre entier et vérifier la saisie
def lire_entier(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Erreur : veuillez entrer un nombre entier.")

# Calculer le PGCD avec la méthode d'Euclide
def calculer_pgcd(a,b):
    a = abs(a)
    b = abs(b)
    while b != 0:
        reste = a % b
        a = b
        b = reste
    return a

# Calculer le PPCM à partir du PGCD
def calculer_ppcm(a, b):
    if a == 0 or b == 0:
        return 0
    else:
        return abs(a * b) // calculer_pgcd(a,b)

# Demander deux nombres entiers à l'utilisateur
a = lire_entier("Entrez le premier nombre entier :")
b = lire_entier("Entrez le deuxième nombre entier :")

# Calculer puis afficher les résultats
pgcd = calculer_pgcd(a,b)
ppcm = calculer_ppcm(a,b)
print("Nombres saisis :", a, "et", b)
print("Le PGCD est :",pgcd)
print("Le PPCM est :",ppcm)
