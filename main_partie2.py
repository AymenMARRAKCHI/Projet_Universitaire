<?php
require_once 'init.php';
?>

<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>Rechercher une réservation</title>
</head>
<body>

<?php include 'entete.php'; ?>

<h1>Rechercher une réservation</h1>

<form action="liste_reservations.php" method="get">

    <label for="destination">Destination :</label>
    <input type="text" id="destination"
           name="destination">
    <br><br>

    <label for="nom_client">Nom du client :</label>
    <input type="text" id="nom_client"
           name="nom_client">
    <br><br>

    <label for="date_debut">Date de début :</label>
    <input type="date" id="date_debut"
           name="date_debut">
    <br><br>

    <label for="date_fin">Date de fin :</label>
    <input type="date" id="date_fin"
           name="date_fin">
    <br><br>

    <input type="hidden" name="recherche" value="1">

    <button type="submit">OK</button>

    <button type="button"
        onclick="window.location.href='liste_reservations.php'">
        Annuler
    </button>

</form>

<?php include 'footer.php'; ?>

</body>
</html>
