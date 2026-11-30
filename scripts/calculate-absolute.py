import os
import glob
import re
import pandas as pd
import numpy as np

DATA_DIR = "./data"
REPORT_FILE = os.path.join(DATA_DIR, "reports", "baru", "persentil_absolut.md")

FILENAME_REGEX = re.compile(
    r"^(frankenphp|roadrunner)_([a-zA-Z0-9\-]+)(?:_w(\d+))?_run(\d+)_raw\.csv$"
)

def extract_durations(filepath):
    try:
        raw_df = pd.read_csv(
            filepath,
            usecols=["metric_name", "metric_value"],
            dtype={"metric_name": "category", "metric_value": "float64"}
        )
        return raw_df[raw_df["metric_name"] == "http_req_duration"]["metric_value"].to_numpy()
    except Exception as e:
        print(f"  [Peringatan] Gagal membaca {os.path.basename(filepath)}: {e}", flush=True)
        return np.array([])

def main():
    if not os.path.exists(DATA_DIR):
        print(f"Error: Folder {DATA_DIR} tidak ditemukan.", flush=True)
        return

    print("\n========================================================", flush=True)
    print("   MENGUMPULKAN BERKAS DATA MENTAH RAW CSV (PANDAS C-ENGINE)   ", flush=True)
    print("========================================================", flush=True)

    # 1. Kumpulkan file dari sesi 2026-11-* (prioritas utama) dan data/ root
    raw_files_map = {}
    
    # sessions/
    for fp in glob.glob(os.path.join(DATA_DIR, "sessions", "2026-11-*", "**", "*_raw.csv"), recursive=True):
        raw_files_map[os.path.basename(fp)] = fp
        
    # data/ root (jika belum ada)
    for fp in glob.glob(os.path.join(DATA_DIR, "*_raw.csv")):
        bn = os.path.basename(fp)
        if bn not in raw_files_map:
            raw_files_map[bn] = fp

    # Kelompokkan berdasarkan (scenario, server, workers)
    groups = {}
    for filename, filepath in raw_files_map.items():
        match = FILENAME_REGEX.match(filename)
        if not match:
            continue
        server = match.group(1)
        scenario = match.group(2)
        workers = int(match.group(3)) if match.group(3) else 4

        key = (scenario, server, workers)
        if key not in groups:
            groups[key] = []
        groups[key].append(filepath)

    if not groups:
        print("Peringatan: Tidak ada file data mentah raw.csv ditemukan.", flush=True)
        return

    total_files = sum(len(items) for items in groups.values())
    print(f"Menemukan {total_files} file raw across {len(groups)} kelompok kombinasi.", flush=True)

    report_lines = [
        "# LAPORAN PERSENTIL ABSOLUT LATENSI GLOBAL (WORKER SCALING)",
        "Laporan ini berisi nilai rata-rata, P95, dan P99 absolut yang dihitung langsung dari seluruh request mentah gabungan 10 run untuk setiap variasi worker.\n"
    ]

    scenario_order = ["steady-100", "steady-500", "steady-1000", "burst"]
    sorted_keys = sorted(groups.keys(), key=lambda x: (
        scenario_order.index(x[0]) if x[0] in scenario_order else 99,
        x[0],
        x[1],
        x[2]
    ))

    current_scenario = None
    table_lines = []

    for idx, key in enumerate(sorted_keys, 1):
        scenario, server, workers = key
        
        if scenario != current_scenario:
            if current_scenario is not None:
                report_lines.extend(table_lines)
                report_lines.append("\n")
            current_scenario = scenario
            table_lines = [
                f"## SKENARIO: {scenario.upper()}",
                "| Server | Worker Count | Total Request Teranalisis | Rerata Latensi Absolut (ms) | P95 Latensi Absolut (ms) | P99 Latensi Absolut (ms) |",
                "| :--- | :---: | :---: | :---: | :---: | :---: |"
            ]

        print(f"[{idx}/{len(sorted_keys)}] Memproses {scenario} | {server} | w{workers} ({len(groups[key])} run)...", flush=True)

        arrays = []
        for fp in groups[key]:
            arr = extract_durations(fp)
            if len(arr) > 0:
                arrays.append(arr)

        if not arrays:
            continue

        all_latencies = np.concatenate(arrays)
        total_req = len(all_latencies)
        mean_val = float(np.mean(all_latencies))
        p95_val = float(np.percentile(all_latencies, 95))
        p99_val = float(np.percentile(all_latencies, 99))

        table_lines.append(
            f"| **{server.upper()}** | **{workers} Worker** | {total_req:,} | {mean_val:.2f} ms | {p95_val:.2f} ms | {p99_val:.2f} ms |"
        )

    if current_scenario is not None:
        report_lines.extend(table_lines)

    os.makedirs(os.path.dirname(REPORT_FILE), exist_ok=True)
    with open(REPORT_FILE, 'w', encoding='utf-8') as f:
        f.write("\n".join(report_lines))

    # Simpan juga di root data/persentil_absolut.md
    with open(os.path.join(DATA_DIR, "persentil_absolut.md"), 'w', encoding='utf-8') as f:
        f.write("\n".join(report_lines))

    print("\n========================================================", flush=True)
    print("   ANALISIS PERSENTIL ABSOLUT MULTI-WORKER SELESAI!", flush=True)
    print("========================================================", flush=True)
    print(f"Hasil kalkulasi disimpan di: {REPORT_FILE}\n", flush=True)

if __name__ == "__main__":
    main()
