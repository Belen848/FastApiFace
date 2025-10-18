<?php
require_once __DIR__ . '/vendor/autoload.php';
session_start();
requireLogin($oidc); 
$usuario = htmlspecialchars($_SESSION['user']);


//Para probar empieza aca:
//session_start();
// Simulamos un usuario logueado sin usar Keycloak
//$_SESSION['user'] = "pedro";
//$usuario = $_SESSION['user'];
//Para probar termina aca 

// URL de la API Python
$api_captura = "http://127.0.0.1:8000/captura/" . urlencode($usuario);
$api_entrenar = "http://127.0.0.1:8000/entrenar";

// Función auxiliar para hacer POST a la API
function call_api($url) {
    $ch = curl_init($url);
    curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
    curl_setopt($ch, CURLOPT_POST, true);
    $response = curl_exec($ch);
    curl_close($ch);
    return json_decode($response, true);
}

// Captura de rostros
$result_captura = call_api($api_captura);

// Entrenamiento
$result_entrenar = call_api($api_entrenar);

?>
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Entrenamiento de Rostro</title>
</head>
<body>
    <h2>Entrenamiento de rostro para <?= $usuario ?></h2>

    <p>Captura: <?= $result_captura['resultado'] ?? 'Error en la captura' ?></p>
    <p>Entrenamiento: <?= $result_entrenar['resultado'] ?? 'Error en el entrenamiento' ?></p>

    <p><a href="panel.php">Volver al panel</a></p>
</body>
</html>
