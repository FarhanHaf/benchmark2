import os
import csv
import math

try:
    import pandas as pd
    import numpy as np
    from scipy import stats
except ImportError:
    print("\n[PERINGATAN] Dependensi Python diperlukan untuk menjalankan analisis statistik.")
    print("Silakan install dependensi terlebih dahulu dengan menjalankan perintah berikut di terminal Anda:")
    print(">>> pip install pandas numpy scipy\n")
    exit(1)

INPUT_FILE = "./data/aggregated_results.csv"
REPORT_FILE = "./data/laporan_statistik.md"

def main():
    if not os.path.exists(INPUT_FILE):
        print(f"Error: Berkas {INPUT_FILE} tidak ditemukan. Silakan jalankan scripts/aggregate.py terlebih dahulu.")
        return

    # Load data
    df = pd.read_csv(INPUT_FILE)
    scenarios = df['scenario'].unique()
    
    metrics = [
        ("throughput_rps", "Throughput (RPS)", True), # True = higher is better
        ("latency_avg_ms", "Rata-rata Latensi (ms)", False), # False = lower is better
        ("latency_p90_ms", "P90 Latensi (ms)", False),
        ("latency_p95_ms", "P95 Latensi (ms)", False),
        ("latency_p99_ms", "P99 Latensi (ms)", False),
        ("cpu_avg_pct", "Rata-rata Penggunaan CPU (%)", False),
        ("mem_avg_mb", "Rata-rata Penggunaan Memori (MB)", False)
    ]

    report_content = []
    report_content.append("# LAPORAN ANALISIS STATISTIK PENELITIAN BENCHMARK")
    report_content.append("Laporan ini berisi ringkasan statistik deskriptif, uji normalitas Shapiro-Wilk, dan uji komparatif hipotesis (T-Test / Mann-Whitney U) untuk naskah Bab IV Skripsi.\n")

    print("\n========================================================")
    print("   MEMULAI ANALISIS STATISTIK GABUNGAN BENCHMARK")
    print("========================================================\n")

    for scenario in scenarios:
        report_content.append(f"## Skenario Uji: {scenario.upper()}")
        report_content.append("---")
        
        df_scen = df[df['scenario'] == scenario]
        df_franken = df_scen[df_scen['server'] == 'frankenphp']
        df_rr = df_scen[df_scen['server'] == 'roadrunner']
        
        # --- TABEL 1: STATISTIK DESKRIPTIF & NORMALITAS ---
        report_content.append("### 1. Statistik Deskriptif & Uji Normalitas (Shapiro-Wilk)")
        table_desc = []
        table_desc.append("| Metrik | Server | N | Mean (Rata-rata) | Median | Std. Deviasi | Shapiro-Wilk (p-value) | Kesimpulan Distribusi |")
        table_desc.append("| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |")
        
        # --- TABEL 2: UJI HIPOTESIS (KOMPARATIF) ---
        table_comp = []
        table_comp.append("### 2. Uji Hipotesis (Analisis Komparatif Performa)")
        table_comp.append("| Metrik | Metode Uji Statistik | Nilai Uji | p-value (Sig. 2-tailed) | Perbedaan Signifikan? | Interpretasi / Rekomendasi |")
        table_comp.append("| :--- | :--- | :---: | :---: | :---: | :--- |")

        for col_name, friendly_name, higher_is_better in metrics:
            data_f = df_franken[col_name].dropna().values
            data_rr = df_rr[col_name].dropna().values
            
            if len(data_f) < 3 or len(data_rr) < 3:
                continue
                
            # 1. Statistik Deskriptif
            mean_f, med_f, std_f = np.mean(data_f), np.median(data_f), np.std(data_f, ddof=1)
            mean_rr, med_rr, std_rr = np.mean(data_rr), np.median(data_rr), np.std(data_rr, ddof=1)
            n_f, n_rr = len(data_f), len(data_rr)
            
            # 2. Uji Normalitas (Shapiro-Wilk)
            _, p_f = stats.shapiro(data_f)
            _, p_rr = stats.shapiro(data_rr)
            
            is_normal_f = p_f > 0.05
            is_normal_rr = p_rr > 0.05
            
            dist_f = "Normal" if is_normal_f else "Tidak Normal"
            dist_rr = "Normal" if is_normal_rr else "Tidak Normal"
            
            # Tambahkan data deskriptif ke Tabel 1
            table_desc.append(f"| **{friendly_name}** | FrankenPHP | {n_f} | {mean_f:.2f} | {med_f:.2f} | {std_f:.2f} | {p_f:.4f} | {dist_f} |")
            table_desc.append(f"| **{friendly_name}** | Roadrunner | {n_rr} | {mean_rr:.2f} | {med_rr:.2f} | {std_rr:.2f} | {p_rr:.4f} | {dist_rr} |")
            
            # 3. Analisis Komparatif (T-test jika keduanya normal, selain itu Mann-Whitney U)
            if is_normal_f and is_normal_rr:
                # Independent Welch's T-Test (lebih aman untuk varians berbeda)
                t_stat, comp_p = stats.ttest_ind(data_f, data_rr, equal_var=False)
                uji_nama = "Independent Welch T-Test"
                stat_str = f"t = {t_stat:.4f}"
            else:
                # Mann-Whitney U Test
                u_stat, comp_p = stats.mannwhitneyu(data_f, data_rr, alternative='two-sided')
                uji_nama = "Mann-Whitney U Test"
                stat_str = f"U = {u_stat:.2f}"
                
            has_difference = comp_p < 0.05
            is_significant = "Ya (p < 0.05)" if has_difference else "Tidak (p >= 0.05)"
            
            # Tentukan Server mana yang secara rata-rata lebih baik
            if has_difference:
                if higher_is_better:
                    winner = "FrankenPHP" if mean_f > mean_rr else "Roadrunner"
                    winner_score = mean_f if mean_f > mean_rr else mean_rr
                    loser_score = mean_rr if mean_f > mean_rr else mean_f
                    diff_pct = ((winner_score - loser_score) / loser_score) * 100.0
                    interpretasi = f"**{winner} lebih unggul** (Lebih tinggi {diff_pct:.1f}%)"
                else:
                    winner = "FrankenPHP" if mean_f < mean_rr else "Roadrunner"
                    winner_score = mean_f if mean_f < mean_rr else mean_rr
                    loser_score = mean_rr if mean_f < mean_rr else mean_f
                    diff_pct = ((loser_score - winner_score) / loser_score) * 100.0
                    interpretasi = f"**{winner} lebih efisien** (Lebih hemat {diff_pct:.1f}%)"
            else:
                interpretasi = "Performa seimbang (tidak berbeda nyata)"
                
            p_val_str = f"{comp_p:.5f}" if comp_p >= 0.00001 else "< 0.00001"
            
            # Tambahkan data komparatif ke Tabel 2
            table_comp.append(f"| **{friendly_name}** | {uji_nama} | {stat_str} | {p_val_str} | **{is_significant}** | {interpretasi} |")

        report_content.extend(table_desc)
        report_content.append("\n")
        report_content.extend(table_comp)
        report_content.append("\n\n")

    # Tulis laporan ke file markdown
    with open(REPORT_FILE, 'w', encoding='utf-8') as f:
        f.write("\n".join(report_content))
        
    print(f"Sukses! Analisis statistik selesai dilaksanakan.")
    print(f"Hasil laporan baru yang lebih rapi disimpan di: {REPORT_FILE}")
    print("Silakan buka file tersebut untuk menyalin tabel yang terpisah dan rapi.\n")

if __name__ == "__main__":
    main()
