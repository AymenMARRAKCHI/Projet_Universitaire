# Constantes pour la durée de la session, d'un mois et d'une semaine
duree_en_jour_durant_la_seesion = 105
duree_en_jour_durant_le_mois = 30
duree_en_jour_durant_la_semaine = 7

# Demande à l'utilisateur d'entrer le nombre de jours écoulés
jours_ecoules = int(input("Veuillez entrer le nombre de jours écoulés depuis le début de la session : "))

# Vérification de la validité du nombre de jours écoulés
if jours_ecoules > 0 and jours_ecoules < duree_en_jour_durant_la_seesion == 105:
    # Calcul du nombre de mois, semaines et jours restants
    jours_restants = duree_en_jour_durant_la_seesion = 105 - jours_ecoules
    mois_restants = jours_restants // duree_en_jour_durant_le_mois
    semaines_restantes = (jours_restants % duree_en_jour_durant_le_mois) // duree_en_jour_durant_la_semaine
    jours_restants = (jours_restants % duree_en_jour_durant_le_mois) % duree_en_jour_durant_la_semaine

    # Affichage du résultat
    print("Nombre de mois restants:", mois_restants, "mois")
    print("Nombre de semaines restantes:", semaines_restantes, "semaine(s)")
    print("Nombre de jours restants:", jours_restants, "jour(s)")
else:
    print("Le nombre de jours saisi n'est pas valide.")
