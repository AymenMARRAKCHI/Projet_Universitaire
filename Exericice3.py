# Déterminer cote
tableau_cote = {
    (90, 100): "A",
    (80, 89): "B",
    (70, 79): "C",
    (60, 69): "D",
    (0, 59): "E"
}


# Fonction pour valider la note saisie par l'utilisateur
def valider_note(note_specifique):
    return 0 <= note_specifique <= 100


# Demande à l'utilisateur d'entrer une note valide entre 0 et 100
while True:
    note = int(input("Veuillez entrer une note entre 0 et 100 : "))
    if valider_note(note):
        break
    print("La note saisie n'est pas valide. Veuillez réessayer.")

# Trouver la Cote qui correspond à la note choisi
cote_correspondante = None
for intervalle, cote in tableau_cote.items():
    if intervalle[0] <= note <= intervalle[1]:
        cote_correspondante = cote
        break

# Affichage de la cote correspondante à la note saisie
print("La cote correspondante à la note", note, "est :", cote_correspondante)
