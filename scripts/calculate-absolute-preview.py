import os
import zipfile
import re
import time
import pandas as pd
from concurrent.futures import ProcessPoolExecutor, as_completed

DATA_DIR = "./data"
REPORT_FILE = os.path.join(DATA_DIR, "persentil_absolut_preview.md")

# Skenario aktif yang ingin kita analisis
ACTIVE_SCENARIOS = {"steady-100", "steady-500", "steady-1000", "burst"}

# Regex untuk mencocokkan nama file di dalam zip
FILE_PATTERN = re.compile(r"^(frankenphp|roadrunner)_([a-zA-Z0-9\-]+)_run(\d+)(?:_k6)?\.json$")

def process_zip_member(zip_path, member_name):
    """Fungsi mandiri untuk memproses satu file di dalam ZIP (berjalan di process pool)"""
    durations = []
    try:
        with zipfile.ZipFile(zip_path, 'r') as z:
            with z.open(member_name) as f:
                for line in f:
                    if b'"metric":"http_req_duration"' in line and b'"type":"Point"' in line:
                        idx = line.find(b'"value":')
                        if idx != -1:
                            start = idx + 8
                            end = line.find(b',', start)
                            if end != -1:
                                try:
                                    val = float(line[start:end])
                                    durations.append(val)
                                except ValueError:
                                    continue
    except Exception as e:
        print(f"Error memproses {member_name}: {e}")
        
    return member_name, durations

def main():
    start_time = time.time()
    
    zip_files = [
        "franken run json.zip",
        "roadrunner run json.zip"
    ]
    
    # Kumpulkan semua tugas pemrosesan
    tasks = []
    
    for zf in zip_files:
        zip_path = os.path.join(DATA_DIR, zf)
        if not os.path.exists(zip_path):
            print(f"Peringatan: File {zip_path} tidak ditemukan.")
            continue
            
        print(f"Membaca daftar file dari {zf}...")
        with zipfile.ZipFile(zip_path, 'r') as z:
            for member_name in z.namelist():
                match = FILE_PATTERN.match(member_name)
                if not match:
                    continue
                
                server = match.group(1)
                scenario = match.group(2)
                run = match.group(3)
                
                # Filter hanya skenario aktif saja
                if scenario not in ACTIVE_SCENARIOS:
                    continue
                    
                tasks.append((zip_path, member_name, server, scenario))
                
    if not tasks:
        print("Error: Tidak ada tugas pemrosesan yang cocok dengan skenario aktif.")
        return
        
    print(f"\nMenjadwalkan {len(tasks)} file untuk diproses secara paralel...")
    
    # Key: (server, scenario), Value: list of float durations
    grouped_data = {}
    
    # Gunakan ProcessPoolExecutor untuk memanfaatkan seluruh core CPU
    processed_count = 0
    with ProcessPoolExecutor() as executor:
        # Submit semua task
        futures = {
            executor.submit(process_zip_member, t[0], t[1]): (t[2], t[3])
            for t in tasks
        }
        
        for future in as_completed(futures):
            server, scenario = futures[future]
            member_name, durations = future.result()
            
            key = (server, scenario)
            if key not in grouped_data:
                grouped_data[key] = []
                
            grouped_data[key].extend(durations)
            processed_count += 1
            print(f"  [{processed_count}/{len(tasks)}] Berhasil memproses {os.path.basename(member_name)}: {len(durations):,} request.")
            
    if not grouped_data:
        print("Peringatan: Tidak ada data yang berhasil diekstrak.")
        return
        
    report_lines = []
    report_lines.append("# PRATINJAU LAPORAN PERSENTIL ABSOLUT LATENSI GLOBAL (DATA ZIP SEBELUMNYA)")
    report_lines.append("Laporan ini berisi pratinjau nilai rata-rata, P95, dan P99 absolut yang dihitung langsung dari seluruh request mentah yang digabungkan dari run sebelumnya yang tersimpan di file ZIP (5 run per skenario).\n")
    
    # Kelompokkan dan urutkan
    sorted_keys = sorted(grouped_data.keys(), key=lambda x: (x[1], x[0]))
    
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
            
        print(f"\nMenghitung persentil untuk grup: Server = {server} | Skenario = {scenario}...")
        all_latencies = grouped_data[key]
        
        # Gunakan Pandas Series untuk memproses data mentah gabungan
        s = pd.Series(all_latencies)
        total_req = len(s)
        mean_val = s.mean()
        p95_val = s.quantile(0.95)
        p99_val = s.quantile(0.99)
        
        print(f"  Total Request: {total_req:,}")
        print(f"  Rerata Latensi: {mean_val:.2f} ms")
        print(f"  P95 Latensi: {p95_val:.2f} ms")
        print(f"  P99 Latensi: {p99_val:.2f} ms")
        
        table_lines.append(
            f"| **{server.upper()}** | {total_req:,} | {mean_val:.2f} ms | {p95_val:.2f} ms | {p99_val:.2f} ms |"
        )
        
    # Append tabel terakhir
    if current_scenario is not None:
        report_lines.extend(table_lines)
        
    # Tulis laporan ke file markdown
    with open(REPORT_FILE, 'w', encoding='utf-8') as f:
        f.write("\n".join(report_lines))
        
    elapsed = time.time() - start_time
    print("\n========================================================")
    print(f"   ANALISIS PERSENTIL ABSOLUT SELESAI DALAM {elapsed:.2f} DETIK!")
    print("========================================================")
    print(f"Hasil kalkulasi pratinjau disimpan di: {REPORT_FILE}")
    print("Anda dapat langsung membuka file tersebut untuk melihat tabel hasil.\n")

if __name__ == "__main__":
    main()
