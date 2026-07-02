# LAPORAN ANALISIS STATISTIK PENELITIAN BENCHMARK
Laporan ini berisi ringkasan statistik deskriptif, uji normalitas Shapiro-Wilk, dan uji komparatif hipotesis (T-Test / Mann-Whitney U) untuk naskah Bab IV Skripsi.

## Skenario Uji: BURST
---
### 1. Statistik Deskriptif & Uji Normalitas (Shapiro-Wilk)
| Metrik | Server | N | Mean (Rata-rata) | Median | Std. Deviasi | Shapiro-Wilk (p-value) | Kesimpulan Distribusi |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Throughput (RPS)** | FrankenPHP | 10 | 271.23 | 276.84 | 9.92 | 0.0232 | Tidak Normal |
| **Throughput (RPS)** | Roadrunner | 10 | 263.44 | 265.35 | 5.80 | 0.1018 | Normal |
| **Rata-rata Latensi (ms)** | FrankenPHP | 10 | 2240.38 | 2171.93 | 120.12 | 0.0226 | Tidak Normal |
| **Rata-rata Latensi (ms)** | Roadrunner | 10 | 2335.64 | 2312.74 | 71.40 | 0.0774 | Normal |
| **P90 Latensi (ms)** | FrankenPHP | 10 | 2623.41 | 2507.38 | 188.61 | 0.0105 | Tidak Normal |
| **P90 Latensi (ms)** | Roadrunner | 10 | 2726.41 | 2673.07 | 120.52 | 0.0400 | Tidak Normal |
| **P95 Latensi (ms)** | FrankenPHP | 10 | 2677.70 | 2575.34 | 208.64 | 0.0542 | Normal |
| **P95 Latensi (ms)** | Roadrunner | 10 | 2763.53 | 2694.17 | 149.07 | 0.0458 | Tidak Normal |
| **P99 Latensi (ms)** | FrankenPHP | 10 | 2955.55 | 2873.55 | 436.63 | 0.0097 | Tidak Normal |
| **P99 Latensi (ms)** | Roadrunner | 10 | 3009.98 | 2828.43 | 495.44 | 0.0039 | Tidak Normal |
| **Rata-rata Penggunaan CPU (%)** | FrankenPHP | 10 | 76.81 | 67.59 | 14.69 | 0.0205 | Tidak Normal |
| **Rata-rata Penggunaan CPU (%)** | Roadrunner | 10 | 64.72 | 62.49 | 7.57 | 0.1070 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | FrankenPHP | 10 | 94.12 | 93.23 | 4.65 | 0.7648 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | Roadrunner | 10 | 109.72 | 109.84 | 0.30 | 0.0064 | Tidak Normal |


### 2. Uji Hipotesis (Analisis Komparatif Performa)
| Metrik | Metode Uji Statistik | Nilai Uji | p-value (Sig. 2-tailed) | Perbedaan Signifikan? | Interpretasi / Rekomendasi |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Throughput (RPS)** | Mann-Whitney U Test | U = 74.00 | 0.07566 | **Tidak (p >= 0.05)** | Performa seimbang (tidak berbeda nyata) |
| **Rata-rata Latensi (ms)** | Mann-Whitney U Test | U = 27.00 | 0.08897 | **Tidak (p >= 0.05)** | Performa seimbang (tidak berbeda nyata) |
| **P90 Latensi (ms)** | Mann-Whitney U Test | U = 30.00 | 0.14047 | **Tidak (p >= 0.05)** | Performa seimbang (tidak berbeda nyata) |
| **P95 Latensi (ms)** | Mann-Whitney U Test | U = 30.00 | 0.14047 | **Tidak (p >= 0.05)** | Performa seimbang (tidak berbeda nyata) |
| **P99 Latensi (ms)** | Mann-Whitney U Test | U = 48.00 | 0.90972 | **Tidak (p >= 0.05)** | Performa seimbang (tidak berbeda nyata) |
| **Rata-rata Penggunaan CPU (%)** | Mann-Whitney U Test | U = 77.00 | 0.04515 | **Ya (p < 0.05)** | **Roadrunner lebih efisien** (Lebih hemat 15.7%) |
| **Rata-rata Penggunaan Memori (MB)** | Mann-Whitney U Test | U = 0.00 | 0.00018 | **Ya (p < 0.05)** | **FrankenPHP lebih efisien** (Lebih hemat 14.2%) |



## Skenario Uji: STEADY-100
---
### 1. Statistik Deskriptif & Uji Normalitas (Shapiro-Wilk)
| Metrik | Server | N | Mean (Rata-rata) | Median | Std. Deviasi | Shapiro-Wilk (p-value) | Kesimpulan Distribusi |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Throughput (RPS)** | FrankenPHP | 10 | 71.25 | 71.28 | 2.19 | 0.1451 | Normal |
| **Throughput (RPS)** | Roadrunner | 10 | 75.61 | 75.38 | 0.94 | 0.0090 | Tidak Normal |
| **Rata-rata Latensi (ms)** | FrankenPHP | 10 | 121.96 | 121.42 | 33.16 | 0.2355 | Normal |
| **Rata-rata Latensi (ms)** | Roadrunner | 10 | 57.15 | 60.11 | 12.79 | 0.0085 | Tidak Normal |
| **P90 Latensi (ms)** | FrankenPHP | 10 | 319.38 | 331.82 | 89.78 | 0.0070 | Tidak Normal |
| **P90 Latensi (ms)** | Roadrunner | 10 | 155.70 | 166.63 | 44.00 | 0.0369 | Tidak Normal |
| **P95 Latensi (ms)** | FrankenPHP | 10 | 443.21 | 456.68 | 119.59 | 0.0215 | Tidak Normal |
| **P95 Latensi (ms)** | Roadrunner | 10 | 242.63 | 265.93 | 69.08 | 0.0011 | Tidak Normal |
| **P99 Latensi (ms)** | FrankenPHP | 10 | 763.50 | 728.83 | 230.23 | 0.5164 | Normal |
| **P99 Latensi (ms)** | Roadrunner | 10 | 413.53 | 448.64 | 108.82 | 0.0001 | Tidak Normal |
| **Rata-rata Penggunaan CPU (%)** | FrankenPHP | 10 | 104.19 | 107.00 | 10.81 | 0.0000 | Tidak Normal |
| **Rata-rata Penggunaan CPU (%)** | Roadrunner | 10 | 88.37 | 91.81 | 11.76 | 0.0008 | Tidak Normal |
| **Rata-rata Penggunaan Memori (MB)** | FrankenPHP | 10 | 36.41 | 36.49 | 1.18 | 0.5877 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | Roadrunner | 10 | 67.12 | 66.78 | 0.91 | 0.0001 | Tidak Normal |


### 2. Uji Hipotesis (Analisis Komparatif Performa)
| Metrik | Metode Uji Statistik | Nilai Uji | p-value (Sig. 2-tailed) | Perbedaan Signifikan? | Interpretasi / Rekomendasi |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Throughput (RPS)** | Mann-Whitney U Test | U = 9.00 | 0.00220 | **Ya (p < 0.05)** | **Roadrunner lebih unggul** (Lebih tinggi 6.1%) |
| **Rata-rata Latensi (ms)** | Mann-Whitney U Test | U = 91.00 | 0.00220 | **Ya (p < 0.05)** | **Roadrunner lebih efisien** (Lebih hemat 53.1%) |
| **P90 Latensi (ms)** | Mann-Whitney U Test | U = 91.00 | 0.00220 | **Ya (p < 0.05)** | **Roadrunner lebih efisien** (Lebih hemat 51.2%) |
| **P95 Latensi (ms)** | Mann-Whitney U Test | U = 91.00 | 0.00220 | **Ya (p < 0.05)** | **Roadrunner lebih efisien** (Lebih hemat 45.3%) |
| **P99 Latensi (ms)** | Mann-Whitney U Test | U = 91.00 | 0.00220 | **Ya (p < 0.05)** | **Roadrunner lebih efisien** (Lebih hemat 45.8%) |
| **Rata-rata Penggunaan CPU (%)** | Mann-Whitney U Test | U = 91.00 | 0.00220 | **Ya (p < 0.05)** | **Roadrunner lebih efisien** (Lebih hemat 15.2%) |
| **Rata-rata Penggunaan Memori (MB)** | Mann-Whitney U Test | U = 0.00 | 0.00018 | **Ya (p < 0.05)** | **FrankenPHP lebih efisien** (Lebih hemat 45.8%) |



## Skenario Uji: STEADY-1000
---
### 1. Statistik Deskriptif & Uji Normalitas (Shapiro-Wilk)
| Metrik | Server | N | Mean (Rata-rata) | Median | Std. Deviasi | Shapiro-Wilk (p-value) | Kesimpulan Distribusi |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Throughput (RPS)** | FrankenPHP | 10 | 120.54 | 119.44 | 8.91 | 0.0016 | Tidak Normal |
| **Throughput (RPS)** | Roadrunner | 10 | 144.12 | 140.84 | 12.13 | 0.0000 | Tidak Normal |
| **Rata-rata Latensi (ms)** | FrankenPHP | 10 | 5711.72 | 5739.88 | 471.04 | 0.0051 | Tidak Normal |
| **Rata-rata Latensi (ms)** | Roadrunner | 10 | 4609.72 | 4713.49 | 398.73 | 0.0001 | Tidak Normal |
| **P90 Latensi (ms)** | FrankenPHP | 10 | 7883.65 | 7651.88 | 1213.96 | 0.0004 | Tidak Normal |
| **P90 Latensi (ms)** | Roadrunner | 10 | 6145.43 | 6273.43 | 539.34 | 0.0005 | Tidak Normal |
| **P95 Latensi (ms)** | FrankenPHP | 10 | 8295.89 | 7875.51 | 1766.16 | 0.0001 | Tidak Normal |
| **P95 Latensi (ms)** | Roadrunner | 10 | 6326.28 | 6428.44 | 556.86 | 0.0008 | Tidak Normal |
| **P99 Latensi (ms)** | FrankenPHP | 10 | 8835.40 | 8314.58 | 2240.06 | 0.0000 | Tidak Normal |
| **P99 Latensi (ms)** | Roadrunner | 10 | 6661.95 | 6804.94 | 546.08 | 0.0009 | Tidak Normal |
| **Rata-rata Penggunaan CPU (%)** | FrankenPHP | 10 | 176.78 | 177.04 | 2.57 | 0.0202 | Tidak Normal |
| **Rata-rata Penggunaan CPU (%)** | Roadrunner | 10 | 163.47 | 164.97 | 7.77 | 0.0001 | Tidak Normal |
| **Rata-rata Penggunaan Memori (MB)** | FrankenPHP | 10 | 87.43 | 87.05 | 1.60 | 0.1584 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | Roadrunner | 10 | 112.32 | 112.38 | 0.67 | 0.9208 | Normal |


### 2. Uji Hipotesis (Analisis Komparatif Performa)
| Metrik | Metode Uji Statistik | Nilai Uji | p-value (Sig. 2-tailed) | Perbedaan Signifikan? | Interpretasi / Rekomendasi |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Throughput (RPS)** | Mann-Whitney U Test | U = 7.00 | 0.00131 | **Ya (p < 0.05)** | **Roadrunner lebih unggul** (Lebih tinggi 19.6%) |
| **Rata-rata Latensi (ms)** | Mann-Whitney U Test | U = 93.00 | 0.00131 | **Ya (p < 0.05)** | **Roadrunner lebih efisien** (Lebih hemat 19.3%) |
| **P90 Latensi (ms)** | Mann-Whitney U Test | U = 94.00 | 0.00101 | **Ya (p < 0.05)** | **Roadrunner lebih efisien** (Lebih hemat 22.0%) |
| **P95 Latensi (ms)** | Mann-Whitney U Test | U = 94.00 | 0.00101 | **Ya (p < 0.05)** | **Roadrunner lebih efisien** (Lebih hemat 23.7%) |
| **P99 Latensi (ms)** | Mann-Whitney U Test | U = 93.00 | 0.00131 | **Ya (p < 0.05)** | **Roadrunner lebih efisien** (Lebih hemat 24.6%) |
| **Rata-rata Penggunaan CPU (%)** | Mann-Whitney U Test | U = 100.00 | 0.00018 | **Ya (p < 0.05)** | **Roadrunner lebih efisien** (Lebih hemat 7.5%) |
| **Rata-rata Penggunaan Memori (MB)** | Independent Welch T-Test | t = -45.3380 | < 0.00001 | **Ya (p < 0.05)** | **FrankenPHP lebih efisien** (Lebih hemat 22.2%) |



## Skenario Uji: STEADY-500
---
### 1. Statistik Deskriptif & Uji Normalitas (Shapiro-Wilk)
| Metrik | Server | N | Mean (Rata-rata) | Median | Std. Deviasi | Shapiro-Wilk (p-value) | Kesimpulan Distribusi |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Throughput (RPS)** | FrankenPHP | 10 | 139.19 | 140.12 | 5.34 | 0.0589 | Normal |
| **Throughput (RPS)** | Roadrunner | 10 | 161.51 | 162.89 | 6.50 | 0.5930 | Normal |
| **Rata-rata Latensi (ms)** | FrankenPHP | 10 | 1880.42 | 1857.09 | 116.07 | 0.0303 | Tidak Normal |
| **Rata-rata Latensi (ms)** | Roadrunner | 10 | 1481.98 | 1457.38 | 102.35 | 0.5243 | Normal |
| **P90 Latensi (ms)** | FrankenPHP | 10 | 2781.88 | 2734.37 | 165.40 | 0.0349 | Tidak Normal |
| **P90 Latensi (ms)** | Roadrunner | 10 | 2161.49 | 2081.86 | 232.50 | 0.0428 | Tidak Normal |
| **P95 Latensi (ms)** | FrankenPHP | 10 | 2938.50 | 2901.95 | 193.86 | 0.2366 | Normal |
| **P95 Latensi (ms)** | Roadrunner | 10 | 2318.00 | 2185.38 | 371.62 | 0.0024 | Tidak Normal |
| **P99 Latensi (ms)** | FrankenPHP | 10 | 3398.59 | 3303.24 | 417.66 | 0.6498 | Normal |
| **P99 Latensi (ms)** | Roadrunner | 10 | 2698.88 | 2505.65 | 731.34 | 0.0000 | Tidak Normal |
| **Rata-rata Penggunaan CPU (%)** | FrankenPHP | 10 | 158.64 | 159.10 | 3.22 | 0.8889 | Normal |
| **Rata-rata Penggunaan CPU (%)** | Roadrunner | 10 | 138.95 | 138.77 | 5.77 | 0.4588 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | FrankenPHP | 10 | 59.85 | 60.73 | 3.44 | 0.1746 | Normal |
| **Rata-rata Penggunaan Memori (MB)** | Roadrunner | 10 | 85.79 | 85.81 | 0.65 | 0.8629 | Normal |


### 2. Uji Hipotesis (Analisis Komparatif Performa)
| Metrik | Metode Uji Statistik | Nilai Uji | p-value (Sig. 2-tailed) | Perbedaan Signifikan? | Interpretasi / Rekomendasi |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Throughput (RPS)** | Independent Welch T-Test | t = -8.3875 | < 0.00001 | **Ya (p < 0.05)** | **Roadrunner lebih unggul** (Lebih tinggi 16.0%) |
| **Rata-rata Latensi (ms)** | Mann-Whitney U Test | U = 100.00 | 0.00018 | **Ya (p < 0.05)** | **Roadrunner lebih efisien** (Lebih hemat 21.2%) |
| **P90 Latensi (ms)** | Mann-Whitney U Test | U = 96.00 | 0.00058 | **Ya (p < 0.05)** | **Roadrunner lebih efisien** (Lebih hemat 22.3%) |
| **P95 Latensi (ms)** | Mann-Whitney U Test | U = 91.00 | 0.00220 | **Ya (p < 0.05)** | **Roadrunner lebih efisien** (Lebih hemat 21.1%) |
| **P99 Latensi (ms)** | Mann-Whitney U Test | U = 90.00 | 0.00283 | **Ya (p < 0.05)** | **Roadrunner lebih efisien** (Lebih hemat 20.6%) |
| **Rata-rata Penggunaan CPU (%)** | Independent Welch T-Test | t = 9.4281 | < 0.00001 | **Ya (p < 0.05)** | **Roadrunner lebih efisien** (Lebih hemat 12.4%) |
| **Rata-rata Penggunaan Memori (MB)** | Independent Welch T-Test | t = -23.4298 | < 0.00001 | **Ya (p < 0.05)** | **FrankenPHP lebih efisien** (Lebih hemat 30.2%) |


