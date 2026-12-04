<?php
require_once 'init.php';

verifierConnexion();

$prenom = isset($_SESSION['PRENOM'])
    ? $_SESSION['PRENOM'] : '';

$nom = isset($_SESSION['NOM'])
    ? $_SESSION['NOM'] : '';

$type = $_SESSION['TYPE_UTI'];
?>

<div style="text-align: right;">

    Bienvenue
    <?php echo h($prenom . ' ' . $nom); ?>

    (<?php echo h($type); ?>)

    <a href="deconnexion.php">
        Déconnecter
    </a>

</div>

<hr>
