import os
import csv
import math

try:
    import pandas as pd
    import numpy as np
    from scipy import stats
except ImportError:
    print("\n[PERINGATAN] Dependensi Python diperlukan untuk menjalankan analisis statistik.")
    print("Silakan install dependensi terlebih dahulu dengan menjalankan:")
    print(">>> pip install pandas numpy scipy\n")
    exit(1)

INPUT_FILE = "./data/aggregated_results.csv"
REPORT_FILE = "./data/laporan_statistik.md"
REPORT_BARU_FILE = "./data/reports/baru/laporan_statistik.md"

def main():
    if not os.path.exists(INPUT_FILE):
        print(f"Error: Berkas {INPUT_FILE} tidak ditemukan. Silakan jalankan scripts/aggregate.py terlebih dahulu.")
        return

    df = pd.read_csv(INPUT_FILE)
    if "workers" not in df.columns:
        df["workers"] = 4

    scenarios = df['scenario'].unique()
    worker_counts = sorted(df['workers'].unique())
    
    metrics = [
        ("throughput_rps", "Throughput (RPS)", True),
        ("latency_avg_ms", "Rata-rata Latensi (ms)", False),
        ("latency_p90_ms", "P90 Latensi (ms)", False),
        ("latency_p95_ms", "P95 Latensi (ms)", False),
        ("latency_p99_ms", "P99 Latensi (ms)", False),
        ("cpu_avg_pct", "Rata-rata Penggunaan CPU (%)", False),
        ("mem_avg_mb", "Rata-rata Penggunaan Memori (MB)", False)
    ]

    report = []
    report.append("# LAPORAN ANALISIS STATISTIK PENELITIAN BENCHMARK MULTI-WORKER")
    report.append("Laporan ini berisi ringkasan statistik deskriptif, uji normalitas (Shapiro-Wilk), uji komparatif hipotesis (Welch's T-Test / Mann-Whitney U), dan analisis pengaruh skalabilitas worker untuk naskah Bab IV Skripsi.\n")

    print("\n========================================================")
    print("   MEMULAI ANALISIS STATISTIK GABUNGAN BENCHMARK")
    print(f"   Worker variations: {worker_counts}")
    print("========================================================\n")

    for scenario in scenarios:
        report.append(f"## Skenario Uji: {scenario.upper()}")
        report.append("---")
        
        df_scen = df[df['scenario'] == scenario]

        for w in worker_counts:
            df_w = df_scen[df_scen['workers'] == w]
            df_franken = df_w[df_w['server'] == 'frankenphp']
            df_rr = df_w[df_w['server'] == 'roadrunner']

            if df_franken.empty and df_rr.empty:
                continue

            report.append(f"### A. Analisis Komparasi pada Konfigurasi {w} Worker")
            
            # 1. Tabel Deskriptif & Normalitas
            table_desc = []
            table_desc.append("| Metrik | Server | N | Mean | Median | Std. Deviasi | Shapiro-Wilk (p) | Distribusi |")
            table_desc.append("| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |")

            # 2. Tabel Uji Hipotesis
            table_comp = []
            table_comp.append("\n#### Hasil Uji Hipotesis Performa (FrankenPHP vs RoadRunner - " + f"{w} Worker)")
            table_comp.append("| Metrik | Metode Uji | Nilai Uji | p-value | Signifikan? | Kesimpulan & Selisih |")
            table_comp.append("| :--- | :--- | :---: | :---: | :---: | :--- |")

            for col_name, friendly_name, higher_is_better in metrics:
                data_f = df_franken[col_name].dropna().values
                data_rr = df_rr[col_name].dropna().values

                if len(data_f) < 3 or len(data_rr) < 3:
                    continue

                mean_f, med_f, std_f = np.mean(data_f), np.median(data_f), np.std(data_f, ddof=1)
                mean_rr, med_rr, std_rr = np.mean(data_rr), np.median(data_rr), np.std(data_rr, ddof=1)
                n_f, n_rr = len(data_f), len(data_rr)

                # Shapiro-Wilk
                _, p_f = stats.shapiro(data_f)
                _, p_rr = stats.shapiro(data_rr)

                is_norm_f = p_f > 0.05
                is_norm_rr = p_rr > 0.05
                dist_f = "Normal" if is_norm_f else "Tidak Normal"
                dist_rr = "Normal" if is_norm_rr else "Tidak Normal"

                table_desc.append(f"| **{friendly_name}** | FrankenPHP | {n_f} | {mean_f:.2f} | {med_f:.2f} | {std_f:.2f} | {p_f:.4f} | {dist_f} |")
                table_desc.append(f"| **{friendly_name}** | RoadRunner | {n_rr} | {mean_rr:.2f} | {med_rr:.2f} | {std_rr:.2f} | {p_rr:.4f} | {dist_rr} |")

                # Uji Komparatif
                if is_norm_f and is_norm_rr:
                    t_stat, comp_p = stats.ttest_ind(data_f, data_rr, equal_var=False)
                    uji_nama = "Welch T-Test"
                    stat_str = f"t = {t_stat:.4f}"
                else:
                    u_stat, comp_p = stats.mannwhitneyu(data_f, data_rr, alternative='two-sided')
                    uji_nama = "Mann-Whitney U"
                    stat_str = f"U = {u_stat:.2f}"

                has_diff = comp_p < 0.05
                is_sig = "**Ya (p < 0.05)**" if has_diff else "Tidak (p >= 0.05)"

                if has_diff:
                    if higher_is_better:
                        winner = "FrankenPHP" if mean_f > mean_rr else "RoadRunner"
                        w_score = mean_f if mean_f > mean_rr else mean_rr
                        l_score = mean_rr if mean_f > mean_rr else mean_f
                        diff_pct = ((w_score - l_score) / l_score) * 100.0
                        interpretasi = f"**{winner} unggul (+{diff_pct:.1f}%)**"
                    else:
                        winner = "FrankenPHP" if mean_f < mean_rr else "RoadRunner"
                        w_score = mean_f if mean_f < mean_rr else mean_rr
                        l_score = mean_rr if mean_f < mean_rr else mean_f
                        diff_pct = ((l_score - w_score) / l_score) * 100.0
                        interpretasi = f"**{winner} lebih hemat (-{diff_pct:.1f}%)**"
                else:
                    interpretasi = "Performa seimbang (tidak berbeda signifikan)"

                p_str = f"{comp_p:.5f}" if comp_p >= 0.00001 else "< 0.00001"
                table_comp.append(f"| **{friendly_name}** | {uji_nama} | {stat_str} | {p_str} | {is_sig} | {interpretasi} |")

            report.extend(table_desc)
            report.append("\n")
            report.extend(table_comp)
            report.append("\n")

        # 3. Analisis Efek Skalabilitas Worker (ANOVA / Kruskal-Wallis antar worker count)
        if len(worker_counts) > 1:
            report.append(f"### B. Analisis Pengaruh Skalabilitas Worker terhadap Metrik ({scenario.upper()})")
            report.append("Uji signifikansi apakah variasi jumlah worker (2 vs 4 vs 8) menghasilkan perubahan performa yang signifikan secara statistik per masing-masing server:\n")
            report.append("| Server | Metrik | Uji Skalabilitas | Nilai Uji | p-value | Apakah Worker Berpengaruh Signifikan? |")
            report.append("| :--- | :--- | :--- | :---: | :---: | :---: |")

            for srv in ["frankenphp", "roadrunner"]:
                for col_name, friendly_name, _ in metrics:
                    sub_groups = [
                        df_scen[(df_scen['server'] == srv) & (df_scen['workers'] == w)][col_name].dropna().values
                        for w in worker_counts
                    ]
                    sub_groups = [g for g in sub_groups if len(g) >= 3]
                    if len(sub_groups) < 2:
                        continue
                    
                    # Uji One-way ANOVA atau Kruskal-Wallis
                    try:
                        f_stat, p_val = stats.kruskal(*sub_groups)
                        test_type = "Kruskal-Wallis"
                        test_str = f"H = {f_stat:.2f}"
                        sig_str = "**Ya (p < 0.05)**" if p_val < 0.05 else "Tidak Signifikan"
                        p_val_str = f"{p_val:.5f}" if p_val >= 0.00001 else "< 0.00001"
                        report.append(f"| {srv.capitalize()} | {friendly_name} | {test_type} | {test_str} | {p_val_str} | {sig_str} |")
                    except Exception:
                        pass
            report.append("\n\n")

    with open(REPORT_FILE, 'w', encoding='utf-8') as f:
        f.write("\n".join(report))
    os.makedirs(os.path.dirname(REPORT_BARU_FILE), exist_ok=True)
    with open(REPORT_BARU_FILE, 'w', encoding='utf-8') as f:
        f.write("\n".join(report))

    print(f"\n[SUKSES] Analisis statistik multi-worker selesai!")
    print(f"Laporan lengkap diperbarui di: {REPORT_FILE}\n")

if __name__ == "__main__":
    main()
