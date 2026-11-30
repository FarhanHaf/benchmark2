import os
import shutil
import csv

src = "./data/aggregated_results.csv"
backup = "./data/aggregated_results_4w_backup.csv"

if not os.path.exists(src):
    print(f"File {src} tidak ditemukan.")
    exit(0)

# 1. Buat file backup
shutil.copyfile(src, backup)
print(f"[OK] File cadangan dibuat di: {backup}")

# 2. Baca file CSV
with open(src, "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    rows = list(reader)

if not rows:
    print("File CSV kosong.")
    exit(0)

header = rows[0]
print(f"Header saat ini: {header}")

if "workers" in header:
    print("Kolom 'workers' sudah ada di file CSV.")
    exit(0)

# Cari posisi index setelah scenario
insert_idx = header.index("scenario") + 1 if "scenario" in header else 2

new_header = header[:insert_idx] + ["workers"] + header[insert_idx:]
new_rows = [new_header]

for row in rows[1:]:
    if not row:
        continue
    new_row = row[:insert_idx] + ["4"] + row[insert_idx:]
    new_rows.append(new_row)

with open(src, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerows(new_rows)

print(f"[OK] Berhasil memperbarui {len(new_rows)-1} baris dengan kolom 'workers' = 4.")
print(f"Header baru: {new_header}")
