import os
import json
import csv
import re

DATA_DIR = "./data"
OUTPUT_FILE = os.path.join(DATA_DIR, "aggregated_results.csv")

def parse_memory(mem_str):
    # Membersihkan string memori, contoh: "29.55MiB / 1GiB" -> "29.55MiB"
    mem_part = mem_str.split('/')[0].strip()
    # Mengambil angka dan unit menggunakan regex
    match = re.match(r"([0-9.]+)\s*([a-zA-Z]+)", mem_part)
    if not match:
        return 0.0
    
    value = float(match.group(1))
    unit = match.group(2).lower()
    
    # Konversi ke Megabyte (MB)
    if 'g' in unit: # GiB / GB
        return value * 1024.0
    elif 'm' in unit: # MiB / MB
        return value
    elif 'k' in unit: # KiB / KB
        return value / 1024.0
    else: # Bytes
        return value / (1024.0 * 1024.0)

def read_lines_robust(file_path):
    """Membaca file dengan toleransi encoding UTF-16 (PowerShell) atau UTF-8."""
    try:
        # Coba baca sebagai UTF-16 (karena Out-File PowerShell default-nya UTF-16LE dengan BOM)
        with open(file_path, 'r', encoding='utf-16') as f:
            content = f.read()
            # Cek jika pembacaan menghasilkan teks normal (tidak banyak NUL bytes)
            if len(content) > 0 and '\x00' not in content[:100]:
                return content.splitlines()
    except Exception:
        pass
        
    try:
        # Fallback ke UTF-8
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read().splitlines()
    except Exception as e:
        print(f"Gagal membaca file {file_path}: {e}")
        return []

def aggregate_system_stats(csv_path):
    lines = read_lines_robust(csv_path)
    if not lines:
        return {
            "avg_cpu": 0.0, "max_cpu": 0.0,
            "avg_mem": 0.0, "max_mem": 0.0
        }
        
    cpu_usages = []
    mem_usages = []
    
    reader = csv.reader(lines)
    for row in reader:
        if not row or len(row) < 4:
            continue
        try:
            # Kolom 2: CPU (contoh: "10.66%")
            cpu_str = row[2].replace('%', '').strip()
            cpu_usages.append(float(cpu_str))
            
            # Kolom 3: Memory (contoh: "29.55MiB / 1GiB")
            mem_str = row[3].strip()
            mem_usages.append(parse_memory(mem_str))
        except Exception:
            # Skip baris bermasalah jika ada
            continue
            
    if not cpu_usages:
        return {"avg_cpu": 0.0, "max_cpu": 0.0, "avg_mem": 0.0, "max_mem": 0.0}
        
    return {
        "avg_cpu": round(sum(cpu_usages) / len(cpu_usages), 2),
        "max_cpu": round(max(cpu_usages), 2),
        "avg_mem": round(sum(mem_usages) / len(mem_usages), 2),
        "max_mem": round(max(mem_usages), 2)
    }

def main():
    if not os.path.exists(DATA_DIR):
        print(f"Error: Folder {DATA_DIR} tidak ditemukan.")
        return

    # Header kolom untuk file CSV gabungan (menggunakan p90 dan p95)
    headers = [
        "server", "scenario", "run",
        "http_reqs_total", "throughput_rps", "error_rate_pct",
        "latency_avg_ms", "latency_p90_ms", "latency_p95_ms",
        "cpu_avg_pct", "cpu_max_pct", "mem_avg_mb", "mem_max_mb"
    ]
    
    records = []
    
    # Mencari file k6 summary json
    for filename in os.listdir(DATA_DIR):
        if filename.endswith("_summary.json"):
            # Parsing nama file (contoh: frankenphp_steady-100_run1_summary.json)
            parts = filename.replace("_summary.json", "").split('_')
            if len(parts) < 3:
                continue
                
            server = parts[0]
            scenario = parts[1]
            run_str = parts[2].replace("run", "")
            try:
                run = int(run_str)
            except ValueError:
                run = run_str
                
            json_path = os.path.join(DATA_DIR, filename)
            
            # Membaca data k6 summary
            try:
                with open(json_path, 'r', encoding='utf-8') as f:
                    summary = json.load(f)
                
                # Ekstrak data k6 (struktur tanpa key "values")
                metrics = summary.get("metrics", {})
                
                reqs_total = metrics.get("http_reqs", {}).get("count", 0)
                throughput = metrics.get("http_reqs", {}).get("rate", 0.0)
                # Nilai error_rate pada k6 bertipe rate (0.0 s.d 1.0) pada field 'value'
                error_rate = metrics.get("http_req_failed", {}).get("value", 0.0) * 100.0
                
                # Mengambil data latensi langsung dari objek metrik
                lat_avg = metrics.get("http_req_duration", {}).get("avg", 0.0)
                lat_p90 = metrics.get("http_req_duration", {}).get("p(90)", 0.0)
                lat_p95 = metrics.get("http_req_duration", {}).get("p(95)", 0.0)
                
            except Exception as e:
                print(f"Error membaca file {filename}: {e}")
                continue
                
            # Mencari file CSV monitoring sistem yang bersesuaian
            system_csv_name = f"{server}_{scenario}_run{run}_system.csv"
            csv_path = os.path.join(DATA_DIR, system_csv_name)
            
            system_stats = aggregate_system_stats(csv_path)
            
            records.append({
                "server": server,
                "scenario": scenario,
                "run": run,
                "http_reqs_total": reqs_total,
                "throughput_rps": round(throughput, 2),
                "error_rate_pct": round(error_rate, 2),
                "latency_avg_ms": round(lat_avg, 2),
                "latency_p90_ms": round(lat_p90, 2),
                "latency_p95_ms": round(lat_p95, 2),
                "cpu_avg_pct": system_stats["avg_cpu"],
                "cpu_max_pct": system_stats["max_cpu"],
                "mem_avg_mb": system_stats["avg_mem"],
                "mem_max_mb": system_stats["max_mem"]
            })
            
    # Mengurutkan hasil berdasarkan server, skenario, lalu run
    records.sort(key=lambda x: (x["server"], x["scenario"], x["run"]))
    
    # Menulis ke file CSV gabungan
    with open(OUTPUT_FILE, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(records)
        
    print(f"\nSukses! Menggabungkan {len(records)} hasil pengujian.")
    print(f"Hasil agregasi disimpan di: {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
