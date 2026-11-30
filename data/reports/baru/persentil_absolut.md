# LAPORAN PERSENTIL ABSOLUT LATENSI GLOBAL (WORKER SCALING)
Laporan ini berisi nilai rata-rata, P95, dan P99 absolut yang dihitung langsung dari seluruh request mentah gabungan 10 run untuk setiap variasi worker.

## Skenario Uji: STEADY-100
---
| Server | Worker Count | Total Request Teranalisis | Rerata Latensi Absolut (ms) | P95 Latensi Absolut (ms) | P99 Latensi Absolut (ms) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **FRANKENPHP** | **2 Worker** | 194,865 | 232.92 ms | 618.94 ms | 836.00 ms |
| **FRANKENPHP** | **4 Worker** | 224,945 | 67.77 ms | 239.56 ms | 535.25 ms |
| **FRANKENPHP** | **8 Worker** | 226,594 | 59.61 ms | 248.73 ms | 596.26 ms |
| **ROADRUNNER** | **2 Worker** | 209,360 | 147.51 ms | 412.69 ms | 624.57 ms |
| **ROADRUNNER** | **4 Worker** | 233,281 | 29.74 ms | 85.58 ms | 195.34 ms |
| **ROADRUNNER** | **8 Worker** | 233,137 | 30.12 ms | 83.15 ms | 255.16 ms |


## Skenario Uji: STEADY-500
---
| Server | Worker Count | Total Request Teranalisis | Rerata Latensi Absolut (ms) | P95 Latensi Absolut (ms) | P99 Latensi Absolut (ms) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **FRANKENPHP** | **2 Worker** | 229,944 | 4254.32 ms | 6148.57 ms | 6558.85 ms |
| **FRANKENPHP** | **4 Worker** | 364,272 | 2306.10 ms | 3575.80 ms | 4332.43 ms |
| **FRANKENPHP** | **8 Worker** | 376,598 | 2197.05 ms | 3486.03 ms | 3989.18 ms |
| **ROADRUNNER** | **2 Worker** | 252,805 | 3776.37 ms | 5482.90 ms | 5997.31 ms |
| **ROADRUNNER** | **4 Worker** | 425,835 | 1826.79 ms | 2802.11 ms | 3372.93 ms |
| **ROADRUNNER** | **8 Worker** | 418,975 | 1872.41 ms | 3156.55 ms | 4569.18 ms |


## Skenario Uji: STEADY-1000
---
| Server | Worker Count | Total Request Teranalisis | Rerata Latensi Absolut (ms) | P95 Latensi Absolut (ms) | P99 Latensi Absolut (ms) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **FRANKENPHP** | **2 Worker** | 256,053 | 8501.61 ms | 11309.43 ms | 12023.97 ms |
| **FRANKENPHP** | **4 Worker** | 399,205 | 5061.30 ms | 7307.10 ms | 8160.73 ms |
| **FRANKENPHP** | **8 Worker** | 403,179 | 5002.89 ms | 7391.27 ms | 8192.74 ms |
| **ROADRUNNER** | **2 Worker** | 275,487 | 7823.56 ms | 10269.63 ms | 11914.77 ms |
| **ROADRUNNER** | **4 Worker** | 461,970 | 4231.79 ms | 5871.49 ms | 6350.90 ms |
| **ROADRUNNER** | **8 Worker** | 473,054 | 4109.01 ms | 6337.25 ms | 7390.55 ms |


## Skenario Uji: BURST
---
| Server | Worker Count | Total Request Teranalisis | Rerata Latensi Absolut (ms) | P95 Latensi Absolut (ms) | P99 Latensi Absolut (ms) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **FRANKENPHP** | **2 Worker** | 226,349 | 5277.81 ms | 6113.30 ms | 6493.19 ms |
| **FRANKENPHP** | **4 Worker** | 435,761 | 2235.81 ms | 2737.46 ms | 3449.14 ms |
| **FRANKENPHP** | **8 Worker** | 758,352 | 853.25 ms | 1409.86 ms | 2608.39 ms |
| **ROADRUNNER** | **2 Worker** | 216,783 | 5557.86 ms | 6541.42 ms | 7745.60 ms |
| **ROADRUNNER** | **4 Worker** | 422,751 | 2335.61 ms | 2798.53 ms | 3303.54 ms |
| **ROADRUNNER** | **8 Worker** | 778,440 | 805.78 ms | 1155.62 ms | 1604.95 ms |