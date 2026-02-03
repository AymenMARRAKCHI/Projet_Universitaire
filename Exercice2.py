#  Échiquier d’étoiles
while True:
    num = int(input("Choisir un nombre entre 5 et 10 : "))
    if 5 <= num <= 10:
        break
    print("Le nombre saisi n'est pas valide. Veuillez réessayer.")

# Affichage de l'échiquier d'étoiles avec une séparation de 2 espaces
for i in range(num):
    for j in range(num):
        if (i + j) % 2 == 0:
            print("* ", end="")
        else:
            print("  ", end="")
    print()
