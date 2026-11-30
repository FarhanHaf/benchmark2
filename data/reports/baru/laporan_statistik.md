# LAPORAN ANALISIS STATISTIK PENELITIAN BENCHMARK MULTI-WORKER
Laporan ini berisi ringkasan statistik deskriptif, uji normalitas (Shapiro-Wilk), uji komparatif hipotesis (Welch's T-Test / Mann-Whitney U), dan analisis pengaruh skalabilitas worker untuk naskah Bab IV Skripsi.

## Skenario Uji: BURST
---
### A. Analisis Komparasi pada Konfigurasi 2 Worker
| Metrik | Server | N | Mean | Median | Std. Deviasi | Shapiro-Wilk (p) | Distribusi |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Throughput (RPS)** | FrankenPHP | 10 | 140.93 | 141.63 | 1.57 | 0.1258 | Normal |
| **Throughput (RPS)** | RoadRunner | 10 | 134.84 | 135.31 | 2.40 | 0.4829 | Normal |
| **Rata-rata Latensi (ms)** | FrankenPHP | 10 | 5278.46 | 5241.73 | 69.24 | 0.1017 | Normal |
| **Rata-rata Latensi (ms)** | RoadRunner | 10 | 5559.67 | 5538.15 | 115.21 | 0.5839 | Normal |
| **P90 Latensi (ms)** | FrankenPHP | 10 | 6013.92 | 5964.61 | 113.26 | 0.1404 | Normal |
| **P90 Latensi (ms)** | RoadRunner | 10 | 6423.51 | 6342.18 | 262.79 | 0.0617 | Normal |
| **P95 Latensi (ms)** | FrankenPHP | 10 | 6076.45 | 6038.45 | 146.53 | 0.1598 | Normal |
| **P95 Latensi (ms)** | RoadRunner | 10 | 6629.66 | 6423.27 | 633.24 | 0.0007 | Tidak Normal |
| **P99 Latensi (ms)** | FrankenPHP | 10 | 6340.62 | 6198.60 | 422.16 | 0.0536 | Normal |
| **P99 Latensi (ms)** | RoadRunner | 10 | 6810.73 | 6461.48 | 842.19 | 0.0010 | Tidak Normal |
| **Rata-rata Penggunaan CPU (%)** | FrankenPHP | 10 | 41.57 | 40.59 | 3.37 | 0.0044 | Tidak Normal |
| **Rata-rata Penggunaan CPU (%)** | RoadRunner | 10 | 32.16 | 32.22 | 1.59 | 0.9721 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | FrankenPHP | 10 | 89.37 | 89.11 | 3.80 | 0.5835 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | RoadRunner | 10 | 89.47 | 88.88 | 1.59 | 0.3580 | Normal |



#### Hasil Uji Hipotesis Performa (FrankenPHP vs RoadRunner - 2 Worker)
| Metrik | Metode Uji | Nilai Uji | p-value | Signifikan? | Kesimpulan & Selisih |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Throughput (RPS)** | Welch T-Test | t = 6.7269 | < 0.00001 | **Ya (p < 0.05)** | **FrankenPHP unggul (+4.5%)** |
| **Rata-rata Latensi (ms)** | Welch T-Test | t = -6.6157 | < 0.00001 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-5.1%)** |
| **P90 Latensi (ms)** | Welch T-Test | t = -4.5263 | 0.00066 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-6.4%)** |
| **P95 Latensi (ms)** | Mann-Whitney U | U = 9.00 | 0.00220 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-8.3%)** |
| **P99 Latensi (ms)** | Mann-Whitney U | U = 30.00 | 0.14047 | Tidak (p >= 0.05) | Performa seimbang (tidak berbeda signifikan) |
| **Rata-rata Penggunaan CPU (%)** | Mann-Whitney U | U = 100.00 | 0.00018 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-22.6%)** |
| **Rata-rata Penggunaan Memori (MB)** | Welch T-Test | t = -0.0751 | 0.94133 | Tidak (p >= 0.05) | Performa seimbang (tidak berbeda signifikan) |


### A. Analisis Komparasi pada Konfigurasi 4 Worker
| Metrik | Server | N | Mean | Median | Std. Deviasi | Shapiro-Wilk (p) | Distribusi |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Throughput (RPS)** | FrankenPHP | 10 | 271.01 | 272.25 | 4.44 | 0.1356 | Normal |
| **Throughput (RPS)** | RoadRunner | 10 | 263.00 | 263.97 | 3.19 | 0.7338 | Normal |
| **Rata-rata Latensi (ms)** | FrankenPHP | 10 | 2236.61 | 2223.10 | 53.79 | 0.1347 | Normal |
| **Rata-rata Latensi (ms)** | RoadRunner | 10 | 2336.05 | 2319.99 | 40.22 | 0.5051 | Normal |
| **P90 Latensi (ms)** | FrankenPHP | 10 | 2612.82 | 2578.82 | 90.26 | 0.1004 | Normal |
| **P90 Latensi (ms)** | RoadRunner | 10 | 2740.44 | 2712.75 | 73.07 | 0.2917 | Normal |
| **P95 Latensi (ms)** | FrankenPHP | 10 | 2712.69 | 2660.38 | 131.19 | 0.1586 | Normal |
| **P95 Latensi (ms)** | RoadRunner | 10 | 2852.65 | 2741.27 | 192.34 | 0.0288 | Tidak Normal |
| **P99 Latensi (ms)** | FrankenPHP | 10 | 3542.04 | 3272.18 | 855.22 | 0.2627 | Normal |
| **P99 Latensi (ms)** | RoadRunner | 10 | 3106.20 | 3014.24 | 328.18 | 0.0675 | Normal |
| **Rata-rata Penggunaan CPU (%)** | FrankenPHP | 10 | 75.37 | 73.73 | 4.27 | 0.0065 | Tidak Normal |
| **Rata-rata Penggunaan CPU (%)** | RoadRunner | 10 | 64.86 | 64.07 | 4.02 | 0.4504 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | FrankenPHP | 10 | 96.44 | 97.40 | 1.82 | 0.0730 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | RoadRunner | 10 | 110.97 | 110.50 | 1.12 | 0.0152 | Tidak Normal |



#### Hasil Uji Hipotesis Performa (FrankenPHP vs RoadRunner - 4 Worker)
| Metrik | Metode Uji | Nilai Uji | p-value | Signifikan? | Kesimpulan & Selisih |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Throughput (RPS)** | Welch T-Test | t = 4.6352 | 0.00026 | **Ya (p < 0.05)** | **FrankenPHP unggul (+3.0%)** |
| **Rata-rata Latensi (ms)** | Welch T-Test | t = -4.6823 | 0.00023 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-4.3%)** |
| **P90 Latensi (ms)** | Welch T-Test | t = -3.4751 | 0.00284 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-4.7%)** |
| **P95 Latensi (ms)** | Mann-Whitney U | U = 24.00 | 0.05390 | Tidak (p >= 0.05) | Performa seimbang (tidak berbeda signifikan) |
| **P99 Latensi (ms)** | Welch T-Test | t = 1.5046 | 0.15917 | Tidak (p >= 0.05) | Performa seimbang (tidak berbeda signifikan) |
| **Rata-rata Penggunaan CPU (%)** | Mann-Whitney U | U = 97.00 | 0.00044 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-13.9%)** |
| **Rata-rata Penggunaan Memori (MB)** | Mann-Whitney U | U = 0.00 | 0.00018 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-13.1%)** |


### A. Analisis Komparasi pada Konfigurasi 8 Worker
| Metrik | Server | N | Mean | Median | Std. Deviasi | Shapiro-Wilk (p) | Distribusi |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Throughput (RPS)** | FrankenPHP | 10 | 471.81 | 485.30 | 33.42 | 0.0193 | Tidak Normal |
| **Throughput (RPS)** | RoadRunner | 10 | 484.96 | 490.00 | 15.00 | 0.0121 | Tidak Normal |
| **Rata-rata Latensi (ms)** | FrankenPHP | 10 | 862.16 | 803.32 | 140.28 | 0.0131 | Tidak Normal |
| **Rata-rata Latensi (ms)** | RoadRunner | 10 | 807.35 | 787.82 | 56.99 | 0.0115 | Tidak Normal |
| **P90 Latensi (ms)** | FrankenPHP | 10 | 1167.78 | 1016.10 | 309.83 | 0.0042 | Tidak Normal |
| **P90 Latensi (ms)** | RoadRunner | 10 | 1056.72 | 1000.31 | 103.39 | 0.0088 | Tidak Normal |
| **P95 Latensi (ms)** | FrankenPHP | 10 | 1411.93 | 1146.25 | 509.86 | 0.0065 | Tidak Normal |
| **P95 Latensi (ms)** | RoadRunner | 10 | 1186.41 | 1084.83 | 202.50 | 0.0130 | Tidak Normal |
| **P99 Latensi (ms)** | FrankenPHP | 10 | 2480.10 | 2047.18 | 1220.03 | 0.0851 | Normal |
| **P99 Latensi (ms)** | RoadRunner | 10 | 1492.84 | 1296.40 | 438.84 | 0.0128 | Tidak Normal |
| **Rata-rata Penggunaan CPU (%)** | FrankenPHP | 10 | 147.01 | 143.43 | 9.29 | 0.0859 | Normal |
| **Rata-rata Penggunaan CPU (%)** | RoadRunner | 10 | 135.57 | 133.82 | 8.50 | 0.4803 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | FrankenPHP | 10 | 110.00 | 104.47 | 12.72 | 0.0398 | Tidak Normal |
| **Rata-rata Penggunaan Memori (MB)** | RoadRunner | 10 | 154.57 | 154.06 | 1.40 | 0.3355 | Normal |



#### Hasil Uji Hipotesis Performa (FrankenPHP vs RoadRunner - 8 Worker)
| Metrik | Metode Uji | Nilai Uji | p-value | Signifikan? | Kesimpulan & Selisih |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Throughput (RPS)** | Mann-Whitney U | U = 41.00 | 0.52052 | Tidak (p >= 0.05) | Performa seimbang (tidak berbeda signifikan) |
| **Rata-rata Latensi (ms)** | Mann-Whitney U | U = 58.00 | 0.57075 | Tidak (p >= 0.05) | Performa seimbang (tidak berbeda signifikan) |
| **P90 Latensi (ms)** | Mann-Whitney U | U = 52.00 | 0.90972 | Tidak (p >= 0.05) | Performa seimbang (tidak berbeda signifikan) |
| **P95 Latensi (ms)** | Mann-Whitney U | U = 65.00 | 0.27304 | Tidak (p >= 0.05) | Performa seimbang (tidak berbeda signifikan) |
| **P99 Latensi (ms)** | Mann-Whitney U | U = 79.00 | 0.03121 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-39.8%)** |
| **Rata-rata Penggunaan CPU (%)** | Welch T-Test | t = 2.8725 | 0.01019 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-7.8%)** |
| **Rata-rata Penggunaan Memori (MB)** | Mann-Whitney U | U = 0.00 | 0.00018 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-28.8%)** |


### B. Analisis Pengaruh Skalabilitas Worker terhadap Metrik (BURST)
Uji signifikansi apakah variasi jumlah worker (2 vs 4 vs 8) menghasilkan perubahan performa yang signifikan secara statistik per masing-masing server:

| Server | Metrik | Uji Skalabilitas | Nilai Uji | p-value | Apakah Worker Berpengaruh Signifikan? |
| :--- | :--- | :--- | :---: | :---: | :---: |
| Frankenphp | Throughput (RPS) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Frankenphp | Rata-rata Latensi (ms) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Frankenphp | P90 Latensi (ms) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Frankenphp | P95 Latensi (ms) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Frankenphp | P99 Latensi (ms) | Kruskal-Wallis | H = 21.10 | 0.00003 | **Ya (p < 0.05)** |
| Frankenphp | Rata-rata Penggunaan CPU (%) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Frankenphp | Rata-rata Penggunaan Memori (MB) | Kruskal-Wallis | H = 24.31 | < 0.00001 | **Ya (p < 0.05)** |
| Roadrunner | Throughput (RPS) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Roadrunner | Rata-rata Latensi (ms) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Roadrunner | P90 Latensi (ms) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Roadrunner | P95 Latensi (ms) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Roadrunner | P99 Latensi (ms) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Roadrunner | Rata-rata Penggunaan CPU (%) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Roadrunner | Rata-rata Penggunaan Memori (MB) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |



## Skenario Uji: STEADY-100
---
### A. Analisis Komparasi pada Konfigurasi 2 Worker
| Metrik | Server | N | Mean | Median | Std. Deviasi | Shapiro-Wilk (p) | Distribusi |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Throughput (RPS)** | FrankenPHP | 10 | 64.82 | 64.45 | 3.07 | 0.1828 | Normal |
| **Throughput (RPS)** | RoadRunner | 10 | 69.67 | 70.07 | 2.04 | 0.0702 | Normal |
| **Rata-rata Latensi (ms)** | FrankenPHP | 10 | 235.48 | 240.56 | 59.11 | 0.1689 | Normal |
| **Rata-rata Latensi (ms)** | RoadRunner | 10 | 148.40 | 140.37 | 33.89 | 0.0552 | Normal |
| **P90 Latensi (ms)** | FrankenPHP | 10 | 482.11 | 504.55 | 119.25 | 0.1177 | Normal |
| **P90 Latensi (ms)** | RoadRunner | 10 | 314.78 | 299.81 | 74.04 | 0.0604 | Normal |
| **P95 Latensi (ms)** | FrankenPHP | 10 | 578.09 | 637.92 | 136.32 | 0.0156 | Tidak Normal |
| **P95 Latensi (ms)** | RoadRunner | 10 | 386.62 | 374.76 | 80.30 | 0.0387 | Tidak Normal |
| **P99 Latensi (ms)** | FrankenPHP | 10 | 817.22 | 853.46 | 182.77 | 0.8893 | Normal |
| **P99 Latensi (ms)** | RoadRunner | 10 | 620.42 | 603.88 | 104.63 | 0.3457 | Normal |
| **Rata-rata Penggunaan CPU (%)** | FrankenPHP | 10 | 89.40 | 91.50 | 6.82 | 0.4640 | Normal |
| **Rata-rata Penggunaan CPU (%)** | RoadRunner | 10 | 71.91 | 69.73 | 6.01 | 0.3837 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | FrankenPHP | 10 | 31.30 | 31.29 | 0.57 | 0.6546 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | RoadRunner | 10 | 42.90 | 42.86 | 0.25 | 0.0079 | Tidak Normal |



#### Hasil Uji Hipotesis Performa (FrankenPHP vs RoadRunner - 2 Worker)
| Metrik | Metode Uji | Nilai Uji | p-value | Signifikan? | Kesimpulan & Selisih |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Throughput (RPS)** | Welch T-Test | t = -4.1519 | 0.00078 | **Ya (p < 0.05)** | **RoadRunner unggul (+7.5%)** |
| **Rata-rata Latensi (ms)** | Welch T-Test | t = 4.0410 | 0.00116 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-37.0%)** |
| **P90 Latensi (ms)** | Welch T-Test | t = 3.7698 | 0.00185 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-34.7%)** |
| **P95 Latensi (ms)** | Mann-Whitney U | U = 88.00 | 0.00459 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-33.1%)** |
| **P99 Latensi (ms)** | Welch T-Test | t = 2.9550 | 0.01023 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-24.1%)** |
| **Rata-rata Penggunaan CPU (%)** | Welch T-Test | t = 6.0836 | 0.00001 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-19.6%)** |
| **Rata-rata Penggunaan Memori (MB)** | Mann-Whitney U | U = 0.00 | 0.00018 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-27.0%)** |


### A. Analisis Komparasi pada Konfigurasi 4 Worker
| Metrik | Server | N | Mean | Median | Std. Deviasi | Shapiro-Wilk (p) | Distribusi |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Throughput (RPS)** | FrankenPHP | 10 | 74.82 | 74.95 | 0.65 | 0.1161 | Normal |
| **Throughput (RPS)** | RoadRunner | 10 | 77.61 | 77.73 | 0.53 | 0.0001 | Tidak Normal |
| **Rata-rata Latensi (ms)** | FrankenPHP | 10 | 67.84 | 66.38 | 9.26 | 0.1237 | Normal |
| **Rata-rata Latensi (ms)** | RoadRunner | 10 | 29.78 | 28.42 | 7.02 | 0.0001 | Tidak Normal |
| **P90 Latensi (ms)** | FrankenPHP | 10 | 156.02 | 150.62 | 24.46 | 0.0420 | Tidak Normal |
| **P90 Latensi (ms)** | RoadRunner | 10 | 66.65 | 61.48 | 17.61 | 0.0000 | Tidak Normal |
| **P95 Latensi (ms)** | FrankenPHP | 10 | 236.99 | 222.81 | 34.76 | 0.1330 | Normal |
| **P95 Latensi (ms)** | RoadRunner | 10 | 88.53 | 79.74 | 31.79 | 0.0000 | Tidak Normal |
| **P99 Latensi (ms)** | FrankenPHP | 10 | 543.31 | 534.18 | 124.18 | 0.1404 | Normal |
| **P99 Latensi (ms)** | RoadRunner | 10 | 190.42 | 163.51 | 81.52 | 0.0325 | Tidak Normal |
| **Rata-rata Penggunaan CPU (%)** | FrankenPHP | 10 | 92.10 | 93.79 | 4.05 | 0.0728 | Normal |
| **Rata-rata Penggunaan CPU (%)** | RoadRunner | 10 | 69.70 | 67.82 | 8.02 | 0.0006 | Tidak Normal |
| **Rata-rata Penggunaan Memori (MB)** | FrankenPHP | 10 | 35.70 | 35.92 | 0.85 | 0.1266 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | RoadRunner | 10 | 66.77 | 66.69 | 0.30 | 0.0786 | Normal |



#### Hasil Uji Hipotesis Performa (FrankenPHP vs RoadRunner - 4 Worker)
| Metrik | Metode Uji | Nilai Uji | p-value | Signifikan? | Kesimpulan & Selisih |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Throughput (RPS)** | Mann-Whitney U | U = 0.00 | 0.00018 | **Ya (p < 0.05)** | **RoadRunner unggul (+3.7%)** |
| **Rata-rata Latensi (ms)** | Mann-Whitney U | U = 100.00 | 0.00018 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-56.1%)** |
| **P90 Latensi (ms)** | Mann-Whitney U | U = 100.00 | 0.00018 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-57.3%)** |
| **P95 Latensi (ms)** | Mann-Whitney U | U = 100.00 | 0.00018 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-62.6%)** |
| **P99 Latensi (ms)** | Mann-Whitney U | U = 99.00 | 0.00025 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-65.0%)** |
| **Rata-rata Penggunaan CPU (%)** | Mann-Whitney U | U = 96.00 | 0.00058 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-24.3%)** |
| **Rata-rata Penggunaan Memori (MB)** | Welch T-Test | t = -109.1701 | < 0.00001 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-46.5%)** |


### A. Analisis Komparasi pada Konfigurasi 8 Worker
| Metrik | Server | N | Mean | Median | Std. Deviasi | Shapiro-Wilk (p) | Distribusi |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Throughput (RPS)** | FrankenPHP | 10 | 75.43 | 75.83 | 1.08 | 0.0508 | Normal |
| **Throughput (RPS)** | RoadRunner | 10 | 77.57 | 77.61 | 0.34 | 0.1931 | Normal |
| **Rata-rata Latensi (ms)** | FrankenPHP | 10 | 59.80 | 55.38 | 14.96 | 0.0797 | Normal |
| **Rata-rata Latensi (ms)** | RoadRunner | 10 | 30.14 | 29.55 | 4.72 | 0.3975 | Normal |
| **P90 Latensi (ms)** | FrankenPHP | 10 | 134.63 | 113.12 | 50.76 | 0.0011 | Tidak Normal |
| **P90 Latensi (ms)** | RoadRunner | 10 | 63.36 | 63.54 | 5.40 | 0.6344 | Normal |
| **P95 Latensi (ms)** | FrankenPHP | 10 | 248.08 | 231.50 | 79.09 | 0.1059 | Normal |
| **P95 Latensi (ms)** | RoadRunner | 10 | 86.06 | 82.93 | 13.82 | 0.2902 | Normal |
| **P99 Latensi (ms)** | FrankenPHP | 10 | 576.95 | 525.45 | 159.88 | 0.4720 | Normal |
| **P99 Latensi (ms)** | RoadRunner | 10 | 252.96 | 238.47 | 101.27 | 0.4995 | Normal |
| **Rata-rata Penggunaan CPU (%)** | FrankenPHP | 10 | 89.80 | 90.30 | 7.33 | 0.2470 | Normal |
| **Rata-rata Penggunaan CPU (%)** | RoadRunner | 10 | 74.45 | 74.31 | 4.82 | 0.4927 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | FrankenPHP | 10 | 41.59 | 41.59 | 0.88 | 0.8790 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | RoadRunner | 10 | 115.88 | 114.66 | 3.53 | 0.0000 | Tidak Normal |



#### Hasil Uji Hipotesis Performa (FrankenPHP vs RoadRunner - 8 Worker)
| Metrik | Metode Uji | Nilai Uji | p-value | Signifikan? | Kesimpulan & Selisih |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Throughput (RPS)** | Welch T-Test | t = -5.9872 | 0.00010 | **Ya (p < 0.05)** | **RoadRunner unggul (+2.8%)** |
| **Rata-rata Latensi (ms)** | Welch T-Test | t = 5.9796 | 0.00010 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-49.6%)** |
| **P90 Latensi (ms)** | Mann-Whitney U | U = 100.00 | 0.00018 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-52.9%)** |
| **P95 Latensi (ms)** | Welch T-Test | t = 6.3813 | 0.00010 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-65.3%)** |
| **P99 Latensi (ms)** | Welch T-Test | t = 5.4136 | 0.00007 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-56.2%)** |
| **Rata-rata Penggunaan CPU (%)** | Welch T-Test | t = 5.5324 | 0.00005 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-17.1%)** |
| **Rata-rata Penggunaan Memori (MB)** | Mann-Whitney U | U = 0.00 | 0.00018 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-64.1%)** |


### B. Analisis Pengaruh Skalabilitas Worker terhadap Metrik (STEADY-100)
Uji signifikansi apakah variasi jumlah worker (2 vs 4 vs 8) menghasilkan perubahan performa yang signifikan secara statistik per masing-masing server:

| Server | Metrik | Uji Skalabilitas | Nilai Uji | p-value | Apakah Worker Berpengaruh Signifikan? |
| :--- | :--- | :--- | :---: | :---: | :---: |
| Frankenphp | Throughput (RPS) | Kruskal-Wallis | H = 21.10 | 0.00003 | **Ya (p < 0.05)** |
| Frankenphp | Rata-rata Latensi (ms) | Kruskal-Wallis | H = 20.97 | 0.00003 | **Ya (p < 0.05)** |
| Frankenphp | P90 Latensi (ms) | Kruskal-Wallis | H = 21.68 | 0.00002 | **Ya (p < 0.05)** |
| Frankenphp | P95 Latensi (ms) | Kruskal-Wallis | H = 18.59 | 0.00009 | **Ya (p < 0.05)** |
| Frankenphp | P99 Latensi (ms) | Kruskal-Wallis | H = 11.53 | 0.00314 | **Ya (p < 0.05)** |
| Frankenphp | Rata-rata Penggunaan CPU (%) | Kruskal-Wallis | H = 2.07 | 0.35437 | Tidak Signifikan |
| Frankenphp | Rata-rata Penggunaan Memori (MB) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Roadrunner | Throughput (RPS) | Kruskal-Wallis | H = 19.58 | 0.00006 | **Ya (p < 0.05)** |
| Roadrunner | Rata-rata Latensi (ms) | Kruskal-Wallis | H = 19.56 | 0.00006 | **Ya (p < 0.05)** |
| Roadrunner | P90 Latensi (ms) | Kruskal-Wallis | H = 19.42 | 0.00006 | **Ya (p < 0.05)** |
| Roadrunner | P95 Latensi (ms) | Kruskal-Wallis | H = 19.45 | 0.00006 | **Ya (p < 0.05)** |
| Roadrunner | P99 Latensi (ms) | Kruskal-Wallis | H = 20.29 | 0.00004 | **Ya (p < 0.05)** |
| Roadrunner | Rata-rata Penggunaan CPU (%) | Kruskal-Wallis | H = 5.39 | 0.06751 | Tidak Signifikan |
| Roadrunner | Rata-rata Penggunaan Memori (MB) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |



## Skenario Uji: STEADY-1000
---
### A. Analisis Komparasi pada Konfigurasi 2 Worker
| Metrik | Server | N | Mean | Median | Std. Deviasi | Shapiro-Wilk (p) | Distribusi |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Throughput (RPS)** | FrankenPHP | 10 | 85.12 | 85.16 | 2.12 | 0.2878 | Normal |
| **Throughput (RPS)** | RoadRunner | 10 | 91.62 | 92.48 | 2.90 | 0.0079 | Tidak Normal |
| **Rata-rata Latensi (ms)** | FrankenPHP | 10 | 8507.05 | 8494.22 | 245.21 | 0.1583 | Normal |
| **Rata-rata Latensi (ms)** | RoadRunner | 10 | 7832.11 | 7740.99 | 299.97 | 0.0032 | Tidak Normal |
| **P90 Latensi (ms)** | FrankenPHP | 10 | 10921.87 | 10883.78 | 331.08 | 0.0203 | Tidak Normal |
| **P90 Latensi (ms)** | RoadRunner | 10 | 10088.37 | 9884.66 | 688.16 | 0.0000 | Tidak Normal |
| **P95 Latensi (ms)** | FrankenPHP | 10 | 11189.30 | 11174.91 | 380.22 | 0.5252 | Normal |
| **P95 Latensi (ms)** | RoadRunner | 10 | 10280.32 | 9996.85 | 757.67 | 0.0001 | Tidak Normal |
| **P99 Latensi (ms)** | FrankenPHP | 10 | 11686.84 | 11819.36 | 477.25 | 0.3992 | Normal |
| **P99 Latensi (ms)** | RoadRunner | 10 | 10609.37 | 10218.24 | 870.43 | 0.0016 | Tidak Normal |
| **Rata-rata Penggunaan CPU (%)** | FrankenPHP | 10 | 96.78 | 97.03 | 4.07 | 0.5352 | Normal |
| **Rata-rata Penggunaan CPU (%)** | RoadRunner | 10 | 78.57 | 77.30 | 4.69 | 0.0197 | Tidak Normal |
| **Rata-rata Penggunaan Memori (MB)** | FrankenPHP | 10 | 82.46 | 82.17 | 1.68 | 0.1917 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | RoadRunner | 10 | 89.07 | 88.58 | 1.70 | 0.0010 | Tidak Normal |



#### Hasil Uji Hipotesis Performa (FrankenPHP vs RoadRunner - 2 Worker)
| Metrik | Metode Uji | Nilai Uji | p-value | Signifikan? | Kesimpulan & Selisih |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Throughput (RPS)** | Mann-Whitney U | U = 8.00 | 0.00171 | **Ya (p < 0.05)** | **RoadRunner unggul (+7.6%)** |
| **Rata-rata Latensi (ms)** | Mann-Whitney U | U = 92.00 | 0.00171 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-7.9%)** |
| **P90 Latensi (ms)** | Mann-Whitney U | U = 90.00 | 0.00283 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-7.6%)** |
| **P95 Latensi (ms)** | Mann-Whitney U | U = 90.00 | 0.00283 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-8.1%)** |
| **P99 Latensi (ms)** | Mann-Whitney U | U = 87.00 | 0.00580 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-9.2%)** |
| **Rata-rata Penggunaan CPU (%)** | Mann-Whitney U | U = 100.00 | 0.00018 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-18.8%)** |
| **Rata-rata Penggunaan Memori (MB)** | Mann-Whitney U | U = 0.00 | 0.00018 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-7.4%)** |


### A. Analisis Komparasi pada Konfigurasi 4 Worker
| Metrik | Server | N | Mean | Median | Std. Deviasi | Shapiro-Wilk (p) | Distribusi |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Throughput (RPS)** | FrankenPHP | 10 | 132.72 | 134.88 | 6.55 | 0.0041 | Tidak Normal |
| **Throughput (RPS)** | RoadRunner | 10 | 153.64 | 154.69 | 5.06 | 0.2527 | Normal |
| **Rata-rata Latensi (ms)** | FrankenPHP | 10 | 5076.04 | 4965.93 | 331.38 | 0.0018 | Tidak Normal |
| **Rata-rata Latensi (ms)** | RoadRunner | 10 | 4237.07 | 4195.91 | 179.07 | 0.1376 | Normal |
| **P90 Latensi (ms)** | FrankenPHP | 10 | 6825.61 | 6649.20 | 511.30 | 0.0005 | Tidak Normal |
| **P90 Latensi (ms)** | RoadRunner | 10 | 5623.71 | 5546.07 | 238.16 | 0.0341 | Tidak Normal |
| **P95 Latensi (ms)** | FrankenPHP | 10 | 7063.43 | 6854.38 | 530.59 | 0.0015 | Tidak Normal |
| **P95 Latensi (ms)** | RoadRunner | 10 | 5802.87 | 5726.86 | 255.23 | 0.1153 | Normal |
| **P99 Latensi (ms)** | FrankenPHP | 10 | 7566.78 | 7481.90 | 588.72 | 0.0963 | Normal |
| **P99 Latensi (ms)** | RoadRunner | 10 | 6206.75 | 6139.95 | 398.89 | 0.4227 | Normal |
| **Rata-rata Penggunaan CPU (%)** | FrankenPHP | 10 | 171.17 | 169.92 | 4.49 | 0.0008 | Tidak Normal |
| **Rata-rata Penggunaan CPU (%)** | RoadRunner | 10 | 158.66 | 156.26 | 5.42 | 0.0034 | Tidak Normal |
| **Rata-rata Penggunaan Memori (MB)** | FrankenPHP | 10 | 87.07 | 87.19 | 1.25 | 0.2671 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | RoadRunner | 10 | 112.89 | 112.03 | 1.96 | 0.0089 | Tidak Normal |



#### Hasil Uji Hipotesis Performa (FrankenPHP vs RoadRunner - 4 Worker)
| Metrik | Metode Uji | Nilai Uji | p-value | Signifikan? | Kesimpulan & Selisih |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Throughput (RPS)** | Mann-Whitney U | U = 0.00 | 0.00018 | **Ya (p < 0.05)** | **RoadRunner unggul (+15.8%)** |
| **Rata-rata Latensi (ms)** | Mann-Whitney U | U = 100.00 | 0.00018 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-16.5%)** |
| **P90 Latensi (ms)** | Mann-Whitney U | U = 100.00 | 0.00018 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-17.6%)** |
| **P95 Latensi (ms)** | Mann-Whitney U | U = 100.00 | 0.00018 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-17.8%)** |
| **P99 Latensi (ms)** | Welch T-Test | t = 6.0478 | 0.00002 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-18.0%)** |
| **Rata-rata Penggunaan CPU (%)** | Mann-Whitney U | U = 94.00 | 0.00101 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-7.3%)** |
| **Rata-rata Penggunaan Memori (MB)** | Mann-Whitney U | U = 0.00 | 0.00018 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-22.9%)** |


### A. Analisis Komparasi pada Konfigurasi 8 Worker
| Metrik | Server | N | Mean | Median | Std. Deviasi | Shapiro-Wilk (p) | Distribusi |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Throughput (RPS)** | FrankenPHP | 10 | 134.10 | 134.37 | 4.20 | 0.3928 | Normal |
| **Throughput (RPS)** | RoadRunner | 10 | 157.32 | 162.15 | 12.51 | 0.0526 | Normal |
| **Rata-rata Latensi (ms)** | FrankenPHP | 10 | 5008.18 | 4991.70 | 189.82 | 0.3479 | Normal |
| **Rata-rata Latensi (ms)** | RoadRunner | 10 | 4141.13 | 3956.20 | 450.05 | 0.0174 | Tidak Normal |
| **P90 Latensi (ms)** | FrankenPHP | 10 | 7004.35 | 6937.94 | 335.62 | 0.4636 | Normal |
| **P90 Latensi (ms)** | RoadRunner | 10 | 5787.91 | 5527.82 | 675.52 | 0.0256 | Tidak Normal |
| **P95 Latensi (ms)** | FrankenPHP | 10 | 7371.96 | 7306.25 | 454.87 | 0.5386 | Normal |
| **P95 Latensi (ms)** | RoadRunner | 10 | 6091.18 | 5840.60 | 785.19 | 0.0225 | Tidak Normal |
| **P99 Latensi (ms)** | FrankenPHP | 10 | 7930.25 | 7766.79 | 674.65 | 0.4607 | Normal |
| **P99 Latensi (ms)** | RoadRunner | 10 | 6647.74 | 6170.26 | 1085.26 | 0.0124 | Tidak Normal |
| **Rata-rata Penggunaan CPU (%)** | FrankenPHP | 10 | 188.73 | 188.52 | 2.34 | 0.1006 | Normal |
| **Rata-rata Penggunaan CPU (%)** | RoadRunner | 10 | 187.25 | 186.91 | 4.29 | 0.9775 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | FrankenPHP | 10 | 94.97 | 94.28 | 3.13 | 0.0179 | Tidak Normal |
| **Rata-rata Penggunaan Memori (MB)** | RoadRunner | 10 | 160.15 | 160.15 | 0.73 | 0.9786 | Normal |



#### Hasil Uji Hipotesis Performa (FrankenPHP vs RoadRunner - 8 Worker)
| Metrik | Metode Uji | Nilai Uji | p-value | Signifikan? | Kesimpulan & Selisih |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Throughput (RPS)** | Welch T-Test | t = -5.5681 | 0.00017 | **Ya (p < 0.05)** | **RoadRunner unggul (+17.3%)** |
| **Rata-rata Latensi (ms)** | Mann-Whitney U | U = 91.00 | 0.00220 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-17.3%)** |
| **P90 Latensi (ms)** | Mann-Whitney U | U = 90.00 | 0.00283 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-17.4%)** |
| **P95 Latensi (ms)** | Mann-Whitney U | U = 88.00 | 0.00459 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-17.4%)** |
| **P99 Latensi (ms)** | Mann-Whitney U | U = 85.00 | 0.00911 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-16.2%)** |
| **Rata-rata Penggunaan CPU (%)** | Welch T-Test | t = 0.9591 | 0.35388 | Tidak (p >= 0.05) | Performa seimbang (tidak berbeda signifikan) |
| **Rata-rata Penggunaan Memori (MB)** | Mann-Whitney U | U = 0.00 | 0.00018 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-40.7%)** |


### B. Analisis Pengaruh Skalabilitas Worker terhadap Metrik (STEADY-1000)
Uji signifikansi apakah variasi jumlah worker (2 vs 4 vs 8) menghasilkan perubahan performa yang signifikan secara statistik per masing-masing server:

| Server | Metrik | Uji Skalabilitas | Nilai Uji | p-value | Apakah Worker Berpengaruh Signifikan? |
| :--- | :--- | :--- | :---: | :---: | :---: |
| Frankenphp | Throughput (RPS) | Kruskal-Wallis | H = 19.40 | 0.00006 | **Ya (p < 0.05)** |
| Frankenphp | Rata-rata Latensi (ms) | Kruskal-Wallis | H = 19.40 | 0.00006 | **Ya (p < 0.05)** |
| Frankenphp | P90 Latensi (ms) | Kruskal-Wallis | H = 20.84 | 0.00003 | **Ya (p < 0.05)** |
| Frankenphp | P95 Latensi (ms) | Kruskal-Wallis | H = 21.24 | 0.00002 | **Ya (p < 0.05)** |
| Frankenphp | P99 Latensi (ms) | Kruskal-Wallis | H = 20.29 | 0.00004 | **Ya (p < 0.05)** |
| Frankenphp | Rata-rata Penggunaan CPU (%) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Frankenphp | Rata-rata Penggunaan Memori (MB) | Kruskal-Wallis | H = 25.30 | < 0.00001 | **Ya (p < 0.05)** |
| Roadrunner | Throughput (RPS) | Kruskal-Wallis | H = 20.60 | 0.00003 | **Ya (p < 0.05)** |
| Roadrunner | Rata-rata Latensi (ms) | Kruskal-Wallis | H = 20.60 | 0.00003 | **Ya (p < 0.05)** |
| Roadrunner | P90 Latensi (ms) | Kruskal-Wallis | H = 19.38 | 0.00006 | **Ya (p < 0.05)** |
| Roadrunner | P95 Latensi (ms) | Kruskal-Wallis | H = 19.37 | 0.00006 | **Ya (p < 0.05)** |
| Roadrunner | P99 Latensi (ms) | Kruskal-Wallis | H = 19.48 | 0.00006 | **Ya (p < 0.05)** |
| Roadrunner | Rata-rata Penggunaan CPU (%) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Roadrunner | Rata-rata Penggunaan Memori (MB) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |



## Skenario Uji: STEADY-500
---
### A. Analisis Komparasi pada Konfigurasi 2 Worker
| Metrik | Server | N | Mean | Median | Std. Deviasi | Shapiro-Wilk (p) | Distribusi |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Throughput (RPS)** | FrankenPHP | 10 | 76.47 | 74.94 | 4.57 | 0.0276 | Tidak Normal |
| **Throughput (RPS)** | RoadRunner | 10 | 84.09 | 85.25 | 4.83 | 0.0904 | Normal |
| **Rata-rata Latensi (ms)** | FrankenPHP | 10 | 4271.22 | 4364.76 | 313.92 | 0.0324 | Tidak Normal |
| **Rata-rata Latensi (ms)** | RoadRunner | 10 | 3791.18 | 3713.52 | 288.82 | 0.0615 | Normal |
| **P90 Latensi (ms)** | FrankenPHP | 10 | 5746.28 | 5930.43 | 458.61 | 0.0147 | Tidak Normal |
| **P90 Latensi (ms)** | RoadRunner | 10 | 5045.04 | 4900.01 | 409.77 | 0.1079 | Normal |
| **P95 Latensi (ms)** | FrankenPHP | 10 | 5940.41 | 6091.39 | 456.07 | 0.0101 | Tidak Normal |
| **P95 Latensi (ms)** | RoadRunner | 10 | 5232.35 | 5108.91 | 419.29 | 0.1121 | Normal |
| **P99 Latensi (ms)** | FrankenPHP | 10 | 6300.84 | 6351.34 | 431.51 | 0.0966 | Normal |
| **P99 Latensi (ms)** | RoadRunner | 10 | 5810.35 | 5691.51 | 604.69 | 0.1623 | Normal |
| **Rata-rata Penggunaan CPU (%)** | FrankenPHP | 10 | 107.15 | 110.02 | 6.31 | 0.0230 | Tidak Normal |
| **Rata-rata Penggunaan CPU (%)** | RoadRunner | 10 | 85.27 | 82.78 | 7.28 | 0.1427 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | FrankenPHP | 10 | 53.85 | 53.67 | 0.86 | 0.0982 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | RoadRunner | 10 | 63.04 | 62.86 | 0.65 | 0.0270 | Tidak Normal |



#### Hasil Uji Hipotesis Performa (FrankenPHP vs RoadRunner - 2 Worker)
| Metrik | Metode Uji | Nilai Uji | p-value | Signifikan? | Kesimpulan & Selisih |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Throughput (RPS)** | Mann-Whitney U | U = 13.00 | 0.00580 | **Ya (p < 0.05)** | **RoadRunner unggul (+10.0%)** |
| **Rata-rata Latensi (ms)** | Mann-Whitney U | U = 87.00 | 0.00580 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-11.2%)** |
| **P90 Latensi (ms)** | Mann-Whitney U | U = 87.00 | 0.00580 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-12.2%)** |
| **P95 Latensi (ms)** | Mann-Whitney U | U = 87.00 | 0.00580 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-11.9%)** |
| **P99 Latensi (ms)** | Welch T-Test | t = 2.0879 | 0.05286 | Tidak (p >= 0.05) | Performa seimbang (tidak berbeda signifikan) |
| **Rata-rata Penggunaan CPU (%)** | Mann-Whitney U | U = 98.00 | 0.00033 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-20.4%)** |
| **Rata-rata Penggunaan Memori (MB)** | Mann-Whitney U | U = 0.00 | 0.00018 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-14.6%)** |


### A. Analisis Komparasi pada Konfigurasi 4 Worker
| Metrik | Server | N | Mean | Median | Std. Deviasi | Shapiro-Wilk (p) | Distribusi |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Throughput (RPS)** | FrankenPHP | 10 | 121.19 | 122.63 | 6.37 | 0.0220 | Tidak Normal |
| **Throughput (RPS)** | RoadRunner | 10 | 141.60 | 142.74 | 5.78 | 0.0060 | Tidak Normal |
| **Rata-rata Latensi (ms)** | FrankenPHP | 10 | 2315.08 | 2265.72 | 190.22 | 0.0069 | Tidak Normal |
| **Rata-rata Latensi (ms)** | RoadRunner | 10 | 1831.43 | 1804.71 | 125.36 | 0.0026 | Tidak Normal |
| **P90 Latensi (ms)** | FrankenPHP | 10 | 3313.26 | 3207.53 | 364.58 | 0.0018 | Tidak Normal |
| **P90 Latensi (ms)** | RoadRunner | 10 | 2603.23 | 2532.53 | 229.68 | 0.0103 | Tidak Normal |
| **P95 Latensi (ms)** | FrankenPHP | 10 | 3524.01 | 3432.89 | 390.97 | 0.0131 | Tidak Normal |
| **P95 Latensi (ms)** | RoadRunner | 10 | 2773.80 | 2701.53 | 286.39 | 0.0229 | Tidak Normal |
| **P99 Latensi (ms)** | FrankenPHP | 10 | 3952.93 | 3930.98 | 482.04 | 0.0759 | Normal |
| **P99 Latensi (ms)** | RoadRunner | 10 | 3164.53 | 3010.11 | 456.62 | 0.0519 | Normal |
| **Rata-rata Penggunaan CPU (%)** | FrankenPHP | 10 | 169.88 | 170.17 | 4.18 | 0.5375 | Normal |
| **Rata-rata Penggunaan CPU (%)** | RoadRunner | 10 | 156.10 | 155.48 | 4.03 | 0.5852 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | FrankenPHP | 10 | 60.56 | 60.30 | 2.64 | 0.5926 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | RoadRunner | 10 | 86.47 | 86.38 | 0.62 | 0.3678 | Normal |



#### Hasil Uji Hipotesis Performa (FrankenPHP vs RoadRunner - 4 Worker)
| Metrik | Metode Uji | Nilai Uji | p-value | Signifikan? | Kesimpulan & Selisih |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Throughput (RPS)** | Mann-Whitney U | U = 1.00 | 0.00025 | **Ya (p < 0.05)** | **RoadRunner unggul (+16.8%)** |
| **Rata-rata Latensi (ms)** | Mann-Whitney U | U = 98.00 | 0.00033 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-20.9%)** |
| **P90 Latensi (ms)** | Mann-Whitney U | U = 95.00 | 0.00077 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-21.4%)** |
| **P95 Latensi (ms)** | Mann-Whitney U | U = 95.00 | 0.00077 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-21.3%)** |
| **P99 Latensi (ms)** | Welch T-Test | t = 3.7549 | 0.00146 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-19.9%)** |
| **Rata-rata Penggunaan CPU (%)** | Welch T-Test | t = 7.5080 | < 0.00001 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-8.1%)** |
| **Rata-rata Penggunaan Memori (MB)** | Welch T-Test | t = -30.2405 | < 0.00001 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-30.0%)** |


### A. Analisis Komparasi pada Konfigurasi 8 Worker
| Metrik | Server | N | Mean | Median | Std. Deviasi | Shapiro-Wilk (p) | Distribusi |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Throughput (RPS)** | FrankenPHP | 10 | 125.26 | 125.80 | 4.08 | 0.2440 | Normal |
| **Throughput (RPS)** | RoadRunner | 10 | 139.32 | 143.83 | 12.29 | 0.0261 | Tidak Normal |
| **Rata-rata Latensi (ms)** | FrankenPHP | 10 | 2200.16 | 2183.65 | 106.65 | 0.1529 | Normal |
| **Rata-rata Latensi (ms)** | RoadRunner | 10 | 1895.33 | 1781.17 | 289.52 | 0.0070 | Tidak Normal |
| **P90 Latensi (ms)** | FrankenPHP | 10 | 3259.41 | 3206.07 | 155.04 | 0.2580 | Normal |
| **P90 Latensi (ms)** | RoadRunner | 10 | 2998.30 | 2657.28 | 794.70 | 0.0003 | Tidak Normal |
| **P95 Latensi (ms)** | FrankenPHP | 10 | 3475.56 | 3428.32 | 206.85 | 0.6324 | Normal |
| **P95 Latensi (ms)** | RoadRunner | 10 | 3417.31 | 2823.00 | 1451.20 | 0.0000 | Tidak Normal |
| **P99 Latensi (ms)** | FrankenPHP | 10 | 3914.50 | 3805.23 | 366.08 | 0.3791 | Normal |
| **P99 Latensi (ms)** | RoadRunner | 10 | 4147.64 | 3254.78 | 2111.00 | 0.0001 | Tidak Normal |
| **Rata-rata Penggunaan CPU (%)** | FrankenPHP | 10 | 180.55 | 181.24 | 5.44 | 0.0071 | Tidak Normal |
| **Rata-rata Penggunaan CPU (%)** | RoadRunner | 10 | 179.00 | 179.75 | 1.73 | 0.0050 | Tidak Normal |
| **Rata-rata Penggunaan Memori (MB)** | FrankenPHP | 10 | 65.05 | 64.34 | 1.59 | 0.0944 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | RoadRunner | 10 | 134.28 | 134.40 | 0.68 | 0.1281 | Normal |



#### Hasil Uji Hipotesis Performa (FrankenPHP vs RoadRunner - 8 Worker)
| Metrik | Metode Uji | Nilai Uji | p-value | Signifikan? | Kesimpulan & Selisih |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Throughput (RPS)** | Mann-Whitney U | U = 17.00 | 0.01402 | **Ya (p < 0.05)** | **RoadRunner unggul (+11.2%)** |
| **Rata-rata Latensi (ms)** | Mann-Whitney U | U = 83.00 | 0.01402 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-13.9%)** |
| **P90 Latensi (ms)** | Mann-Whitney U | U = 79.00 | 0.03121 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-8.0%)** |
| **P95 Latensi (ms)** | Mann-Whitney U | U = 76.00 | 0.05390 | Tidak (p >= 0.05) | Performa seimbang (tidak berbeda signifikan) |
| **P99 Latensi (ms)** | Mann-Whitney U | U = 66.00 | 0.24132 | Tidak (p >= 0.05) | Performa seimbang (tidak berbeda signifikan) |
| **Rata-rata Penggunaan CPU (%)** | Mann-Whitney U | U = 76.00 | 0.05390 | Tidak (p >= 0.05) | Performa seimbang (tidak berbeda signifikan) |
| **Rata-rata Penggunaan Memori (MB)** | Welch T-Test | t = -126.8892 | < 0.00001 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-51.6%)** |


### B. Analisis Pengaruh Skalabilitas Worker terhadap Metrik (STEADY-500)
Uji signifikansi apakah variasi jumlah worker (2 vs 4 vs 8) menghasilkan perubahan performa yang signifikan secara statistik per masing-masing server:

| Server | Metrik | Uji Skalabilitas | Nilai Uji | p-value | Apakah Worker Berpengaruh Signifikan? |
| :--- | :--- | :--- | :---: | :---: | :---: |
| Frankenphp | Throughput (RPS) | Kruskal-Wallis | H = 20.97 | 0.00003 | **Ya (p < 0.05)** |
| Frankenphp | Rata-rata Latensi (ms) | Kruskal-Wallis | H = 20.97 | 0.00003 | **Ya (p < 0.05)** |
| Frankenphp | P90 Latensi (ms) | Kruskal-Wallis | H = 19.42 | 0.00006 | **Ya (p < 0.05)** |
| Frankenphp | P95 Latensi (ms) | Kruskal-Wallis | H = 19.38 | 0.00006 | **Ya (p < 0.05)** |
| Frankenphp | P99 Latensi (ms) | Kruskal-Wallis | H = 19.35 | 0.00006 | **Ya (p < 0.05)** |
| Frankenphp | Rata-rata Penggunaan CPU (%) | Kruskal-Wallis | H = 23.91 | < 0.00001 | **Ya (p < 0.05)** |
| Frankenphp | Rata-rata Penggunaan Memori (MB) | Kruskal-Wallis | H = 24.14 | < 0.00001 | **Ya (p < 0.05)** |
| Roadrunner | Throughput (RPS) | Kruskal-Wallis | H = 19.42 | 0.00006 | **Ya (p < 0.05)** |
| Roadrunner | Rata-rata Latensi (ms) | Kruskal-Wallis | H = 19.42 | 0.00006 | **Ya (p < 0.05)** |
| Roadrunner | P90 Latensi (ms) | Kruskal-Wallis | H = 18.84 | 0.00008 | **Ya (p < 0.05)** |
| Roadrunner | P95 Latensi (ms) | Kruskal-Wallis | H = 18.16 | 0.00011 | **Ya (p < 0.05)** |
| Roadrunner | P99 Latensi (ms) | Kruskal-Wallis | H = 17.85 | 0.00013 | **Ya (p < 0.05)** |
| Roadrunner | Rata-rata Penggunaan CPU (%) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Roadrunner | Rata-rata Penggunaan Memori (MB) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |


