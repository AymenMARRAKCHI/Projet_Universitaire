
<?php

function ajouterFiltresRecherche(&$sql, &$params)
{
    $destination = isset($_GET['destination'])
        ? trim($_GET['destination']) : '';

    $nom = isset($_GET['nom_client'])
        ? trim($_GET['nom_client']) : '';

    $debut = isset($_GET['date_debut'])
        ? $_GET['date_debut'] : '';

    $fin = isset($_GET['date_fin'])
        ? $_GET['date_fin'] : '';

    foreach (array($debut, $fin) as $date) {

        if ($date !== '') {

            $d = DateTime::createFromFormat('!Y-m-d', $date);

            if (!$d || $d->format('Y-m-d') !== $date) {
                return "Une date saisie est invalide.";
            }
        }
    }

    if ($debut !== '' && $fin !== '' && $debut > $fin) {
        return "La date de debut doit preceder la date de fin.";
    }

    if ($destination !== '') {

        $sql .= " AND UPPER(V.DESTINATION_VOY)
                  LIKE UPPER(:destination)";

        $params[':destination'] = '%' . $destination . '%';
    }

    if ($nom !== '') {

        $sql .= " AND UPPER(C.NOM_CLI)
                  LIKE UPPER(:nom_client)";

        $params[':nom_client'] = '%' . $nom . '%';
    }

    if ($debut !== '') {

        $sql .= " AND R.DATE_VOYAGE >=
                  TO_DATE(:date_debut, 'YYYY-MM-DD')";

        $params[':date_debut'] = $debut;
    }

    if ($fin !== '') {

        $sql .= " AND R.DATE_VOYAGE <
                  TO_DATE(:date_fin, 'YYYY-MM-DD') + 1";

        $params[':date_fin'] = $fin;
    }

    return '';
}
