<?php
require_once __DIR__ . '/../src/Router.php';
require_once __DIR__ . '/../src/Controllers/DataController.php';
require_once __DIR__ . '/../src/Controllers/ComputeController.php';
require_once __DIR__ . '/../src/Controllers/MemoryController.php';

$dataController = new DataController();
$computeController = new ComputeController();
$memoryController = new MemoryController();

$router = new Router();


$router->get('/api/data', [$dataController, 'getData']);
$router->post('/api/data', [$dataController, 'createData']);
$router->put('/api/data', [$dataController, 'updateData']);
$router->delete('/api/data', [$dataController, 'deleteData']);
$router->get('/api/compute', [$computeController, 'fibonacci']);
$router->get('/api/memory', [$memoryController, 'allocate']);
$router->get('/health', function() {
    echo json_encode([
        'status' => 'ok',
        'server' => 'frankenphp',
        'time' => microtime(true),
        'memory' => memory_get_usage(true),
        'opcache_enabled' => function_exists('opcache_get_status') && opcache_get_status(false) ? true : false,
        'jit_enabled' => function_exists('opcache_get_status') ? (opcache_get_status(false)['jit']['enabled'] ?? false) : false
    ]);
});

if (function_exists('frankenphp_handle_request') && isset($_SERVER['FRANKENPHP_WORKER'])) {
    $maxRequests = 1000;
    for ($nbRequests = 0; $nbRequests < $maxRequests; ++$nbRequests) {
        $keepRunning = frankenphp_handle_request(function () use ($router) {
            header('Content-Type: application/json');
            header('Access-Control-Allow-Origin: *');
            $router->run();
        });

        if (!$keepRunning) {
            break;
        }
    }
} else {
    header('Content-Type: application/json');
    header('Access-Control-Allow-Origin: *');
    $router->run();
}
