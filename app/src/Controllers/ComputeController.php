<?php
/**
 * ComputeController - Pure CPU-bound operations
 * No I/O, pure computation for CPU stress testing
 */
class ComputeController {
    
    /**
     * GET /api/compute - CPU-intensive workload
     * Fibonacci calculation via recursion (inefficient by design for CPU load)
     */
    public function fibonacci() {
        $n = isset($_GET['n']) ? (int)$_GET['n'] : 30;
        $n = min($n, 40); // Cap to prevent excessive CPU usage
        
        $start = microtime(true);
        $result = $this->fib($n);
        $duration = microtime(true) - $start;
        
        echo json_encode([
            'n' => $n,
            'result' => $result,
            'compute_time_ms' => round($duration * 1000, 2),
            'timestamp' => microtime(true)
        ]);
    }
    
    /**
     * Recursive Fibonacci - intentionally inefficient for CPU stress
     */
    private function fib($n) {
        if ($n <= 1) return $n;
        return $this->fib($n - 1) + $this->fib($n - 2);
    }
}
