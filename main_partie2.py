Array
(
    [NO_UTILISATEUR] => 5
    [TYPE_UTI] => Guide
    [PRENOM] => Test
    [NOM] => Guide
)
PHP Warning:  DateTime::createFromFormat(): It is not safe to rely on the system's timezone settings. You are *required* to use the date.timezone setting or the date_default_timezone_set() function. In case you used any of those methods and you are still getting this warning, you most likely misspelled the timezone identifier. We selected the timezone 'UTC' for now, but please set date.timezone to select your timezone. in /var/www/html/TP3_EQUIPE20/voyage.php on line 21
PHP Stack trace:
PHP   1. {main}() /var/www/html/TP3_EQUIPE20/test_voyage.php:0
PHP   2. require() /var/www/html/TP3_EQUIPE20/test_voyage.php:14
PHP   3. DateTime::createFromFormat() /var/www/html/TP3_EQUIPE20/voyage.php:21
    
Warning: DateTime::createFromFormat(): It is not safe to rely on the system's timezone settings. You are *required* to use the date.timezone setting or the date_default_timezone_set() function. In case you used any of those methods and you are still getting this warning, you most likely misspelled the timezone identifier. We selected the timezone 'UTC' for now, but please set date.timezone to select your timezone. in /var/www/html/TP3_EQUIPE20/voyage.php on line 21

Call Stack:
0.0001     229064   1. {main}() /var/www/html/TP3_EQUIPE20/test_voyage.php:0
0.1669     259552   2. require('/var/www/html/TP3_EQUIPE20/voyage.php') /var/www/html/TP3_EQUIPE20/test_voyage.php:14
0.1669     260176   3. DateTime::createFromFormat() /var/www/html/TP3_EQUIPE20/voyage.php:21


<!DOCTYPE html>
<html lang="fr">

<head>
<meta charset="UTF-8">
<title>Détails du voyage</title>
</head>

<body>


<div style="text-align: right;">

Bienvenue
PHP Warning:  htmlspecialchars(): charset `UTTF-8' not supported, assuming utf-8 in /var/www/html/TP3_EQUIPE20/init.php on line 26
PHP Stack trace:
PHP   1. {main}() /var/www/html/TP3_EQUIPE20/test_voyage.php:0
PHP   2. require() /var/www/html/TP3_EQUIPE20/test_voyage.php:14
PHP   3. include() /var/www/html/TP3_EQUIPE20/voyage.php:96
PHP   4. h() /var/www/html/TP3_EQUIPE20/entete.php:19
PHP   5. htmlspecialchars() /var/www/html/TP3_EQUIPE20/init.php:26

Warning: htmlspecialchars(): charset `UTTF-8' not supported, assuming utf-8 in /var/www/html/TP3_EQUIPE20/init.php on line 26
    
Call Stack:
    0.0001     229064   1. {main}() /var/www/html/TP3_EQUIPE20/test_voyage.php:0
    0.1669     259552   2. require('/var/www/html/TP3_EQUIPE20/voyage.php') /var/www/html/TP3_EQUIPE20/test_voyage.php:14
    0.2124     268568   3. include('/var/www/html/TP3_EQUIPE20/entete.php') /var/www/html/TP3_EQUIPE20/voyage.php:96
    0.2125     268944   4. h() /var/www/html/TP3_EQUIPE20/entete.php:19
    0.2125     269184   5. htmlspecialchars() /var/www/html/TP3_EQUIPE20/init.php:26
        
Test Guide
    (PHP Warning:  htmlspecialchars(): charset `UTTF-8' not supported, assuming utf-8 in /var/www/html/TP3_EQUIPE20/init.php on line 26
    PHP Stack trace:
    PHP   1. {main}() /var/www/html/TP3_EQUIPE20/test_voyage.php:0
    PHP   2. require() /var/www/html/TP3_EQUIPE20/test_voyage.php:14
    PHP   3. include() /var/www/html/TP3_EQUIPE20/voyage.php:96
    PHP   4. h() /var/www/html/TP3_EQUIPE20/entete.php:21
    PHP   5. htmlspecialchars() /var/www/html/TP3_EQUIPE20/init.php:26
    
    Warning: htmlspecialchars(): charset `UTTF-8' not supported, assuming utf-8 in /var/www/html/TP3_EQUIPE20/init.php on line 26
    
Call Stack:
    0.0001     229064   1. {main}() /var/www/html/TP3_EQUIPE20/test_voyage.php:0
    0.1669     259552   2. require('/var/www/html/TP3_EQUIPE20/voyage.php') /var/www/html/TP3_EQUIPE20/test_voyage.php:14
    0.2124     268568   3. include('/var/www/html/TP3_EQUIPE20/entete.php') /var/www/html/TP3_EQUIPE20/voyage.php:96
    0.2126     269032   4. h() /var/www/html/TP3_EQUIPE20/entete.php:21
    0.2126     269224   5. htmlspecialchars() /var/www/html/TP3_EQUIPE20/init.php:26
    
Guide)

    <a href="deconnexion.php">
        Déconnecter
    </a>
    
</div>

<hr>
<h1>Détails du voyage</h1>



<table cellpadding="8">

    <tr>
        <th>Numéro d'autobus</th>
        <td>PHP Warning:  htmlspecialchars(): charset `UTTF-8' not supported, assuming utf-8 in /var/www/html/TP3_EQUIPE20/init.php on line 26
PHP Stack trace:
PHP   1. {main}() /var/www/html/TP3_EQUIPE20/test_voyage.php:0
PHP   2. require() /var/www/html/TP3_EQUIPE20/test_voyage.php:14
PHP   3. h() /var/www/html/TP3_EQUIPE20/voyage.php:114
PHP   4. htmlspecialchars() /var/www/html/TP3_EQUIPE20/init.php:26
            
Warning: htmlspecialchars(): charset `UTTF-8' not supported, assuming utf-8 in /var/www/html/TP3_EQUIPE20/init.php on line 26

Call Stack:
0.0001     229064   1. {main}() /var/www/html/TP3_EQUIPE20/test_voyage.php:0
0.1669     259552   2. require('/var/www/html/TP3_EQUIPE20/voyage.php') /var/www/html/TP3_EQUIPE20/test_voyage.php:14
0.2126     265048   3. h() /var/www/html/TP3_EQUIPE20/voyage.php:114
0.2126     265272   4. htmlspecialchars() /var/www/html/TP3_EQUIPE20/init.php:26

3</td>
</tr>

<tr>
<th>Date du voyage</th>
<td>PHP Warning:  htmlspecialchars(): charset `UTTF-8' not supported, assuming utf-8 in /var/www/html/TP3_EQUIPE20/init.php on line 26
PHP Stack trace:
PHP   1. {main}() /var/www/html/TP3_EQUIPE20/test_voyage.php:0
PHP   2. require() /var/www/html/TP3_EQUIPE20/test_voyage.php:14
PHP   3. h() /var/www/html/TP3_EQUIPE20/voyage.php:119
PHP   4. htmlspecialchars() /var/www/html/TP3_EQUIPE20/init.php:26

Warning: htmlspecialchars(): charset `UTTF-8' not supported, assuming utf-8 in /var/www/html/TP3_EQUIPE20/init.php on line 26
    
Call Stack:
    0.0001     229064   1. {main}() /var/www/html/TP3_EQUIPE20/test_voyage.php:0
    0.1669     259552   2. require('/var/www/html/TP3_EQUIPE20/voyage.php') /var/www/html/TP3_EQUIPE20/test_voyage.php:14
    0.2126     265048   3. h() /var/www/html/TP3_EQUIPE20/voyage.php:119
    0.2126     265272   4. htmlspecialchars() /var/www/html/TP3_EQUIPE20/init.php:26
        
2026-09-12</td>
    </tr>
        
    <tr>
        <th>Destination</th>
        <td>PHP Warning:  htmlspecialchars(): charset `UTTF-8' not supported, assuming utf-8 in /var/www/html/TP3_EQUIPE20/init.php on line 26
        PHP Stack trace:
        PHP   1. {main}() /var/www/html/TP3_EQUIPE20/test_voyage.php:0
        PHP   2. require() /var/www/html/TP3_EQUIPE20/test_voyage.php:14
        PHP   3. h() /var/www/html/TP3_EQUIPE20/voyage.php:124
        PHP   4. htmlspecialchars() /var/www/html/TP3_EQUIPE20/init.php:26
        
        Warning: htmlspecialchars(): charset `UTTF-8' not supported, assuming utf-8 in /var/www/html/TP3_EQUIPE20/init.php on line 26
        
Call Stack:
    0.0001     229064   1. {main}() /var/www/html/TP3_EQUIPE20/test_voyage.php:0
    0.1669     259552   2. require('/var/www/html/TP3_EQUIPE20/voyage.php') /var/www/html/TP3_EQUIPE20/test_voyage.php:14
    0.2127     265048   3. h() /var/www/html/TP3_EQUIPE20/voyage.php:124
    0.2127     265280   4. htmlspecialchars() /var/www/html/TP3_EQUIPE20/init.php:26
    
Mont-Sainte-Anne</td>
    </tr>
    
    <tr>
        <th>Guide</th>
        <td>PHP Warning:  htmlspecialchars(): charset `UTTF-8' not supported, assuming utf-8 in /var/www/html/TP3_EQUIPE20/init.php on line 26
PHP Stack trace:
PHP   1. {main}() /var/www/html/TP3_EQUIPE20/test_voyage.php:0
PHP   2. require() /var/www/html/TP3_EQUIPE20/test_voyage.php:14
PHP   3. h() /var/www/html/TP3_EQUIPE20/voyage.php:129
PHP   4. htmlspecialchars() /var/www/html/TP3_EQUIPE20/init.php:26
            
Warning: htmlspecialchars(): charset `UTTF-8' not supported, assuming utf-8 in /var/www/html/TP3_EQUIPE20/init.php on line 26

Call Stack:
0.0001     229064   1. {main}() /var/www/html/TP3_EQUIPE20/test_voyage.php:0
0.1669     259552   2. require('/var/www/html/TP3_EQUIPE20/voyage.php') /var/www/html/TP3_EQUIPE20/test_voyage.php:14
0.2139     265048   3. h() /var/www/html/TP3_EQUIPE20/voyage.php:129
0.2139     265272   4. htmlspecialchars() /var/www/html/TP3_EQUIPE20/init.php:26

Louise Simard</td>
</tr>

<tr>
<th>Heure du repas</th>
<td>PHP Warning:  htmlspecialchars(): charset `UTTF-8' not supported, assuming utf-8 in /var/www/html/TP3_EQUIPE20/init.php on line 26
PHP Stack trace:
PHP   1. {main}() /var/www/html/TP3_EQUIPE20/test_voyage.php:0
PHP   2. require() /var/www/html/TP3_EQUIPE20/test_voyage.php:14
PHP   3. h() /var/www/html/TP3_EQUIPE20/voyage.php:134
PHP   4. htmlspecialchars() /var/www/html/TP3_EQUIPE20/init.php:26

Warning: htmlspecialchars(): charset `UTTF-8' not supported, assuming utf-8 in /var/www/html/TP3_EQUIPE20/init.php on line 26
    
Call Stack:
    0.0001     229064   1. {main}() /var/www/html/TP3_EQUIPE20/test_voyage.php:0
    0.1669     259552   2. require('/var/www/html/TP3_EQUIPE20/voyage.php') /var/www/html/TP3_EQUIPE20/test_voyage.php:14
    0.2221     265048   3. h() /var/www/html/TP3_EQUIPE20/voyage.php:134
    0.2221     265272   4. htmlspecialchars() /var/www/html/TP3_EQUIPE20/init.php:26
        
12:00</td>
    </tr>
        
    <tr>
        <th>Heure du retour</th>
        <td>PHP Warning:  htmlspecialchars(): charset `UTTF-8' not supported, assuming utf-8 in /var/www/html/TP3_EQUIPE20/init.php on line 26
        PHP Stack trace:
        PHP   1. {main}() /var/www/html/TP3_EQUIPE20/test_voyage.php:0
        PHP   2. require() /var/www/html/TP3_EQUIPE20/test_voyage.php:14
        PHP   3. h() /var/www/html/TP3_EQUIPE20/voyage.php:139
        PHP   4. htmlspecialchars() /var/www/html/TP3_EQUIPE20/init.php:26
        
        Warning: htmlspecialchars(): charset `UTTF-8' not supported, assuming utf-8 in /var/www/html/TP3_EQUIPE20/init.php on line 26
        
Call Stack:
    0.0001     229064   1. {main}() /var/www/html/TP3_EQUIPE20/test_voyage.php:0
    0.1669     259552   2. require('/var/www/html/TP3_EQUIPE20/voyage.php') /var/www/html/TP3_EQUIPE20/test_voyage.php:14
    0.2222     265048   3. h() /var/www/html/TP3_EQUIPE20/voyage.php:139
    0.2222     265272   4. htmlspecialchars() /var/www/html/TP3_EQUIPE20/init.php:26
    
20:00</td>
    </tr>
    
    <tr>
        <th>Transporteur</th>
        <td>PHP Warning:  htmlspecialchars(): charset `UTTF-8' not supported, assuming utf-8 in /var/www/html/TP3_EQUIPE20/init.php on line 26
PHP Stack trace:
PHP   1. {main}() /var/www/html/TP3_EQUIPE20/test_voyage.php:0
PHP   2. require() /var/www/html/TP3_EQUIPE20/test_voyage.php:14
PHP   3. h() /var/www/html/TP3_EQUIPE20/voyage.php:144
PHP   4. htmlspecialchars() /var/www/html/TP3_EQUIPE20/init.php:26
            
Warning: htmlspecialchars(): charset `UTTF-8' not supported, assuming utf-8 in /var/www/html/TP3_EQUIPE20/init.php on line 26

Call Stack:
0.0001     229064   1. {main}() /var/www/html/TP3_EQUIPE20/test_voyage.php:0
0.1669     259552   2. require('/var/www/html/TP3_EQUIPE20/voyage.php') /var/www/html/TP3_EQUIPE20/test_voyage.php:14
0.2222     265048   3. h() /var/www/html/TP3_EQUIPE20/voyage.php:144
0.2222     265280   4. htmlspecialchars() /var/www/html/TP3_EQUIPE20/init.php:26

Voyages Québec Bus</td>
</tr>

<tr>
<th>Marque</th>
<td>PHP Warning:  htmlspecialchars(): charset `UTTF-8' not supported, assuming utf-8 in /var/www/html/TP3_EQUIPE20/init.php on line 26
PHP Stack trace:
PHP   1. {main}() /var/www/html/TP3_EQUIPE20/test_voyage.php:0
PHP   2. require() /var/www/html/TP3_EQUIPE20/test_voyage.php:14
PHP   3. h() /var/www/html/TP3_EQUIPE20/voyage.php:149
PHP   4. htmlspecialchars() /var/www/html/TP3_EQUIPE20/init.php:26

Warning: htmlspecialchars(): charset `UTTF-8' not supported, assuming utf-8 in /var/www/html/TP3_EQUIPE20/init.php on line 26
    
Call Stack:
    0.0001     229064   1. {main}() /var/www/html/TP3_EQUIPE20/test_voyage.php:0
    0.1669     259552   2. require('/var/www/html/TP3_EQUIPE20/voyage.php') /var/www/html/TP3_EQUIPE20/test_voyage.php:14
    0.2222     265048   3. h() /var/www/html/TP3_EQUIPE20/voyage.php:149
    0.2222     265272   4. htmlspecialchars() /var/www/html/TP3_EQUIPE20/init.php:26
        
Volvo</td>
    </tr>
        
    <tr>
        <th>Année</th>
        <td>PHP Warning:  htmlspecialchars(): charset `UTTF-8' not supported, assuming utf-8 in /var/www/html/TP3_EQUIPE20/init.php on line 26
        PHP Stack trace:
        PHP   1. {main}() /var/www/html/TP3_EQUIPE20/test_voyage.php:0
        PHP   2. require() /var/www/html/TP3_EQUIPE20/test_voyage.php:14
        PHP   3. h() /var/www/html/TP3_EQUIPE20/voyage.php:154
        PHP   4. htmlspecialchars() /var/www/html/TP3_EQUIPE20/init.php:26
        
        Warning: htmlspecialchars(): charset `UTTF-8' not supported, assuming utf-8 in /var/www/html/TP3_EQUIPE20/init.php on line 26
        
Call Stack:
    0.0001     229064   1. {main}() /var/www/html/TP3_EQUIPE20/test_voyage.php:0
    0.1669     259552   2. require('/var/www/html/TP3_EQUIPE20/voyage.php') /var/www/html/TP3_EQUIPE20/test_voyage.php:14
    0.2222     265048   3. h() /var/www/html/TP3_EQUIPE20/voyage.php:154
    0.2222     265272   4. htmlspecialchars() /var/www/html/TP3_EQUIPE20/init.php:26
    
2020</td>
    </tr>
    
    <tr>
        <th>Nombre de places</th>
        <td>PHP Warning:  htmlspecialchars(): charset `UTTF-8' not supported, assuming utf-8 in /var/www/html/TP3_EQUIPE20/init.php on line 26
PHP Stack trace:
PHP   1. {main}() /var/www/html/TP3_EQUIPE20/test_voyage.php:0
PHP   2. require() /var/www/html/TP3_EQUIPE20/test_voyage.php:14
PHP   3. h() /var/www/html/TP3_EQUIPE20/voyage.php:159
PHP   4. htmlspecialchars() /var/www/html/TP3_EQUIPE20/init.php:26
            
Warning: htmlspecialchars(): charset `UTTF-8' not supported, assuming utf-8 in /var/www/html/TP3_EQUIPE20/init.php on line 26

Call Stack:
0.0001     229064   1. {main}() /var/www/html/TP3_EQUIPE20/test_voyage.php:0
0.1669     259552   2. require('/var/www/html/TP3_EQUIPE20/voyage.php') /var/www/html/TP3_EQUIPE20/test_voyage.php:14
0.2223     265048   3. h() /var/www/html/TP3_EQUIPE20/voyage.php:159
0.2223     265272   4. htmlspecialchars() /var/www/html/TP3_EQUIPE20/init.php:26

52</td>
</tr>

<tr>
<th>Note</th>
<td>PHP Warning:  htmlspecialchars(): charset `UTTF-8' not supported, assuming utf-8 in /var/www/html/TP3_EQUIPE20/init.php on line 26
PHP Stack trace:
PHP   1. {main}() /var/www/html/TP3_EQUIPE20/test_voyage.php:0
PHP   2. require() /var/www/html/TP3_EQUIPE20/test_voyage.php:14
PHP   3. h() /var/www/html/TP3_EQUIPE20/voyage.php:164
PHP   4. htmlspecialchars() /var/www/html/TP3_EQUIPE20/init.php:26

Warning: htmlspecialchars(): charset `UTTF-8' not supported, assuming utf-8 in /var/www/html/TP3_EQUIPE20/init.php on line 26
    
Call Stack:
    0.0001     229064   1. {main}() /var/www/html/TP3_EQUIPE20/test_voyage.php:0
    0.1669     259552   2. require('/var/www/html/TP3_EQUIPE20/voyage.php') /var/www/html/TP3_EQUIPE20/test_voyage.php:14
    0.2223     265048   3. h() /var/www/html/TP3_EQUIPE20/voyage.php:164
    0.2223     265272   4. htmlspecialchars() /var/www/html/TP3_EQUIPE20/init.php:26
        
Ski en soirée.</td>
    </tr>
        
</table>
        
<h2>Promotion</h2>
        
        
    <img
        src="PHP Warning:  htmlspecialchars(): charset `UTTF-8' not supported, assuming utf-8 in /var/www/html/TP3_EQUIPE20/init.php on line 26
        PHP Stack trace:
        PHP   1. {main}() /var/www/html/TP3_EQUIPE20/test_voyage.php:0
        PHP   2. require() /var/www/html/TP3_EQUIPE20/test_voyage.php:14
        PHP   3. h() /var/www/html/TP3_EQUIPE20/voyage.php:174
        PHP   4. htmlspecialchars() /var/www/html/TP3_EQUIPE20/init.php:26
        
        Warning: htmlspecialchars(): charset `UTTF-8' not supported, assuming utf-8 in /var/www/html/TP3_EQUIPE20/init.php on line 26
        
Call Stack:
    0.0001     229064   1. {main}() /var/www/html/TP3_EQUIPE20/test_voyage.php:0
    0.1669     259552   2. require('/var/www/html/TP3_EQUIPE20/voyage.php') /var/www/html/TP3_EQUIPE20/test_voyage.php:14
    0.2297     265048   3. h() /var/www/html/TP3_EQUIPE20/voyage.php:174
    0.2297     265272   4. htmlspecialchars() /var/www/html/TP3_EQUIPE20/init.php:26
    
