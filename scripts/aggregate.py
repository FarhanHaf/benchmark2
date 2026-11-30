import os
import json
import csv
import re

DATA_DIR = "./data"
OUTPUT_FILE = os.path.join(DATA_DIR, "aggregated_results.csv")

FILENAME_REGEX = re.compile(
    r"^(frankenphp|roadrunner)_([a-zA-Z0-9\-]+)(?:_w(\d+))?_run(\d+)_summary\.json$"
)

def parse_memory(mem_str):
    """Membersihkan string memori, contoh: '29.55MiB / 1GiB' -> 29.55 MB"""
    mem_part = mem_str.split('/')[0].strip()
    match = re.match(r"([0-9.]+)\s*([a-zA-Z]+)", mem_part)
    if not match:
        return 0.0
    
    value = float(match.group(1))
    unit = match.group(2).lower()
    
    # Konversi ke Megabyte (MB)
    if 'g' in unit:      # GiB / GB
        return value * 1024.0
    elif 'm' in unit:    # MiB / MB
        return value
    elif 'k' in unit:    # KiB / KB
        return value / 1024.0
    else:                # Bytes
        return value / (1024.0 * 1024.0)

def read_lines_robust(file_path):
    """Membaca file dengan toleransi encoding UTF-16 (PowerShell) atau UTF-8."""
    if not os.path.exists(file_path):
        return []
    try:
        # Coba UTF-16LE (default Out-File PowerShell)
        with open(file_path, 'r', encoding='utf-16') as f:
            content = f.read()
            if len(content) > 0 and '\x00' not in content[:100]:
                return content.splitlines()
    except Exception:
        pass
        
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read().splitlines()
    except Exception as e:
        print(f"Peringatan gagal membaca {file_path}: {e}")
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
            cpu_str = row[2].replace('%', '').strip()
            cpu_usages.append(float(cpu_str))
            
            mem_str = row[3].strip()
            mem_usages.append(parse_memory(mem_str))
        except Exception:
            continue
            
    if not cpu_usages:
        return {"avg_cpu": 0.0, "max_cpu": 0.0, "avg_mem": 0.0, "max_mem": 0.0}
        
    return {
        "avg_cpu": round(sum(cpu_usages) / len(cpu_usages), 2),
        "max_cpu": round(max(cpu_usages), 2),
        "avg_mem": round(sum(mem_usages) / len(mem_usages), 2),
        "max_mem": round(max(mem_usages), 2)
    }

def load_existing_aggregated():
    """Membaca data aggregated_results.csv yang sudah ada sebelumnya (misal data 4 worker)."""
    existing_map = {}
    if not os.path.exists(OUTPUT_FILE):
        return existing_map

    try:
        with open(OUTPUT_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                server = row.get("server", "").strip()
                scenario = row.get("scenario", "").strip()
                workers = int(row.get("workers", 4))
                run = int(row.get("run", 0))

                key = (server, scenario, workers, run)
                existing_map[key] = {
                    "server": server,
                    "scenario": scenario,
                    "workers": workers,
                    "run": run,
                    "http_reqs_total": int(float(row.get("http_reqs_total", 0))),
                    "throughput_rps": float(row.get("throughput_rps", 0.0)),
                    "error_rate_pct": float(row.get("error_rate_pct", 0.0)),
                    "latency_avg_ms": float(row.get("latency_avg_ms", 0.0)),
                    "latency_p90_ms": float(row.get("latency_p90_ms", 0.0)),
                    "latency_p95_ms": float(row.get("latency_p95_ms", 0.0)),
                    "latency_p99_ms": float(row.get("latency_p99_ms", 0.0)),
                    "cpu_avg_pct": float(row.get("cpu_avg_pct", 0.0)),
                    "cpu_max_pct": float(row.get("cpu_max_pct", 0.0)),
                    "mem_avg_mb": float(row.get("mem_avg_mb", 0.0)),
                    "mem_max_mb": float(row.get("mem_max_mb", 0.0))
                }
    except Exception as e:
        print(f"Info: Tidak dapat membaca cache aggregated_results.csv sebelumnya: {e}")

    return existing_map

def main():
    if not os.path.exists(DATA_DIR):
        print(f"Error: Folder {DATA_DIR} tidak ditemukan.")
        return

    headers = [
        "server", "scenario", "workers", "run",
        "http_reqs_total", "throughput_rps", "error_rate_pct",
        "latency_avg_ms", "latency_p90_ms", "latency_p95_ms", "latency_p99_ms",
        "cpu_avg_pct", "cpu_max_pct", "mem_avg_mb", "mem_max_mb"
    ]
    
    # 1. Muat data historis (misalnya data 4 worker yang sudah selesai)
    records_map = load_existing_aggregated()
    print(f"Dimuat {len(records_map)} data sebelumnya dari {OUTPUT_FILE}.")

    # 2. Pindai file k6 summary json di folder data/
    new_found = 0
    for filename in os.listdir(DATA_DIR):
        if not filename.endswith("_summary.json"):
            continue

        match = FILENAME_REGEX.match(filename)
        if not match:
            continue

        server = match.group(1)
        scenario = match.group(2)
        workers_str = match.group(3)
        run_str = match.group(4)

        workers = int(workers_str) if workers_str else 4
        run = int(run_str)

        json_path = os.path.join(DATA_DIR, filename)
        
        try:
            with open(json_path, 'r', encoding='utf-8') as f:
                summary = json.load(f)
            
            metrics = summary.get("metrics", {})
            reqs_total = metrics.get("http_reqs", {}).get("count", 0)
            throughput = metrics.get("http_reqs", {}).get("rate", 0.0)
            error_rate = metrics.get("http_req_failed", {}).get("value", 0.0) * 100.0
            
            lat_avg = metrics.get("http_req_duration", {}).get("avg", 0.0)
            lat_p90 = metrics.get("http_req_duration", {}).get("p(90)", 0.0)
            lat_p95 = metrics.get("http_req_duration", {}).get("p(95)", 0.0)
            lat_p99 = metrics.get("http_req_duration", {}).get("p(99)", 0.0)
            
        except Exception as e:
            print(f"Error membaca file {filename}: {e}")
            continue

        # Cari file monitoring sistem: dengan format w{workers} atau format legacy
        system_csv_name = f"{server}_{scenario}_w{workers}_run{run}_system.csv"
        csv_path = os.path.join(DATA_DIR, system_csv_name)
        if not os.path.exists(csv_path):
            legacy_csv_name = f"{server}_{scenario}_run{run}_system.csv"
            csv_path = os.path.join(DATA_DIR, legacy_csv_name)
        
        system_stats = aggregate_system_stats(csv_path)
        
        key = (server, scenario, workers, run)
        records_map[key] = {
            "server": server,
            "scenario": scenario,
            "workers": workers,
            "run": run,
            "http_reqs_total": reqs_total,
            "throughput_rps": round(throughput, 2),
            "error_rate_pct": round(error_rate, 2),
            "latency_avg_ms": round(lat_avg, 2),
            "latency_p90_ms": round(lat_p90, 2),
            "latency_p95_ms": round(lat_p95, 2),
            "latency_p99_ms": round(lat_p99, 2),
            "cpu_avg_pct": system_stats["avg_cpu"],
            "cpu_max_pct": system_stats["max_cpu"],
            "mem_avg_mb": system_stats["avg_mem"],
            "mem_max_mb": system_stats["max_mem"]
        }
        new_found += 1

    records = list(records_map.values())
    
    # 3. Urutkan berdasarkan skenario, server, worker count, lalu run
    records.sort(key=lambda x: (x["scenario"], x["server"], x["workers"], x["run"]))
    
    # 4. Tulis hasil akhir
    with open(OUTPUT_FILE, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(records)
        
    print(f"\n[SUKSES] Total {len(records)} baris data teragregasi (baru diproses dari JSON: {new_found}).")
    print(f"Hasil agregasi disimpan di: {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
