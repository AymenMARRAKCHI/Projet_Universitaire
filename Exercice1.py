import math as m


# Fonction pour calculer la distance entre deux points
def calculer_distance(X1, Y1, X2, Y2):
    distance_entre_deux_points = m.sqrt((X2 - X1) ** 2 + (Y2 - Y1) ** 2)
    return distance_entre_deux_points


# Demande à l'utilisateur d'entrer les coordonnées des deux points
x1 = float(input("enter num "))
y1 = float(input("enter num "))
x2 = float(input("enter num "))
y2 = float(input("enter num "))

# La fonction est appelée pour effectuer le calcul de la distance.
distance = calculer_distance(x1, y1, x2, y2)

# Affichage du résultat
print("La distance entre les deux points est :", distance)
