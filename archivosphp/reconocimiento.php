<?php
require_once __DIR__ . '/vendor/autoload.php';
session_start();
requireLogin($oidc); 
$usuario = htmlspecialchars($_SESSION['user']);
$token   = $_SESSION['access_token'] ?? '';



//SIMULACION COMIENZAAA!
//session_start();
//$_SESSION['user'] = 'pedro';
//$_SESSION['access_token'] = 'PONER token real';
//$usuario = htmlspecialchars($_SESSION['user']);
//$token = $_SESSION['access_token'];
// HASTAA ACA ES LA SIMULACION!


// URL de la API Python
$api_reconocer = "http://127.0.0.1:8000/reconocer";


// Función para llamar API con token Bearer

$ch = curl_init($api_reconocer);
curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
curl_setopt($ch, CURLOPT_HTTPHEADER, [
    "Authorization: Bearer $token",
    "Content-Type: application/json"
]);
curl_setopt($ch, CURLOPT_POST, true);
curl_setopt($ch, CURLOPT_POSTFIELDS, json_encode(['usuario' => $usuario]));

$response = curl_exec($ch);
curl_close($ch);

$result_reconocer = json_decode($response, true);
?>
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Reconocimiento Facial</title>
</head>
<body>
    <h2>Verificación de rostro para <?= htmlspecialchars($usuario) ?></h2>

    <?php if(isset($result_reconocer['coincide']) && $result_reconocer['coincide'] === true): ?>
        <p style="color: green;"><?= htmlspecialchars($result_reconocer['message']) ?></p>
        <p><a href="panel.php">Continuar al panel</a></p>
    <?php else: ?>
        <p style="color: red;"><?= htmlspecialchars($result_reconocer['message'] ?? 'Rostro no reconocido') ?></p>
        <p><a href="reconocimiento.php">Reintentar</a></p>
    <?php endif; ?>
</body>
</html>