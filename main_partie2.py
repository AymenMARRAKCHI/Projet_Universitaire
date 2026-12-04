
<?php

require_once 'init.php';

verifierConnexion();

if ($_SESSION['TYPE_UTI'] !== 'Guide') {
    header('Location: index.php');
    exit;
}

$voyage = false;
$message = '';

$autobus = isset($_GET['autobus'])
    ? filter_var($_GET['autobus'], FILTER_VALIDATE_INT)
    : false;

$date = isset($_GET['date'])
    ? $_GET['date'] : '';

$dateValide = DateTime::createFromFormat('!Y-m-d', $date);

$guide = $_SESSION['NO_UTILISATEUR'];

if ($autobus === false || !$dateValide ||
    $dateValide->format('Y-m-d') !== $date) {

    $message = "Parametres du voyage invalides.";

} else {

    $sql = "SELECT
                V.NO_AUTOBUS_VOY,
                TO_CHAR(V.DATE_VOYAGE, 'YYYY-MM-DD')
                    AS DATE_VOYAGE,
                V.DESTINATION_VOY,
                G.NOM_GUI,
                V.HEURE_REPAS_VOY,
                V.HEURE_RETOUR_VOY,
                T.NOM_TRA,
                A.MARQUE_AUT,
                A.ANNEE_AUT,
                A.NB_PLACE_AUT,
                V.CHEMIN_PHOTO_PROMO_VOY,
                V.NOTE_VOY
            FROM TP2_VOYAGE V
            JOIN TP2_GUIDE G
                ON V.NO_GUIDE = G.NO_GUIDE
            JOIN TP2_AUTOBUS A
                ON V.NO_SERIE_AUTOBUS =
                   A.NO_SERIE_AUTOBUS
            JOIN TP2_TRANSPORTEUR T
                ON A.CODE_TRANSPORTEUR =
                   T.CODE_TRANSPORTEUR
            WHERE V.NO_AUTOBUS_VOY = :autobus
            AND V.DATE_VOYAGE =
                TO_DATE(:date_voyage, 'YYYY-MM-DD')
            AND V.NO_GUIDE = :guide";

    $requete = oci_parse($connexion, $sql);

    oci_bind_by_name($requete, ':autobus', $autobus);
    oci_bind_by_name($requete, ':date_voyage', $date);
    oci_bind_by_name($requete, ':guide', $guide);

    if (@oci_execute($requete)) {

        $voyage = oci_fetch_assoc($requete);

        if (!$voyage) {
            $message = "Voyage introuvable ou inaccessible.";
        }

    } else {

        $message = messageErreurOracle(
            oci_error($requete)
        );
    }

    oci_free_statement($requete);
}

?>

<!DOCTYPE html>
<html lang="fr">

<head>
    <meta charset="UTF-8">
    <title>Détails du voyage</title>
</head>

<body>

<?php include 'entete.php'; ?>

<h1>Détails du voyage</h1>

<?php if ($message !== '') { ?>

    <p style="color: red;">
        <?php echo h($message); ?>
    </p>

<?php } ?>

<?php if ($voyage) { ?>

<table cellpadding="8">

    <tr>
        <th>Numéro d'autobus</th>
        <td><?php echo h($voyage['NO_AUTOBUS_VOY']); ?></td>
    </tr>

    <tr>
        <th>Date du voyage</th>
        <td><?php echo h($voyage['DATE_VOYAGE']); ?></td>
    </tr>

    <tr>
        <th>Destination</th>
        <td><?php echo h($voyage['DESTINATION_VOY']); ?></td>
    </tr>

    <tr>
        <th>Guide</th>
        <td><?php echo h($voyage['NOM_GUI']); ?></td>
    </tr>

    <tr>
        <th>Heure du repas</th>
        <td><?php echo h($voyage['HEURE_REPAS_VOY']); ?></td>
    </tr>

    <tr>
        <th>Heure du retour</th>
        <td><?php echo h($voyage['HEURE_RETOUR_VOY']); ?></td>
    </tr>

    <tr>
        <th>Transporteur</th>
        <td><?php echo h($voyage['NOM_TRA']); ?></td>
    </tr>

    <tr>
        <th>Marque</th>
        <td><?php echo h($voyage['MARQUE_AUT']); ?></td>
    </tr>

    <tr>
        <th>Année</th>
        <td><?php echo h($voyage['ANNEE_AUT']); ?></td>
    </tr>

    <tr>
        <th>Nombre de places</th>
        <td><?php echo h($voyage['NB_PLACE_AUT']); ?></td>
    </tr>

    <tr>
        <th>Note</th>
        <td><?php echo h($voyage['NOTE_VOY']); ?></td>
    </tr>

</table>

<h2>Promotion</h2>

<?php if (!empty($voyage['CHEMIN_PHOTO_PROMO_VOY'])) { ?>

    <img
        src="<?php echo h($voyage['CHEMIN_PHOTO_PROMO_VOY']); ?>"
        alt="Promotion du voyage"
        width="400">

<?php } ?>

<?php } ?>

<p>
    <a href="liste_voyages.php">
        Retour à la liste des voyages
    </a>
</p>

<?php include 'footer.php'; ?>

</body>
</html>
