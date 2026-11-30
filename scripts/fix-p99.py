import os
import glob
import pandas as pd
import numpy as np

DATA_DIR = "./data"
CSV_FILE = os.path.join(DATA_DIR, "aggregated_results.csv")

def main():
    if not os.path.exists(CSV_FILE):
        print(f"Error: {CSV_FILE} tidak ditemukan.")
        return

    df = pd.read_csv(CSV_FILE)
    print(f"Total baris di aggregated_results.csv: {len(df)}")
    
    # Kumpulkan semua file raw.csv yang ada (di data/ dan subfolder data/sessions/)
    raw_files_map = {}
    
    # 1. Cek di root data/
    for fp in glob.glob(os.path.join(DATA_DIR, "*_raw.csv")):
        raw_files_map[os.path.basename(fp)] = fp
        
    # 2. Cek di sessions/ (prioritaskan 2026-11-* untuk sesi terbaru)
    for fp in glob.glob(os.path.join(DATA_DIR, "sessions", "**", "*_raw.csv"), recursive=True):
        basename = os.path.basename(fp)
        # Jika ada di sesi 2026-11-*, jadikan prioritas utama
        if "2026-11-" in fp or basename not in raw_files_map:
            raw_files_map[basename] = fp

    print(f"Total berkas raw.csv ditemukan: {len(raw_files_map)}")

    updated_count = 0
    for idx, row in df.iterrows():
        server = row["server"]
        scenario = row["scenario"]
        workers = int(row["workers"])
        run = int(row["run"])

        raw_filename = f"{server}_{scenario}_w{workers}_run{run}_raw.csv"
        raw_path = raw_files_map.get(raw_filename)

        if not raw_path or not os.path.exists(raw_path):
            # Coba format legacy
            legacy_filename = f"{server}_{scenario}_run{run}_raw.csv"
            raw_path = raw_files_map.get(legacy_filename)

        if not raw_path or not os.path.exists(raw_path):
            print(f"  [Skip] Raw file tidak ditemukan untuk: {raw_filename}")
            continue

        try:
            # Baca kolom durasi secara hemat memori
            raw_df = pd.read_csv(
                raw_path,
                usecols=["metric_name", "metric_value"],
                dtype={"metric_name": "category", "metric_value": "float64"}
            )
            durations = raw_df[raw_df["metric_name"] == "http_req_duration"]["metric_value"]
            
            if len(durations) > 0:
                p99_val = round(float(np.percentile(durations, 99)), 2)
                df.at[idx, "latency_p99_ms"] = p99_val
                updated_count += 1
                if updated_count % 20 == 0 or updated_count == 1:
                    print(f"  [{updated_count}/{len(df)}] {server} | {scenario} | w{workers} | run{run} -> P99 = {p99_val} ms", flush=True)
        except Exception as e:
            print(f"  [Error] Gagal memproses {raw_path}: {e}", flush=True)

    df.to_csv(CSV_FILE, index=False)
    print(f"\n[SUKSES] Berhasil memperbarui {updated_count} nilai P99 di {CSV_FILE}!", flush=True)

if __name__ == "__main__":
    main()
