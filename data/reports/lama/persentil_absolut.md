# LAPORAN PERSENTIL ABSOLUT LATENSI GLOBAL (WORKER SCALING)
Laporan ini berisi nilai rata-rata, P95, dan P99 absolut yang dihitung langsung dari seluruh request mentah gabungan 10 run untuk setiap variasi worker.

## Skenario Uji: STEADY-100
---
| Server | Worker Count | Total Request Teranalisis | Rerata Latensi Absolut (ms) | P95 Latensi Absolut (ms) | P99 Latensi Absolut (ms) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **FRANKENPHP** | **4 Worker** | 214,188 | 121.04 ms | 457.02 ms | 768.11 ms |
| **ROADRUNNER** | **4 Worker** | 227,200 | 57.00 ms | 251.45 ms | 440.91 ms |


## Skenario Uji: STEADY-500
---
| Server | Worker Count | Total Request Teranalisis | Rerata Latensi Absolut (ms) | P95 Latensi Absolut (ms) | P99 Latensi Absolut (ms) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **FRANKENPHP** | **4 Worker** | 418,496 | 1876.43 ms | 2983.97 ms | 3396.70 ms |
| **ROADRUNNER** | **4 Worker** | 485,543 | 1478.26 ms | 2292.72 ms | 2856.83 ms |


## Skenario Uji: STEADY-1000
---
| Server | Worker Count | Total Request Teranalisis | Rerata Latensi Absolut (ms) | P95 Latensi Absolut (ms) | P99 Latensi Absolut (ms) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **FRANKENPHP** | **4 Worker** | 362,647 | 5680.64 ms | 8014.68 ms | 10722.71 ms |
| **ROADRUNNER** | **4 Worker** | 433,414 | 4579.53 ms | 6492.01 ms | 6881.37 ms |


## Skenario Uji: BURST
---
| Server | Worker Count | Total Request Teranalisis | Rerata Latensi Absolut (ms) | P95 Latensi Absolut (ms) | P99 Latensi Absolut (ms) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **FRANKENPHP** | **4 Worker** | 435,673 | 2236.49 ms | 2835.34 ms | 3044.61 ms |
| **ROADRUNNER** | **4 Worker** | 422,985 | 2334.29 ms | 2841.43 ms | 3003.18 ms |