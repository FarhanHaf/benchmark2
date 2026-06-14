<?php
/**
 * RoadRunner Worker Entry Point
 * Wraps existing controllers dengan PSR-7 interface
 * Superglobals di-inject manual agar controller tidak perlu diubah
 */

require_once __DIR__ . '/vendor/autoload.php';
require_once __DIR__ . '/src/Router.php';
require_once __DIR__ . '/src/Controllers/DataController.php';
require_once __DIR__ . '/src/Controllers/ComputeController.php';
require_once __DIR__ . '/src/Controllers/MemoryController.php';

use Spiral\RoadRunner\Worker;
use Spiral\RoadRunner\Http\PSR7Worker;
use Nyholm\Psr7\Factory\Psr17Factory;

$dataController = new DataController();
$computeController = new ComputeController();
$memoryController = new MemoryController();

$router = new Router();
$router->get('/api/data',    [$dataController,    'getData']);
$router->post('/api/data',   [$dataController,    'createData']);
$router->put('/api/data',    [$dataController,    'updateData']);
$router->delete('/api/data', [$dataController,    'deleteData']);
$router->get('/api/compute', [$computeController, 'fibonacci']);
$router->get('/api/memory',  [$memoryController,  'allocate']);
$router->get('/health', function () {
    echo json_encode([
        'status' => 'ok',
        'server' => 'roadrunner',
        'time'   => microtime(true),
        'memory' => memory_get_usage(true),
        'opcache_enabled' => function_exists('opcache_get_status') && opcache_get_status(false) ? true : false,
        'jit_enabled' => function_exists('opcache_get_status') ? (opcache_get_status(false)['jit']['enabled'] ?? false) : false
    ]);
});

$worker = Worker::create();
$factory = new Psr17Factory();
$psr7 = new PSR7Worker($worker, $factory, $factory, $factory);

while ($request = $psr7->waitRequest()) {
    // Reset HTTP response code to prevent leakage from previous requests
    http_response_code(200);

    try {
        // Inject superglobals dari PSR-7 request agar Router & Controllers tetap bisa dipakai
        $_SERVER['REQUEST_METHOD'] = $request->getMethod();
        $_SERVER['REQUEST_URI']    = (string) $request->getUri()->getPath()
            . ($request->getUri()->getQuery() ? '?' . $request->getUri()->getQuery() : '');
        $_GET  = $request->getQueryParams();
        $_POST = (array) ($request->getParsedBody() ?? []);

        // Untuk JSON body (POST /api/data)
        $contentType = $request->getHeaderLine('Content-Type');
        if (str_contains($contentType, 'application/json')) {
            $body = (string) $request->getBody();
            $decoded = json_decode($body, true);
            if (is_array($decoded)) {
                $_POST = $decoded;
            }
        }

        ob_start();

        $router->run();

        $output = ob_get_clean();

        // Deteksi status code dari router (404 jika route tidak ditemukan)
        $statusCode = http_response_code() ?: 200;

        $response = $factory->createResponse($statusCode)
            ->withHeader('Content-Type', 'application/json')
            ->withHeader('Access-Control-Allow-Origin', '*');
        $response->getBody()->write($output);

        $psr7->respond($response);

    } catch (\Throwable $e) {
        ob_end_clean();
        $psr7->getWorker()->error((string) $e);
    }
}

