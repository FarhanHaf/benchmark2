<?php
/**
 * MemoryController - Memory allocation patterns
 * Tests memory management under different allocation scenarios
 */
class MemoryController {
    
    /**
     * GET /api/memory - Allocate and manipulate memory
     * Simulates memory-intensive operations like large dataset processing
     */
    public function allocate() {
        $size = isset($_GET['size']) ? (int)$_GET['size'] : 1000;
        $size = min($size, 100000); // Cap to prevent OOM
        
        $before = memory_get_usage(true);
        
        // Allocate array with objects (more realistic than primitive arrays)
        $data = [];
        for ($i = 0; $i < $size; $i++) {
            $data[] = (object)[
                'id' => $i,
                'data' => str_repeat('x', 1000), // 1KB per object
                'timestamp' => microtime(true)
            ];
        }
        
        // Simulate processing
        usleep(5000); // 5ms processing time
        
        $after = memory_get_usage(true);
        
        // Force garbage collection for next request
        unset($data);
        
        echo json_encode([
            'allocated_objects' => $size,
            'memory_before_bytes' => $before,
            'memory_after_bytes' => $after,
            'memory_used_bytes' => $after - $before,
            'memory_used_mb' => round(($after - $before) / 1024 / 1024, 2)
        ]);
    }
}
