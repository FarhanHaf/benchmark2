import os
import zipfile
import shutil
import re

DATA_DIR = "./data"
BACKUP_DIR = os.path.join(DATA_DIR, "backup_old_zips")

# File nama ZIP target
TARGET_ZIPS = {
    "frankenphp_json": os.path.join(DATA_DIR, "frankenphp_json.zip"),
    "frankenphp_csv": os.path.join(DATA_DIR, "frankenphp_csv.zip"),
    "frankenphp_raw": os.path.join(DATA_DIR, "frankenphp_raw.zip"),
    "roadrunner_json": os.path.join(DATA_DIR, "roadrunner_json.zip"),
    "roadrunner_csv": os.path.join(DATA_DIR, "roadrunner_csv.zip"),
    "roadrunner_raw": os.path.join(DATA_DIR, "roadrunner_raw.zip")
}

# Regex untuk mendeteksi file data hasil uji
# Contoh: frankenphp_steady-100_run1_summary.json atau roadrunner_burst_run10_system.csv
PATTERN = re.compile(r"^(frankenphp|roadrunner)_([a-zA-Z0-9\-]+)_run(\d+)_(summary\.json|system\.csv|raw\.csv)$")

def main():
    if not os.path.exists(DATA_DIR):
        print(f"Error: Folder {DATA_DIR} tidak ditemukan.")
        return

    # 1. Pindahkan berkas ZIP lama ke folder backup agar folder data/ bersih
    target_zip_names = [os.path.basename(p) for p in TARGET_ZIPS.values()]
    old_zips = [f for f in os.listdir(DATA_DIR) if f.endswith(".zip") and f not in target_zip_names]
    
    if old_zips:
        os.makedirs(BACKUP_DIR, exist_ok=True)
        print("Memindahkan ZIP lama ke folder backup...")
        for old_zip in old_zips:
            src = os.path.join(DATA_DIR, old_zip)
            dst = os.path.join(BACKUP_DIR, old_zip)
            shutil.move(src, dst)
            print(f"  -> {old_zip} dipindahkan ke {BACKUP_DIR}/")
            
    # 2. Cari semua file hasil pengujian yang akan dimasukkan ke ZIP
    files_to_zip = {
        "frankenphp_json": [],
        "frankenphp_csv": [],
        "frankenphp_raw": [],
        "roadrunner_json": [],
        "roadrunner_csv": [],
        "roadrunner_raw": []
    }
    
    for filename in os.listdir(DATA_DIR):
        match = PATTERN.match(filename)
        if not match:
            continue
            
        server = match.group(1)
        file_type = match.group(4)
        
        # Kelompokkan ke salah satu kategori
        if server == "frankenphp":
            if file_type == "summary.json":
                files_to_zip["frankenphp_json"].append(filename)
            elif file_type == "system.csv":
                files_to_zip["frankenphp_csv"].append(filename)
            elif file_type == "raw.csv":
                files_to_zip["frankenphp_raw"].append(filename)
        elif server == "roadrunner":
            if file_type == "summary.json":
                files_to_zip["roadrunner_json"].append(filename)
            elif file_type == "system.csv":
                files_to_zip["roadrunner_csv"].append(filename)
            elif file_type == "raw.csv":
                files_to_zip["roadrunner_raw"].append(filename)

    # 3. Masukkan file ke masing-masing berkas ZIP
    print("\nMemulai pengarsipan file ke berkas ZIP...")
    for group_name, files in files_to_zip.items():
        if not files:
            print(f"Peringatan: Tidak ada file ditemukan untuk kategori {group_name}.")
            continue
            
        zip_path = TARGET_ZIPS[group_name]
        print(f"Membuat {os.path.basename(zip_path)} dengan {len(files)} file...")
        
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as z:
            for file in files:
                file_path = os.path.join(DATA_DIR, file)
                z.write(file_path, file)
        
        print(f"  -> Sukses membuat {os.path.basename(zip_path)}.")
        
    # 4. Bersihkan berkas asli setelah dikompres
    print("\nMembersihkan file asli yang telah diarsipkan...")
    removed_count = 0
    skipped_count = 0
    for group_name, files in files_to_zip.items():
        zip_path = TARGET_ZIPS[group_name]
        # Pastikan file zip ada dan tidak kosong
        if os.path.exists(zip_path) and os.path.getsize(zip_path) > 0:
            for file in files:
                file_path = os.path.join(DATA_DIR, file)
                try:
                    os.remove(file_path)
                    removed_count += 1
                except Exception:
                    skipped_count += 1
                    
    print(f"  -> Berhasil menghapus {removed_count} file asli.")
    if skipped_count > 0:
        print(f"  -> Melewati {skipped_count} file karena sedang terbuka di editor atau sedang disinkronisasi.")

    print("\nPengelompokan selesai dilaksanakan dengan sukses!")
    print(f"Semua berkas ZIP lama dipindahkan ke folder: {BACKUP_DIR}")
    print("Folder data/ Anda sekarang bersih dan terorganisir.")

if __name__ == "__main__":
    main()
