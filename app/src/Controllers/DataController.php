<?php
/**
 * DataController - Simulates I/O-bound operations
 * Mimics database query patterns without actual DB dependency
 */
class DataController {
    
    /**
     * GET /api/data - Simulates read-heavy workload
     * Represents typical SELECT query with JOIN
     */
    public function getData() {
        $limit = isset($_GET['limit']) ? (int)$_GET['limit'] : 100;
        $limit = min($limit, 1000); // Cap at 1000
        
        // Simulate database query latency (10-15ms typical for SELECT with JOIN)
        usleep(rand(10000, 15000)); // 10-15ms
        
        // Generate mock data representing users with posts
        $users = [];
        for ($i = 0; $i < $limit; $i++) {
            $users[] = [
                'id' => $i + 1,
                'name' => 'User ' . ($i + 1),
                'email' => 'user' . ($i + 1) . '@example.com',
                'created_at' => date('Y-m-d H:i:s'),
                'posts' => $this->generatePosts(rand(0, 5))
            ];
        }
        
        echo json_encode([
            'data' => $users,
            'count' => count($users),
            'generated_at' => microtime(true)
        ]);
    }
 /**
     * POST /api/data - Simulates write-heavy workload
     * Represents typical INSERT query
     */
    public function createData() {
        $input = json_decode(file_get_contents('php://input'), true) ?? $_POST;
        
        if (!isset($input['name']) || !isset($input['email'])) {
            http_response_code(400);
            echo json_encode(['error' => 'Name and email required']);
            return;
        }
        
        // Simulate database write latency (15-25ms typical for INSERT)
        usleep(rand(15000, 25000)); // 15-25ms
        
        // Simulate auto-increment ID generation
        $id = rand(10000, 999999);
        
        echo json_encode([
            'id' => $id,
            'name' => $input['name'],
            'email' => $input['email'],
            'created_at' => date('Y-m-d H:i:s')
        ]);
    }
    
    /**
     * PUT /api/data - Simulates write-heavy update workload
     * Represents typical UPDATE query
     */
    public function updateData() {
        $input = json_decode(file_get_contents('php://input'), true) ?? $_POST;
        $id = isset($_GET['id']) ? (int)$_GET['id'] : rand(10000, 999999);
        
        if (!isset($input['name']) && !isset($input['email'])) {
            http_response_code(400);
            echo json_encode(['error' => 'Name or email required for update']);
            return;
        }
        
        // Simulate database update latency (15-20ms typical for UPDATE)
        usleep(rand(15000, 20000)); // 15-20ms
        
        echo json_encode([
            'status' => 'updated',
            'id' => $id,
            'name' => isset($input['name']) ? $input['name'] : 'User ' . $id,
            'email' => isset($input['email']) ? $input['email'] : 'user' . $id . '@example.com',
            'updated_at' => date('Y-m-d H:i:s')
        ]);
    }

    /**
     * DELETE /api/data - Simulates delete workload
     * Represents typical DELETE query
     */
    public function deleteData() {
        if (!isset($_GET['id']) || $_GET['id'] === '') {
            http_response_code(400);
            echo json_encode(['error' => 'ID parameter is required']);
            return;
        }
        
        $id = (int)$_GET['id'];
        
        // Simulate database delete latency (10-15ms typical for DELETE)
        usleep(rand(10000, 15000)); // 10-15ms
        
        echo json_encode([
            'status' => 'deleted',
            'id' => $id,
            'deleted_at' => date('Y-m-d H:i:s')
        ]);
    }
    
    /**
     * Helper: Generate mock posts
     */
    private function generatePosts($count) {
        $posts = [];
        for ($i = 0; $i < $count; $i++) {
            $posts[] = [
                'id' => rand(1000, 9999),
                'title' => 'Post Title ' . ($i + 1),
                'content' => 'This is sample content for post ' . ($i + 1),
                'created_at' => date('Y-m-d H:i:s')
            ];
        }
        return $posts;
    }
}
