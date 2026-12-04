<?php

require_once 'init.php';

$_SESSION['NO_UTILISATEUR'] = 1;
$_SESSION['PRENOM'] = 'Test';
$_SESSION['NOM'] = 'Utilisateur';
$_SESSION['TYPE_UTI'] = 'Administrateur';

echo "Session de test activee.";

echo '<br><a href="reservation_rechercher.php">
        Tester la recherche
      </a>';

echo '<br><a href="deconnexion.php">
        Tester la deconnexion
      </a>';
php -r 'require "init.php"; var_dump(function_exists("verifierConnexion"), function_exists("h"), function_exists("messageErreurOracle"));'
