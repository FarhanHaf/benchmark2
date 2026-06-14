import os
import csv
import re

try:
    import pandas as pd
    import numpy as np
except ImportError:
    print("\n[PERINGATAN] Dependensi Python Pandas/Numpy diperlukan untuk analisis persentil absolut.")
    print("Silakan install dependensi terlebih dahulu dengan menjalankan:")
    print(">>> pip install pandas numpy\n")
    exit(1)

DATA_DIR = "./data"
REPORT_FILE = os.path.join(DATA_DIR, "persentil_absolut.md")

def extract_http_duration(csv_path):
    """Membaca CSV mentah k6 secara hemat memori (streaming baris-demi-baris)"""
    latencies = []
    if not os.path.exists(csv_path):
        return latencies

    try:
        with open(csv_path, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            try:
                header = next(reader)
            except StopIteration:
                return latencies
                
            # Mencari indeks kolom secara dinamis
            try:
                name_idx = header.index("metric_name")
                val_idx = header.index("metric_value")
            except ValueError:
                # Jika format header berbeda, gunakan fallback indeks default
                name_idx, val_idx = 0, 1
                
            for row in reader:
                if not row or len(row) <= max(name_idx, val_idx):
                    continue
                if row[name_idx] == "http_req_duration":
                    try:
                        latencies.append(float(row[val_idx]))
                    except ValueError:
                        continue
    except Exception as e:
        print(f"Peringatan: Gagal membaca sebagian data dari {os.path.basename(csv_path)}: {e}")
        
    return latencies

def main():
    if not os.path.exists(DATA_DIR):
        print(f"Error: Folder {DATA_DIR} tidak ditemukan.")
        return

    print("\n========================================================")
    # Mencari semua file k6 raw CSV
    raw_files = [f for f in os.listdir(DATA_DIR) if f.endswith("_raw.csv")]
    if not raw_files:
        print("Peringatan: Tidak ada file data mentah '*_raw.csv' ditemukan di folder data/.")
        print("Silakan jalankan kembali pengujian penuh menggunakan scripts/run-all.ps1 terlebih dahulu.")
        print("========================================================\n")
        return

    print(f"Menemukan {len(raw_files)} file data mentah. Memulai ekstraksi...")
    
    # Kelompokkan file berdasarkan server dan skenario
    # Key: (server, scenario), Value: list of file paths
    groups = {}
    for filename in raw_files:
        parts = filename.replace("_raw.csv", "").split('_')
        if len(parts) < 3:
            continue
        server = parts[0]
        scenario = parts[1]
        
        key = (server, scenario)
        if key not in groups:
            groups[key] = []
        groups[key].append(os.path.join(DATA_DIR, filename))

    report_lines = []
    report_lines.append("# LAPORAN PERSENTIL ABSOLUT LATENSI GLOBAL")
    report_lines.append("Laporan ini berisi nilai rata-rata, P95, dan P99 absolut yang dihitung langsung dari seluruh request mentah yang digabungkan dari 10 kali run (bukan merata-ratakan nilai ringkasan per run).\n")
    
    # Urutkan kelompok berdasarkan skenario lalu server
    sorted_keys = sorted(groups.keys(), key=lambda x: (x[1], x[0]))
    
    current_scenario = None
    table_lines = []
    
    for key in sorted_keys:
        server, scenario = key
        
        # Cetak header skenario jika berubah
        if scenario != current_scenario:
            if current_scenario is not None:
                report_lines.extend(table_lines)
                report_lines.append("\n")
            
            current_scenario = scenario
            report_lines.append(f"## Skenario Uji: {scenario.upper()}")
            report_lines.append("---")
            table_lines = [
                "| Server | Total Request Teranalisis | Rerata Latensi Absolut (ms) | P95 Latensi Absolut (ms) | P99 Latensi Absolut (ms) |",
                "| :--- | :---: | :---: | :---: | :---: |"
            ]
            
        print(f"Mengolah grup: Server = {server} | Skenario = {scenario} ({len(groups[key])} file)...")
        
        # Gabungkan seluruh durasi request untuk grup ini
        all_latencies = []
        for file_path in groups[key]:
            all_latencies.extend(extract_http_duration(file_path))
            
        if not all_latencies:
            print(f"  -> Peringatan: Tidak ada data request http_req_duration ditemukan di grup ini.")
            continue
            
        # Gunakan Pandas Series untuk memproses data mentah gabungan
        s = pd.Series(all_latencies)
        
        total_req = len(s)
        mean_val = s.mean()
        p95_val = s.quantile(0.95)
        p99_val = s.quantile(0.99)
        
        table_lines.append(
            f"| **{server.upper()}** | {total_req:,} | {mean_val:.2f} ms | {p95_val:.2f} ms | {p99_val:.2f} ms |"
        )
        
    # Append tabel terakhir
    if current_scenario is not None:
        report_lines.extend(table_lines)
        
    # Tulis laporan ke file markdown
    with open(REPORT_FILE, 'w', encoding='utf-8') as f:
        f.write("\n".join(report_content_lines := report_lines))
        
    print("\n========================================================")
    print("   ANALISIS PERSENTIL ABSOLUT SELESAI!")
    print("========================================================")
    print(f"Hasil kalkulasi absolut disimpan di: {REPORT_FILE}")
    print("Anda dapat langsung menyalin angka-angka persentil mutlak tersebut ke naskah skripsi Anda.\n")

if __name__ == "__main__":
    main()
