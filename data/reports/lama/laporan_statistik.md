# LAPORAN ANALISIS STATISTIK PENELITIAN BENCHMARK MULTI-WORKER
Laporan ini berisi ringkasan statistik deskriptif, uji normalitas (Shapiro-Wilk), uji komparatif hipotesis (Welch's T-Test / Mann-Whitney U), dan analisis pengaruh skalabilitas worker untuk naskah Bab IV Skripsi.

## Skenario Uji: BURST
---
### A. Analisis Komparasi pada Konfigurasi 2 Worker
| Metrik | Server | N | Mean | Median | Std. Deviasi | Shapiro-Wilk (p) | Distribusi |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Throughput (RPS)** | FrankenPHP | 10 | 143.00 | 143.25 | 0.67 | 0.1415 | Normal |
| **Throughput (RPS)** | RoadRunner | 10 | 136.95 | 137.05 | 0.29 | 0.2336 | Normal |
| **Rata-rata Latensi (ms)** | FrankenPHP | 10 | 5178.57 | 5162.01 | 34.12 | 0.0726 | Normal |
| **Rata-rata Latensi (ms)** | RoadRunner | 10 | 5468.30 | 5463.76 | 12.15 | 0.1551 | Normal |
| **P90 Latensi (ms)** | FrankenPHP | 10 | 5873.56 | 5866.49 | 25.26 | 0.1972 | Normal |
| **P90 Latensi (ms)** | RoadRunner | 10 | 6223.09 | 6224.16 | 17.00 | 0.5890 | Normal |
| **P95 Latensi (ms)** | FrankenPHP | 10 | 5942.18 | 5900.68 | 143.30 | 0.0000 | Tidak Normal |
| **P95 Latensi (ms)** | RoadRunner | 10 | 6252.89 | 6238.32 | 48.53 | 0.0010 | Tidak Normal |
| **P99 Latensi (ms)** | FrankenPHP | 10 | 6275.26 | 5962.03 | 525.17 | 0.0023 | Tidak Normal |
| **P99 Latensi (ms)** | RoadRunner | 10 | 6310.08 | 6269.93 | 134.71 | 0.0000 | Tidak Normal |
| **Rata-rata Penggunaan CPU (%)** | FrankenPHP | 10 | 34.68 | 34.24 | 0.93 | 0.0450 | Tidak Normal |
| **Rata-rata Penggunaan CPU (%)** | RoadRunner | 10 | 29.50 | 29.34 | 0.50 | 0.2754 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | FrankenPHP | 10 | 89.00 | 88.72 | 1.94 | 0.6085 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | RoadRunner | 10 | 88.72 | 88.75 | 0.30 | 0.9606 | Normal |



#### Hasil Uji Hipotesis Performa (FrankenPHP vs RoadRunner - 2 Worker)
| Metrik | Metode Uji | Nilai Uji | p-value | Signifikan? | Kesimpulan & Selisih |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Throughput (RPS)** | Welch T-Test | t = 26.3676 | < 0.00001 | **Ya (p < 0.05)** | **FrankenPHP unggul (+4.4%)** |
| **Rata-rata Latensi (ms)** | Welch T-Test | t = -25.2927 | < 0.00001 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-5.3%)** |
| **P90 Latensi (ms)** | Welch T-Test | t = -36.3041 | < 0.00001 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-5.6%)** |
| **P95 Latensi (ms)** | Mann-Whitney U | U = 9.00 | 0.00220 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-5.0%)** |
| **P99 Latensi (ms)** | Mann-Whitney U | U = 30.00 | 0.14047 | Tidak (p >= 0.05) | Performa seimbang (tidak berbeda signifikan) |
| **Rata-rata Penggunaan CPU (%)** | Mann-Whitney U | U = 100.00 | 0.00018 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-15.0%)** |
| **Rata-rata Penggunaan Memori (MB)** | Welch T-Test | t = 0.4358 | 0.67282 | Tidak (p >= 0.05) | Performa seimbang (tidak berbeda signifikan) |


### A. Analisis Komparasi pada Konfigurasi 4 Worker
| Metrik | Server | N | Mean | Median | Std. Deviasi | Shapiro-Wilk (p) | Distribusi |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Throughput (RPS)** | FrankenPHP | 10 | 271.23 | 276.84 | 9.92 | 0.0232 | Tidak Normal |
| **Throughput (RPS)** | RoadRunner | 10 | 263.44 | 265.35 | 5.80 | 0.1018 | Normal |
| **Rata-rata Latensi (ms)** | FrankenPHP | 10 | 2240.38 | 2171.93 | 120.12 | 0.0226 | Tidak Normal |
| **Rata-rata Latensi (ms)** | RoadRunner | 10 | 2335.64 | 2312.74 | 71.40 | 0.0774 | Normal |
| **P90 Latensi (ms)** | FrankenPHP | 10 | 2623.41 | 2507.38 | 188.61 | 0.0105 | Tidak Normal |
| **P90 Latensi (ms)** | RoadRunner | 10 | 2726.41 | 2673.07 | 120.52 | 0.0400 | Tidak Normal |
| **P95 Latensi (ms)** | FrankenPHP | 10 | 2677.70 | 2575.34 | 208.64 | 0.0542 | Normal |
| **P95 Latensi (ms)** | RoadRunner | 10 | 2763.53 | 2694.17 | 149.07 | 0.0458 | Tidak Normal |
| **P99 Latensi (ms)** | FrankenPHP | 10 | 2955.55 | 2873.55 | 436.63 | 0.0097 | Tidak Normal |
| **P99 Latensi (ms)** | RoadRunner | 10 | 3009.98 | 2828.43 | 495.44 | 0.0039 | Tidak Normal |
| **Rata-rata Penggunaan CPU (%)** | FrankenPHP | 10 | 76.81 | 67.59 | 14.69 | 0.0205 | Tidak Normal |
| **Rata-rata Penggunaan CPU (%)** | RoadRunner | 10 | 64.72 | 62.49 | 7.57 | 0.1070 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | FrankenPHP | 10 | 94.12 | 93.23 | 4.65 | 0.7648 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | RoadRunner | 10 | 109.72 | 109.84 | 0.30 | 0.0064 | Tidak Normal |



#### Hasil Uji Hipotesis Performa (FrankenPHP vs RoadRunner - 4 Worker)
| Metrik | Metode Uji | Nilai Uji | p-value | Signifikan? | Kesimpulan & Selisih |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Throughput (RPS)** | Mann-Whitney U | U = 74.00 | 0.07566 | Tidak (p >= 0.05) | Performa seimbang (tidak berbeda signifikan) |
| **Rata-rata Latensi (ms)** | Mann-Whitney U | U = 27.00 | 0.08897 | Tidak (p >= 0.05) | Performa seimbang (tidak berbeda signifikan) |
| **P90 Latensi (ms)** | Mann-Whitney U | U = 30.00 | 0.14047 | Tidak (p >= 0.05) | Performa seimbang (tidak berbeda signifikan) |
| **P95 Latensi (ms)** | Mann-Whitney U | U = 30.00 | 0.14047 | Tidak (p >= 0.05) | Performa seimbang (tidak berbeda signifikan) |
| **P99 Latensi (ms)** | Mann-Whitney U | U = 48.00 | 0.90972 | Tidak (p >= 0.05) | Performa seimbang (tidak berbeda signifikan) |
| **Rata-rata Penggunaan CPU (%)** | Mann-Whitney U | U = 77.00 | 0.04515 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-15.7%)** |
| **Rata-rata Penggunaan Memori (MB)** | Mann-Whitney U | U = 0.00 | 0.00018 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-14.2%)** |


### A. Analisis Komparasi pada Konfigurasi 8 Worker
| Metrik | Server | N | Mean | Median | Std. Deviasi | Shapiro-Wilk (p) | Distribusi |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Throughput (RPS)** | FrankenPHP | 10 | 520.20 | 520.45 | 2.89 | 0.3919 | Normal |
| **Throughput (RPS)** | RoadRunner | 10 | 505.87 | 505.82 | 1.26 | 0.2760 | Normal |
| **Rata-rata Latensi (ms)** | FrankenPHP | 10 | 680.83 | 679.09 | 9.47 | 0.2491 | Normal |
| **Rata-rata Latensi (ms)** | RoadRunner | 10 | 729.73 | 729.26 | 5.18 | 0.6248 | Normal |
| **P90 Latensi (ms)** | FrankenPHP | 10 | 829.81 | 829.99 | 14.16 | 0.9216 | Normal |
| **P90 Latensi (ms)** | RoadRunner | 10 | 881.79 | 881.57 | 8.03 | 0.1588 | Normal |
| **P95 Latensi (ms)** | FrankenPHP | 10 | 899.84 | 899.85 | 52.98 | 0.1638 | Normal |
| **P95 Latensi (ms)** | RoadRunner | 10 | 922.78 | 913.15 | 27.11 | 0.1357 | Normal |
| **P99 Latensi (ms)** | FrankenPHP | 10 | 1505.89 | 1503.34 | 179.51 | 0.9979 | Normal |
| **P99 Latensi (ms)** | RoadRunner | 10 | 1126.04 | 1072.18 | 136.54 | 0.0893 | Normal |
| **Rata-rata Penggunaan CPU (%)** | FrankenPHP | 10 | 119.47 | 119.49 | 2.12 | 0.7606 | Normal |
| **Rata-rata Penggunaan CPU (%)** | RoadRunner | 10 | 116.43 | 116.64 | 2.05 | 0.3039 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | FrankenPHP | 10 | 105.04 | 103.44 | 8.93 | 0.9119 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | RoadRunner | 10 | 153.28 | 153.07 | 0.50 | 0.2042 | Normal |



#### Hasil Uji Hipotesis Performa (FrankenPHP vs RoadRunner - 8 Worker)
| Metrik | Metode Uji | Nilai Uji | p-value | Signifikan? | Kesimpulan & Selisih |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Throughput (RPS)** | Welch T-Test | t = 14.3866 | < 0.00001 | **Ya (p < 0.05)** | **FrankenPHP unggul (+2.8%)** |
| **Rata-rata Latensi (ms)** | Welch T-Test | t = -14.3293 | < 0.00001 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-6.7%)** |
| **P90 Latensi (ms)** | Welch T-Test | t = -10.0966 | < 0.00001 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-5.9%)** |
| **P95 Latensi (ms)** | Welch T-Test | t = -1.2187 | 0.24397 | Tidak (p >= 0.05) | Performa seimbang (tidak berbeda signifikan) |
| **P99 Latensi (ms)** | Welch T-Test | t = 5.3259 | 0.00006 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-25.2%)** |
| **Rata-rata Penggunaan CPU (%)** | Welch T-Test | t = 3.2569 | 0.00438 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-2.5%)** |
| **Rata-rata Penggunaan Memori (MB)** | Welch T-Test | t = -17.0513 | < 0.00001 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-31.5%)** |


### B. Analisis Pengaruh Skalabilitas Worker terhadap Metrik (BURST)
Uji signifikansi apakah variasi jumlah worker (2 vs 4 vs 8) menghasilkan perubahan performa yang signifikan secara statistik per masing-masing server:

| Server | Metrik | Uji Skalabilitas | Nilai Uji | p-value | Apakah Worker Berpengaruh Signifikan? |
| :--- | :--- | :--- | :---: | :---: | :---: |
| Frankenphp | Throughput (RPS) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Frankenphp | Rata-rata Latensi (ms) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Frankenphp | P90 Latensi (ms) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Frankenphp | P95 Latensi (ms) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Frankenphp | P99 Latensi (ms) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Frankenphp | Rata-rata Penggunaan CPU (%) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Frankenphp | Rata-rata Penggunaan Memori (MB) | Kruskal-Wallis | H = 19.54 | 0.00006 | **Ya (p < 0.05)** |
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
| **Throughput (RPS)** | FrankenPHP | 10 | 70.75 | 71.20 | 2.06 | 0.0039 | Tidak Normal |
| **Throughput (RPS)** | RoadRunner | 10 | 76.01 | 76.21 | 0.64 | 0.0065 | Tidak Normal |
| **Rata-rata Latensi (ms)** | FrankenPHP | 10 | 130.91 | 122.36 | 35.17 | 0.0018 | Tidak Normal |
| **Rata-rata Latensi (ms)** | RoadRunner | 10 | 52.61 | 49.98 | 9.13 | 0.0150 | Tidak Normal |
| **P90 Latensi (ms)** | FrankenPHP | 10 | 247.01 | 236.41 | 35.42 | 0.6646 | Normal |
| **P90 Latensi (ms)** | RoadRunner | 10 | 100.51 | 99.61 | 8.63 | 0.4139 | Normal |
| **P95 Latensi (ms)** | FrankenPHP | 10 | 347.62 | 344.31 | 50.18 | 0.6912 | Normal |
| **P95 Latensi (ms)** | RoadRunner | 10 | 126.25 | 123.78 | 13.88 | 0.2661 | Normal |
| **P99 Latensi (ms)** | FrankenPHP | 10 | 1508.94 | 842.59 | 2174.13 | 0.0000 | Tidak Normal |
| **P99 Latensi (ms)** | RoadRunner | 10 | 214.71 | 182.47 | 76.64 | 0.0012 | Tidak Normal |
| **Rata-rata Penggunaan CPU (%)** | FrankenPHP | 10 | 65.76 | 63.44 | 4.50 | 0.0579 | Normal |
| **Rata-rata Penggunaan CPU (%)** | RoadRunner | 10 | 52.07 | 51.85 | 1.23 | 0.4211 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | FrankenPHP | 10 | 33.11 | 33.30 | 1.29 | 0.0043 | Tidak Normal |
| **Rata-rata Penggunaan Memori (MB)** | RoadRunner | 10 | 42.78 | 42.54 | 0.70 | 0.0000 | Tidak Normal |



#### Hasil Uji Hipotesis Performa (FrankenPHP vs RoadRunner - 2 Worker)
| Metrik | Metode Uji | Nilai Uji | p-value | Signifikan? | Kesimpulan & Selisih |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Throughput (RPS)** | Mann-Whitney U | U = 0.00 | 0.00018 | **Ya (p < 0.05)** | **RoadRunner unggul (+7.4%)** |
| **Rata-rata Latensi (ms)** | Mann-Whitney U | U = 100.00 | 0.00018 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-59.8%)** |
| **P90 Latensi (ms)** | Welch T-Test | t = 12.7058 | < 0.00001 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-59.3%)** |
| **P95 Latensi (ms)** | Welch T-Test | t = 13.4467 | < 0.00001 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-63.7%)** |
| **P99 Latensi (ms)** | Mann-Whitney U | U = 100.00 | 0.00018 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-85.8%)** |
| **Rata-rata Penggunaan CPU (%)** | Welch T-Test | t = 9.2750 | < 0.00001 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-20.8%)** |
| **Rata-rata Penggunaan Memori (MB)** | Mann-Whitney U | U = 0.00 | 0.00018 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-22.6%)** |


### A. Analisis Komparasi pada Konfigurasi 4 Worker
| Metrik | Server | N | Mean | Median | Std. Deviasi | Shapiro-Wilk (p) | Distribusi |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Throughput (RPS)** | FrankenPHP | 10 | 71.25 | 71.28 | 2.19 | 0.1451 | Normal |
| **Throughput (RPS)** | RoadRunner | 10 | 75.61 | 75.38 | 0.94 | 0.0090 | Tidak Normal |
| **Rata-rata Latensi (ms)** | FrankenPHP | 10 | 121.96 | 121.42 | 33.16 | 0.2355 | Normal |
| **Rata-rata Latensi (ms)** | RoadRunner | 10 | 57.15 | 60.11 | 12.79 | 0.0085 | Tidak Normal |
| **P90 Latensi (ms)** | FrankenPHP | 10 | 319.38 | 331.82 | 89.78 | 0.0070 | Tidak Normal |
| **P90 Latensi (ms)** | RoadRunner | 10 | 155.70 | 166.63 | 44.00 | 0.0369 | Tidak Normal |
| **P95 Latensi (ms)** | FrankenPHP | 10 | 443.21 | 456.68 | 119.59 | 0.0215 | Tidak Normal |
| **P95 Latensi (ms)** | RoadRunner | 10 | 242.63 | 265.93 | 69.08 | 0.0011 | Tidak Normal |
| **P99 Latensi (ms)** | FrankenPHP | 10 | 763.50 | 728.83 | 230.23 | 0.5164 | Normal |
| **P99 Latensi (ms)** | RoadRunner | 10 | 413.53 | 448.64 | 108.82 | 0.0001 | Tidak Normal |
| **Rata-rata Penggunaan CPU (%)** | FrankenPHP | 10 | 104.19 | 107.00 | 10.81 | 0.0000 | Tidak Normal |
| **Rata-rata Penggunaan CPU (%)** | RoadRunner | 10 | 88.37 | 91.81 | 11.76 | 0.0008 | Tidak Normal |
| **Rata-rata Penggunaan Memori (MB)** | FrankenPHP | 10 | 36.41 | 36.49 | 1.18 | 0.5877 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | RoadRunner | 10 | 67.12 | 66.78 | 0.91 | 0.0001 | Tidak Normal |



#### Hasil Uji Hipotesis Performa (FrankenPHP vs RoadRunner - 4 Worker)
| Metrik | Metode Uji | Nilai Uji | p-value | Signifikan? | Kesimpulan & Selisih |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Throughput (RPS)** | Mann-Whitney U | U = 9.00 | 0.00220 | **Ya (p < 0.05)** | **RoadRunner unggul (+6.1%)** |
| **Rata-rata Latensi (ms)** | Mann-Whitney U | U = 91.00 | 0.00220 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-53.1%)** |
| **P90 Latensi (ms)** | Mann-Whitney U | U = 91.00 | 0.00220 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-51.2%)** |
| **P95 Latensi (ms)** | Mann-Whitney U | U = 91.00 | 0.00220 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-45.3%)** |
| **P99 Latensi (ms)** | Mann-Whitney U | U = 91.00 | 0.00220 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-45.8%)** |
| **Rata-rata Penggunaan CPU (%)** | Mann-Whitney U | U = 91.00 | 0.00220 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-15.2%)** |
| **Rata-rata Penggunaan Memori (MB)** | Mann-Whitney U | U = 0.00 | 0.00018 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-45.8%)** |


### A. Analisis Komparasi pada Konfigurasi 8 Worker
| Metrik | Server | N | Mean | Median | Std. Deviasi | Shapiro-Wilk (p) | Distribusi |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Throughput (RPS)** | FrankenPHP | 10 | 76.92 | 76.87 | 0.35 | 0.0025 | Tidak Normal |
| **Throughput (RPS)** | RoadRunner | 10 | 78.22 | 78.25 | 0.11 | 0.2393 | Normal |
| **Rata-rata Latensi (ms)** | FrankenPHP | 10 | 39.63 | 40.36 | 5.10 | 0.0008 | Tidak Normal |
| **Rata-rata Latensi (ms)** | RoadRunner | 10 | 21.88 | 21.01 | 1.60 | 0.0043 | Tidak Normal |
| **P90 Latensi (ms)** | FrankenPHP | 10 | 71.17 | 72.61 | 5.18 | 0.1103 | Normal |
| **P90 Latensi (ms)** | RoadRunner | 10 | 47.38 | 47.26 | 0.63 | 0.0725 | Normal |
| **P95 Latensi (ms)** | FrankenPHP | 10 | 124.19 | 129.38 | 23.60 | 0.1948 | Normal |
| **P95 Latensi (ms)** | RoadRunner | 10 | 52.17 | 51.62 | 1.28 | 0.2709 | Normal |
| **P99 Latensi (ms)** | FrankenPHP | 10 | 415.33 | 436.23 | 111.88 | 0.0023 | Tidak Normal |
| **P99 Latensi (ms)** | RoadRunner | 10 | 83.33 | 70.03 | 24.39 | 0.0052 | Tidak Normal |
| **Rata-rata Penggunaan CPU (%)** | FrankenPHP | 10 | 68.35 | 68.25 | 2.52 | 0.7028 | Normal |
| **Rata-rata Penggunaan CPU (%)** | RoadRunner | 10 | 55.53 | 55.16 | 1.49 | 0.2343 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | FrankenPHP | 10 | 41.64 | 41.84 | 0.91 | 0.4271 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | RoadRunner | 10 | 114.60 | 114.46 | 0.35 | 0.0008 | Tidak Normal |



#### Hasil Uji Hipotesis Performa (FrankenPHP vs RoadRunner - 8 Worker)
| Metrik | Metode Uji | Nilai Uji | p-value | Signifikan? | Kesimpulan & Selisih |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Throughput (RPS)** | Mann-Whitney U | U = 0.00 | 0.00018 | **Ya (p < 0.05)** | **RoadRunner unggul (+1.7%)** |
| **Rata-rata Latensi (ms)** | Mann-Whitney U | U = 100.00 | 0.00018 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-44.8%)** |
| **P90 Latensi (ms)** | Welch T-Test | t = 14.4130 | < 0.00001 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-33.4%)** |
| **P95 Latensi (ms)** | Welch T-Test | t = 9.6368 | < 0.00001 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-58.0%)** |
| **P99 Latensi (ms)** | Mann-Whitney U | U = 98.00 | 0.00033 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-79.9%)** |
| **Rata-rata Penggunaan CPU (%)** | Welch T-Test | t = 13.8400 | < 0.00001 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-18.8%)** |
| **Rata-rata Penggunaan Memori (MB)** | Mann-Whitney U | U = 0.00 | 0.00018 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-63.7%)** |


### B. Analisis Pengaruh Skalabilitas Worker terhadap Metrik (STEADY-100)
Uji signifikansi apakah variasi jumlah worker (2 vs 4 vs 8) menghasilkan perubahan performa yang signifikan secara statistik per masing-masing server:

| Server | Metrik | Uji Skalabilitas | Nilai Uji | p-value | Apakah Worker Berpengaruh Signifikan? |
| :--- | :--- | :--- | :---: | :---: | :---: |
| Frankenphp | Throughput (RPS) | Kruskal-Wallis | H = 19.36 | 0.00006 | **Ya (p < 0.05)** |
| Frankenphp | Rata-rata Latensi (ms) | Kruskal-Wallis | H = 19.37 | 0.00006 | **Ya (p < 0.05)** |
| Frankenphp | P90 Latensi (ms) | Kruskal-Wallis | H = 22.89 | 0.00001 | **Ya (p < 0.05)** |
| Frankenphp | P95 Latensi (ms) | Kruskal-Wallis | H = 21.93 | 0.00002 | **Ya (p < 0.05)** |
| Frankenphp | P99 Latensi (ms) | Kruskal-Wallis | H = 13.74 | 0.00104 | **Ya (p < 0.05)** |
| Frankenphp | Rata-rata Penggunaan CPU (%) | Kruskal-Wallis | H = 20.60 | 0.00003 | **Ya (p < 0.05)** |
| Frankenphp | Rata-rata Penggunaan Memori (MB) | Kruskal-Wallis | H = 25.55 | < 0.00001 | **Ya (p < 0.05)** |
| Roadrunner | Throughput (RPS) | Kruskal-Wallis | H = 20.80 | 0.00003 | **Ya (p < 0.05)** |
| Roadrunner | Rata-rata Latensi (ms) | Kruskal-Wallis | H = 20.52 | 0.00003 | **Ya (p < 0.05)** |
| Roadrunner | P90 Latensi (ms) | Kruskal-Wallis | H = 23.48 | < 0.00001 | **Ya (p < 0.05)** |
| Roadrunner | P95 Latensi (ms) | Kruskal-Wallis | H = 23.48 | < 0.00001 | **Ya (p < 0.05)** |
| Roadrunner | P99 Latensi (ms) | Kruskal-Wallis | H = 22.51 | 0.00001 | **Ya (p < 0.05)** |
| Roadrunner | Rata-rata Penggunaan CPU (%) | Kruskal-Wallis | H = 25.29 | < 0.00001 | **Ya (p < 0.05)** |
| Roadrunner | Rata-rata Penggunaan Memori (MB) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |



## Skenario Uji: STEADY-1000
---
### A. Analisis Komparasi pada Konfigurasi 2 Worker
| Metrik | Server | N | Mean | Median | Std. Deviasi | Shapiro-Wilk (p) | Distribusi |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Throughput (RPS)** | FrankenPHP | 10 | 94.22 | 94.61 | 1.47 | 0.0415 | Tidak Normal |
| **Throughput (RPS)** | RoadRunner | 10 | 99.08 | 99.06 | 0.42 | 0.6264 | Normal |
| **Rata-rata Latensi (ms)** | FrankenPHP | 10 | 7576.65 | 7543.48 | 138.10 | 0.0487 | Tidak Normal |
| **Rata-rata Latensi (ms)** | RoadRunner | 10 | 7149.16 | 7146.64 | 33.72 | 0.6435 | Normal |
| **P90 Latensi (ms)** | FrankenPHP | 10 | 9883.90 | 9790.48 | 343.06 | 0.0018 | Tidak Normal |
| **P90 Latensi (ms)** | RoadRunner | 10 | 9075.14 | 9081.52 | 53.65 | 0.8388 | Normal |
| **P95 Latensi (ms)** | FrankenPHP | 10 | 10073.05 | 9913.70 | 494.41 | 0.0004 | Tidak Normal |
| **P95 Latensi (ms)** | RoadRunner | 10 | 9203.04 | 9190.85 | 104.48 | 0.3085 | Normal |
| **P99 Latensi (ms)** | FrankenPHP | 10 | 10363.59 | 10142.56 | 566.92 | 0.0013 | Tidak Normal |
| **P99 Latensi (ms)** | RoadRunner | 10 | 9459.21 | 9355.55 | 264.40 | 0.1266 | Normal |
| **Rata-rata Penggunaan CPU (%)** | FrankenPHP | 10 | 84.65 | 84.14 | 2.59 | 0.3435 | Normal |
| **Rata-rata Penggunaan CPU (%)** | RoadRunner | 10 | 67.70 | 67.73 | 0.60 | 0.6808 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | FrankenPHP | 10 | 83.52 | 83.64 | 1.03 | 0.8887 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | RoadRunner | 10 | 87.78 | 87.78 | 0.12 | 0.5033 | Normal |



#### Hasil Uji Hipotesis Performa (FrankenPHP vs RoadRunner - 2 Worker)
| Metrik | Metode Uji | Nilai Uji | p-value | Signifikan? | Kesimpulan & Selisih |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Throughput (RPS)** | Mann-Whitney U | U = 0.00 | 0.00018 | **Ya (p < 0.05)** | **RoadRunner unggul (+5.2%)** |
| **Rata-rata Latensi (ms)** | Mann-Whitney U | U = 100.00 | 0.00018 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-5.6%)** |
| **P90 Latensi (ms)** | Mann-Whitney U | U = 100.00 | 0.00018 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-8.2%)** |
| **P95 Latensi (ms)** | Mann-Whitney U | U = 100.00 | 0.00018 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-8.6%)** |
| **P99 Latensi (ms)** | Mann-Whitney U | U = 99.00 | 0.00025 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-8.7%)** |
| **Rata-rata Penggunaan CPU (%)** | Welch T-Test | t = 20.1817 | < 0.00001 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-20.0%)** |
| **Rata-rata Penggunaan Memori (MB)** | Welch T-Test | t = -12.9675 | < 0.00001 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-4.9%)** |


### A. Analisis Komparasi pada Konfigurasi 4 Worker
| Metrik | Server | N | Mean | Median | Std. Deviasi | Shapiro-Wilk (p) | Distribusi |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Throughput (RPS)** | FrankenPHP | 10 | 120.54 | 119.44 | 8.91 | 0.0016 | Tidak Normal |
| **Throughput (RPS)** | RoadRunner | 10 | 144.12 | 140.84 | 12.13 | 0.0000 | Tidak Normal |
| **Rata-rata Latensi (ms)** | FrankenPHP | 10 | 5711.72 | 5739.88 | 471.04 | 0.0051 | Tidak Normal |
| **Rata-rata Latensi (ms)** | RoadRunner | 10 | 4609.72 | 4713.49 | 398.73 | 0.0001 | Tidak Normal |
| **P90 Latensi (ms)** | FrankenPHP | 10 | 7883.65 | 7651.88 | 1213.96 | 0.0004 | Tidak Normal |
| **P90 Latensi (ms)** | RoadRunner | 10 | 6145.43 | 6273.43 | 539.34 | 0.0005 | Tidak Normal |
| **P95 Latensi (ms)** | FrankenPHP | 10 | 8295.89 | 7875.51 | 1766.16 | 0.0001 | Tidak Normal |
| **P95 Latensi (ms)** | RoadRunner | 10 | 6326.28 | 6428.44 | 556.86 | 0.0008 | Tidak Normal |
| **P99 Latensi (ms)** | FrankenPHP | 10 | 8835.40 | 8314.58 | 2240.06 | 0.0000 | Tidak Normal |
| **P99 Latensi (ms)** | RoadRunner | 10 | 6661.95 | 6804.94 | 546.08 | 0.0009 | Tidak Normal |
| **Rata-rata Penggunaan CPU (%)** | FrankenPHP | 10 | 176.78 | 177.04 | 2.57 | 0.0202 | Tidak Normal |
| **Rata-rata Penggunaan CPU (%)** | RoadRunner | 10 | 163.47 | 164.97 | 7.77 | 0.0001 | Tidak Normal |
| **Rata-rata Penggunaan Memori (MB)** | FrankenPHP | 10 | 87.43 | 87.05 | 1.60 | 0.1584 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | RoadRunner | 10 | 112.32 | 112.38 | 0.67 | 0.9208 | Normal |



#### Hasil Uji Hipotesis Performa (FrankenPHP vs RoadRunner - 4 Worker)
| Metrik | Metode Uji | Nilai Uji | p-value | Signifikan? | Kesimpulan & Selisih |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Throughput (RPS)** | Mann-Whitney U | U = 7.00 | 0.00131 | **Ya (p < 0.05)** | **RoadRunner unggul (+19.6%)** |
| **Rata-rata Latensi (ms)** | Mann-Whitney U | U = 93.00 | 0.00131 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-19.3%)** |
| **P90 Latensi (ms)** | Mann-Whitney U | U = 94.00 | 0.00101 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-22.0%)** |
| **P95 Latensi (ms)** | Mann-Whitney U | U = 94.00 | 0.00101 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-23.7%)** |
| **P99 Latensi (ms)** | Mann-Whitney U | U = 93.00 | 0.00131 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-24.6%)** |
| **Rata-rata Penggunaan CPU (%)** | Mann-Whitney U | U = 100.00 | 0.00018 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-7.5%)** |
| **Rata-rata Penggunaan Memori (MB)** | Welch T-Test | t = -45.3380 | < 0.00001 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-22.2%)** |


### A. Analisis Komparasi pada Konfigurasi 8 Worker
| Metrik | Server | N | Mean | Median | Std. Deviasi | Shapiro-Wilk (p) | Distribusi |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Throughput (RPS)** | FrankenPHP | 10 | 161.17 | 160.87 | 4.85 | 0.6686 | Normal |
| **Throughput (RPS)** | RoadRunner | 10 | 200.00 | 200.24 | 5.32 | 0.8170 | Normal |
| **Rata-rata Latensi (ms)** | FrankenPHP | 10 | 3990.57 | 3994.11 | 152.72 | 0.6007 | Normal |
| **Rata-rata Latensi (ms)** | RoadRunner | 10 | 3014.93 | 3007.89 | 106.34 | 0.8640 | Normal |
| **P90 Latensi (ms)** | FrankenPHP | 10 | 5625.80 | 5693.05 | 212.43 | 0.5780 | Normal |
| **P90 Latensi (ms)** | RoadRunner | 10 | 4310.88 | 4326.52 | 149.48 | 0.9833 | Normal |
| **P95 Latensi (ms)** | FrankenPHP | 10 | 5883.76 | 5882.61 | 263.53 | 0.8663 | Normal |
| **P95 Latensi (ms)** | RoadRunner | 10 | 4516.12 | 4506.90 | 177.83 | 0.4592 | Normal |
| **P99 Latensi (ms)** | FrankenPHP | 10 | 6348.27 | 6340.82 | 273.37 | 0.5367 | Normal |
| **P99 Latensi (ms)** | RoadRunner | 10 | 4905.95 | 4814.66 | 316.57 | 0.2792 | Normal |
| **Rata-rata Penggunaan CPU (%)** | FrankenPHP | 10 | 187.23 | 187.03 | 1.60 | 0.5399 | Normal |
| **Rata-rata Penggunaan CPU (%)** | RoadRunner | 10 | 184.27 | 184.56 | 2.10 | 0.5068 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | FrankenPHP | 10 | 95.25 | 94.58 | 2.11 | 0.1253 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | RoadRunner | 10 | 159.44 | 159.39 | 0.41 | 0.7890 | Normal |



#### Hasil Uji Hipotesis Performa (FrankenPHP vs RoadRunner - 8 Worker)
| Metrik | Metode Uji | Nilai Uji | p-value | Signifikan? | Kesimpulan & Selisih |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Throughput (RPS)** | Welch T-Test | t = -17.0645 | < 0.00001 | **Ya (p < 0.05)** | **RoadRunner unggul (+24.1%)** |
| **Rata-rata Latensi (ms)** | Welch T-Test | t = 16.5786 | < 0.00001 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-24.4%)** |
| **P90 Latensi (ms)** | Welch T-Test | t = 16.0081 | < 0.00001 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-23.4%)** |
| **P95 Latensi (ms)** | Welch T-Test | t = 13.6037 | < 0.00001 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-23.2%)** |
| **P99 Latensi (ms)** | Welch T-Test | t = 10.9045 | < 0.00001 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-22.7%)** |
| **Rata-rata Penggunaan CPU (%)** | Welch T-Test | t = 3.5446 | 0.00253 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-1.6%)** |
| **Rata-rata Penggunaan Memori (MB)** | Welch T-Test | t = -94.3351 | < 0.00001 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-40.3%)** |


### B. Analisis Pengaruh Skalabilitas Worker terhadap Metrik (STEADY-1000)
Uji signifikansi apakah variasi jumlah worker (2 vs 4 vs 8) menghasilkan perubahan performa yang signifikan secara statistik per masing-masing server:

| Server | Metrik | Uji Skalabilitas | Nilai Uji | p-value | Apakah Worker Berpengaruh Signifikan? |
| :--- | :--- | :--- | :---: | :---: | :---: |
| Frankenphp | Throughput (RPS) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Frankenphp | Rata-rata Latensi (ms) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Frankenphp | P90 Latensi (ms) | Kruskal-Wallis | H = 23.48 | < 0.00001 | **Ya (p < 0.05)** |
| Frankenphp | P95 Latensi (ms) | Kruskal-Wallis | H = 23.48 | < 0.00001 | **Ya (p < 0.05)** |
| Frankenphp | P99 Latensi (ms) | Kruskal-Wallis | H = 23.20 | < 0.00001 | **Ya (p < 0.05)** |
| Frankenphp | Rata-rata Penggunaan CPU (%) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Frankenphp | Rata-rata Penggunaan Memori (MB) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Roadrunner | Throughput (RPS) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Roadrunner | Rata-rata Latensi (ms) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Roadrunner | P90 Latensi (ms) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Roadrunner | P95 Latensi (ms) | Kruskal-Wallis | H = 25.55 | < 0.00001 | **Ya (p < 0.05)** |
| Roadrunner | P99 Latensi (ms) | Kruskal-Wallis | H = 25.30 | < 0.00001 | **Ya (p < 0.05)** |
| Roadrunner | Rata-rata Penggunaan CPU (%) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Roadrunner | Rata-rata Penggunaan Memori (MB) | Kruskal-Wallis | H = 25.82 | < 0.00001 | **Ya (p < 0.05)** |



## Skenario Uji: STEADY-500
---
### A. Analisis Komparasi pada Konfigurasi 2 Worker
| Metrik | Server | N | Mean | Median | Std. Deviasi | Shapiro-Wilk (p) | Distribusi |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Throughput (RPS)** | FrankenPHP | 10 | 90.59 | 90.61 | 1.22 | 0.9402 | Normal |
| **Throughput (RPS)** | RoadRunner | 10 | 96.98 | 96.97 | 0.47 | 0.1493 | Normal |
| **Rata-rata Latensi (ms)** | FrankenPHP | 10 | 3433.77 | 3434.76 | 59.58 | 0.9132 | Normal |
| **Rata-rata Latensi (ms)** | RoadRunner | 10 | 3136.42 | 3134.18 | 20.16 | 0.3030 | Normal |
| **P90 Latensi (ms)** | FrankenPHP | 10 | 4574.50 | 4580.21 | 62.10 | 0.5407 | Normal |
| **P90 Latensi (ms)** | RoadRunner | 10 | 4075.74 | 4081.78 | 24.40 | 0.0141 | Tidak Normal |
| **P95 Latensi (ms)** | FrankenPHP | 10 | 4686.35 | 4682.38 | 64.84 | 0.9780 | Normal |
| **P95 Latensi (ms)** | RoadRunner | 10 | 4140.74 | 4142.55 | 30.64 | 0.2978 | Normal |
| **P99 Latensi (ms)** | FrankenPHP | 10 | 5122.71 | 4886.32 | 523.44 | 0.0002 | Tidak Normal |
| **P99 Latensi (ms)** | RoadRunner | 10 | 4339.12 | 4247.00 | 222.54 | 0.0004 | Tidak Normal |
| **Rata-rata Penggunaan CPU (%)** | FrankenPHP | 10 | 85.13 | 84.43 | 2.22 | 0.4184 | Normal |
| **Rata-rata Penggunaan CPU (%)** | RoadRunner | 10 | 66.81 | 66.39 | 1.53 | 0.7434 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | FrankenPHP | 10 | 55.50 | 55.35 | 1.07 | 0.1512 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | RoadRunner | 10 | 62.41 | 62.37 | 0.16 | 0.6849 | Normal |



#### Hasil Uji Hipotesis Performa (FrankenPHP vs RoadRunner - 2 Worker)
| Metrik | Metode Uji | Nilai Uji | p-value | Signifikan? | Kesimpulan & Selisih |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Throughput (RPS)** | Welch T-Test | t = -15.3920 | < 0.00001 | **Ya (p < 0.05)** | **RoadRunner unggul (+7.1%)** |
| **Rata-rata Latensi (ms)** | Welch T-Test | t = 14.9502 | < 0.00001 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-8.7%)** |
| **P90 Latensi (ms)** | Mann-Whitney U | U = 100.00 | 0.00018 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-10.9%)** |
| **P95 Latensi (ms)** | Welch T-Test | t = 24.0567 | < 0.00001 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-11.6%)** |
| **P99 Latensi (ms)** | Mann-Whitney U | U = 97.00 | 0.00044 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-15.3%)** |
| **Rata-rata Penggunaan CPU (%)** | Welch T-Test | t = 21.5159 | < 0.00001 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-21.5%)** |
| **Rata-rata Penggunaan Memori (MB)** | Welch T-Test | t = -20.2923 | < 0.00001 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-11.1%)** |


### A. Analisis Komparasi pada Konfigurasi 4 Worker
| Metrik | Server | N | Mean | Median | Std. Deviasi | Shapiro-Wilk (p) | Distribusi |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Throughput (RPS)** | FrankenPHP | 10 | 139.19 | 140.12 | 5.34 | 0.0589 | Normal |
| **Throughput (RPS)** | RoadRunner | 10 | 161.51 | 162.89 | 6.50 | 0.5930 | Normal |
| **Rata-rata Latensi (ms)** | FrankenPHP | 10 | 1880.42 | 1857.09 | 116.07 | 0.0303 | Tidak Normal |
| **Rata-rata Latensi (ms)** | RoadRunner | 10 | 1481.98 | 1457.38 | 102.35 | 0.5243 | Normal |
| **P90 Latensi (ms)** | FrankenPHP | 10 | 2781.88 | 2734.37 | 165.40 | 0.0349 | Tidak Normal |
| **P90 Latensi (ms)** | RoadRunner | 10 | 2161.49 | 2081.86 | 232.50 | 0.0428 | Tidak Normal |
| **P95 Latensi (ms)** | FrankenPHP | 10 | 2938.50 | 2901.95 | 193.86 | 0.2366 | Normal |
| **P95 Latensi (ms)** | RoadRunner | 10 | 2318.00 | 2185.38 | 371.62 | 0.0024 | Tidak Normal |
| **P99 Latensi (ms)** | FrankenPHP | 10 | 3398.59 | 3303.24 | 417.66 | 0.6498 | Normal |
| **P99 Latensi (ms)** | RoadRunner | 10 | 2698.88 | 2505.65 | 731.34 | 0.0000 | Tidak Normal |
| **Rata-rata Penggunaan CPU (%)** | FrankenPHP | 10 | 158.64 | 159.10 | 3.22 | 0.8889 | Normal |
| **Rata-rata Penggunaan CPU (%)** | RoadRunner | 10 | 138.95 | 138.77 | 5.77 | 0.4588 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | FrankenPHP | 10 | 59.85 | 60.73 | 3.44 | 0.1746 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | RoadRunner | 10 | 85.79 | 85.81 | 0.65 | 0.8629 | Normal |



#### Hasil Uji Hipotesis Performa (FrankenPHP vs RoadRunner - 4 Worker)
| Metrik | Metode Uji | Nilai Uji | p-value | Signifikan? | Kesimpulan & Selisih |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Throughput (RPS)** | Welch T-Test | t = -8.3875 | < 0.00001 | **Ya (p < 0.05)** | **RoadRunner unggul (+16.0%)** |
| **Rata-rata Latensi (ms)** | Mann-Whitney U | U = 100.00 | 0.00018 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-21.2%)** |
| **P90 Latensi (ms)** | Mann-Whitney U | U = 96.00 | 0.00058 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-22.3%)** |
| **P95 Latensi (ms)** | Mann-Whitney U | U = 91.00 | 0.00220 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-21.1%)** |
| **P99 Latensi (ms)** | Mann-Whitney U | U = 90.00 | 0.00283 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-20.6%)** |
| **Rata-rata Penggunaan CPU (%)** | Welch T-Test | t = 9.4281 | < 0.00001 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-12.4%)** |
| **Rata-rata Penggunaan Memori (MB)** | Welch T-Test | t = -23.4298 | < 0.00001 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-30.2%)** |


### A. Analisis Komparasi pada Konfigurasi 8 Worker
| Metrik | Server | N | Mean | Median | Std. Deviasi | Shapiro-Wilk (p) | Distribusi |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Throughput (RPS)** | FrankenPHP | 10 | 135.30 | 134.72 | 5.63 | 0.6766 | Normal |
| **Throughput (RPS)** | RoadRunner | 10 | 163.36 | 164.40 | 7.37 | 0.9910 | Normal |
| **Rata-rata Latensi (ms)** | FrankenPHP | 10 | 1964.11 | 1972.14 | 124.66 | 0.5839 | Normal |
| **Rata-rata Latensi (ms)** | RoadRunner | 10 | 1453.99 | 1435.15 | 112.86 | 0.9614 | Normal |
| **P90 Latensi (ms)** | FrankenPHP | 10 | 2975.88 | 2934.97 | 181.89 | 0.7697 | Normal |
| **P90 Latensi (ms)** | RoadRunner | 10 | 2265.82 | 2218.73 | 171.83 | 0.8319 | Normal |
| **P95 Latensi (ms)** | FrankenPHP | 10 | 3177.55 | 3173.48 | 192.67 | 0.9819 | Normal |
| **P95 Latensi (ms)** | RoadRunner | 10 | 2435.29 | 2397.12 | 179.63 | 0.8352 | Normal |
| **P99 Latensi (ms)** | FrankenPHP | 10 | 3609.93 | 3660.45 | 263.63 | 0.3626 | Normal |
| **P99 Latensi (ms)** | RoadRunner | 10 | 2780.18 | 2718.62 | 233.69 | 0.2614 | Normal |
| **Rata-rata Penggunaan CPU (%)** | FrankenPHP | 10 | 178.61 | 178.20 | 2.42 | 0.5426 | Normal |
| **Rata-rata Penggunaan CPU (%)** | RoadRunner | 10 | 176.45 | 176.34 | 1.55 | 0.6267 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | FrankenPHP | 10 | 67.06 | 67.36 | 2.40 | 0.2630 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | RoadRunner | 10 | 133.59 | 133.72 | 0.57 | 0.2616 | Normal |



#### Hasil Uji Hipotesis Performa (FrankenPHP vs RoadRunner - 8 Worker)
| Metrik | Metode Uji | Nilai Uji | p-value | Signifikan? | Kesimpulan & Selisih |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Throughput (RPS)** | Welch T-Test | t = -9.5661 | < 0.00001 | **Ya (p < 0.05)** | **RoadRunner unggul (+20.7%)** |
| **Rata-rata Latensi (ms)** | Welch T-Test | t = 9.5927 | < 0.00001 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-26.0%)** |
| **P90 Latensi (ms)** | Welch T-Test | t = 8.9737 | < 0.00001 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-23.9%)** |
| **P95 Latensi (ms)** | Welch T-Test | t = 8.9107 | < 0.00001 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-23.4%)** |
| **P99 Latensi (ms)** | Welch T-Test | t = 7.4480 | < 0.00001 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-23.0%)** |
| **Rata-rata Penggunaan CPU (%)** | Welch T-Test | t = 2.3830 | 0.03054 | **Ya (p < 0.05)** | **RoadRunner lebih hemat (-1.2%)** |
| **Rata-rata Penggunaan Memori (MB)** | Welch T-Test | t = -85.2805 | < 0.00001 | **Ya (p < 0.05)** | **FrankenPHP lebih hemat (-49.8%)** |


### B. Analisis Pengaruh Skalabilitas Worker terhadap Metrik (STEADY-500)
Uji signifikansi apakah variasi jumlah worker (2 vs 4 vs 8) menghasilkan perubahan performa yang signifikan secara statistik per masing-masing server:

| Server | Metrik | Uji Skalabilitas | Nilai Uji | p-value | Apakah Worker Berpengaruh Signifikan? |
| :--- | :--- | :--- | :---: | :---: | :---: |
| Frankenphp | Throughput (RPS) | Kruskal-Wallis | H = 20.84 | 0.00003 | **Ya (p < 0.05)** |
| Frankenphp | Rata-rata Latensi (ms) | Kruskal-Wallis | H = 20.84 | 0.00003 | **Ya (p < 0.05)** |
| Frankenphp | P90 Latensi (ms) | Kruskal-Wallis | H = 21.68 | 0.00002 | **Ya (p < 0.05)** |
| Frankenphp | P95 Latensi (ms) | Kruskal-Wallis | H = 22.17 | 0.00002 | **Ya (p < 0.05)** |
| Frankenphp | P99 Latensi (ms) | Kruskal-Wallis | H = 20.02 | 0.00005 | **Ya (p < 0.05)** |
| Frankenphp | Rata-rata Penggunaan CPU (%) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Frankenphp | Rata-rata Penggunaan Memori (MB) | Kruskal-Wallis | H = 22.73 | 0.00001 | **Ya (p < 0.05)** |
| Roadrunner | Throughput (RPS) | Kruskal-Wallis | H = 19.53 | 0.00006 | **Ya (p < 0.05)** |
| Roadrunner | Rata-rata Latensi (ms) | Kruskal-Wallis | H = 19.52 | 0.00006 | **Ya (p < 0.05)** |
| Roadrunner | P90 Latensi (ms) | Kruskal-Wallis | H = 20.29 | 0.00004 | **Ya (p < 0.05)** |
| Roadrunner | P95 Latensi (ms) | Kruskal-Wallis | H = 21.10 | 0.00003 | **Ya (p < 0.05)** |
| Roadrunner | P99 Latensi (ms) | Kruskal-Wallis | H = 17.11 | 0.00019 | **Ya (p < 0.05)** |
| Roadrunner | Rata-rata Penggunaan CPU (%) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |
| Roadrunner | Rata-rata Penggunaan Memori (MB) | Kruskal-Wallis | H = 25.81 | < 0.00001 | **Ya (p < 0.05)** |


