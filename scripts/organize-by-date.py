"""
organize-by-date.py
===================
Merapihkan folder data/ dengan mengelompokkan file pengujian
ke dalam subfolder berdasarkan tanggal pengujian (LastModified).

Struktur output:
  data/
  ├── sessions/
  │   ├── 2026-10-12_w2/          ← sesi worker 2 (12 Okt 2026)
  │   │   ├── raw/                ← file *_raw.csv
  │   │   ├── summary/            ← file *_summary.json
  │   │   └── system/             ← file *_system.csv
  │   ├── 2026-10-13_w8/          ← sesi worker 8 (13 Okt 2026)
  │   │   ├── raw/
  │   │   ├── summary/
  │   │   └── system/
  │   └── yyyy-mm-dd_w{N}/        ← sesi berikutnya
  ├── archive/                    ← ZIP lama dan file non-standar
  ├── reports/                    ← PNG, MD, laporan
  ├── aggregated_results.csv      ← tetap di root (digunakan skrip analisis)
  └── run-logs/                   ← log urutan eksekusi

Catatan: script TIDAK memindahkan file ZIP yang sudah ada —
         file ZIP dipindahkan ke archive/ agar tidak hilang.
"""

import os
import re
import shutil
from datetime import datetime
from collections import defaultdict

# ============================================================
DATA_DIR    = os.path.join(os.path.dirname(__file__), "..", "data")
SESSION_DIR = os.path.join(DATA_DIR, "sessions")
ARCHIVE_DIR = os.path.join(DATA_DIR, "archive")
REPORT_DIR  = os.path.join(DATA_DIR, "reports")

# Pola nama file pengujian
# Contoh: frankenphp_steady-100_w2_run1_raw.csv
#         roadrunner_burst_w8_run10_summary.json
FILE_PATTERN = re.compile(
    r"^(frankenphp|roadrunner)_([a-zA-Z0-9\-]+)(?:_w(\d+))?_run(\d+)_(raw\.csv|summary\.json|system\.csv)$"
)

# Ekstensi file laporan/visualisasi
REPORT_EXTS = {".png", ".md", ".html", ".pdf"}

# File yang selalu tetap di root data/
ROOT_KEEP = {"aggregated_results.csv", "aggregated_results_4w_backup.csv"}
# ============================================================


def get_file_date(filepath: str) -> str:
    """Ambil tanggal modifikasi file dalam format YYYY-MM-DD."""
    mtime = os.path.getmtime(filepath)
    return datetime.fromtimestamp(mtime).strftime("%Y-%m-%d")


def detect_workers_from_filename(filename: str) -> str | None:
    """Ekstrak jumlah worker dari nama file, misal w2 -> '2'."""
    m = FILE_PATTERN.match(filename)
    if m:
        return m.group(3)  # bisa None jika format lama tanpa _w{N}
    return None


def build_session_name(date_str: str, workers: str | None) -> str:
    """Buat nama folder sesi, misal '2026-10-12_w2' atau '2026-06-13_legacy'."""
    if workers:
        return f"{date_str}_w{workers}"
    return f"{date_str}_legacy"


def classify_file(filename: str) -> str | None:
    """
    Klasifikasikan file ke dalam subfolder:
      'raw', 'summary', 'system', 'report', 'archive', atau None (lewati).
    """
    if FILE_PATTERN.match(filename):
        if filename.endswith("_raw.csv"):
            return "raw"
        elif filename.endswith("_summary.json"):
            return "summary"
        elif filename.endswith("_system.csv"):
            return "system"
    ext = os.path.splitext(filename)[1].lower()
    if ext in REPORT_EXTS:
        return "report"
    if filename.endswith(".zip"):
        return "archive"
    return None


def collect_test_files(data_dir: str):
    """
    Scan folder data/ (hanya level 1, tidak rekursif) dan
    kelompokkan file pengujian berdasarkan (session_name, subfolder).
    Returns: dict[session_name] -> dict[subfolder] -> list[filepath]
    """
    sessions = defaultdict(lambda: defaultdict(list))
    misc     = []  # file yang tidak masuk kategori apapun

    for filename in os.listdir(data_dir):
        filepath = os.path.join(data_dir, filename)

        # Lewati direktori
        if os.path.isdir(filepath):
            continue

        # Lewati file yang tetap di root
        if filename in ROOT_KEEP:
            continue

        category = classify_file(filename)

        if category in ("raw", "summary", "system"):
            date_str = get_file_date(filepath)
            workers  = detect_workers_from_filename(filename)
            session  = build_session_name(date_str, workers)
            sessions[session][category].append(filepath)

        elif category == "report":
            sessions["__reports__"]["report"].append(filepath)

        elif category == "archive":
            sessions["__archive__"]["archive"].append(filepath)

        else:
            misc.append(filepath)

    return sessions, misc


def move_files(sessions: dict, dry_run: bool = False) -> dict:
    """
    Pindahkan file ke folder sesi masing-masing.
    Returns: ringkasan jumlah file yang dipindahkan per sesi.
    """
    summary = {}

    for session_name, subfolders in sessions.items():

        # --- File laporan ---
        if session_name == "__reports__":
            dest_base = REPORT_DIR
            for filepath in subfolders.get("report", []):
                _move(filepath, dest_base, dry_run)
            summary["reports"] = len(subfolders.get("report", []))
            continue

        # --- File archive/ZIP ---
        if session_name == "__archive__":
            dest_base = ARCHIVE_DIR
            for filepath in subfolders.get("archive", []):
                _move(filepath, dest_base, dry_run)
            summary["archive"] = len(subfolders.get("archive", []))
            continue

        # --- File sesi pengujian ---
        session_base = os.path.join(SESSION_DIR, session_name)
        total = 0
        for subfolder, filepaths in subfolders.items():
            dest = os.path.join(session_base, subfolder)
            if not dry_run:
                os.makedirs(dest, exist_ok=True)
            for filepath in filepaths:
                if _move(filepath, dest, dry_run):
                    total += 1
        summary[session_name] = total

    return summary


def _move(src: str, dest_dir: str, dry_run: bool) -> bool:
    """Pindahkan satu file ke dest_dir. Skip jika file terkunci atau sudah ada."""
    filename = os.path.basename(src)
    dest     = os.path.join(dest_dir, filename)

    if not dry_run:
        os.makedirs(dest_dir, exist_ok=True)
        if os.path.exists(dest):
            base, ext = os.path.splitext(filename)
            dest = os.path.join(dest_dir, f"{base}_dup{ext}")
        try:
            shutil.move(src, dest)
            return True
        except PermissionError:
            print(f"  [SKIP] File terkunci, dilewati: {filename}")
            return False
        except Exception as e:
            print(f"  [SKIP] Error memindahkan {filename}: {e}")
            return False
    else:
        print(f"  [DRY] {os.path.basename(src):60s} -> {dest_dir.replace(os.getcwd(), '.')}")
        return True


def write_session_manifest(session_name: str, subfolders: dict):
    """Buat file manifest.txt di dalam folder sesi sebagai dokumentasi."""
    session_base = os.path.join(SESSION_DIR, session_name)
    manifest_path = os.path.join(session_base, "manifest.txt")

    lines = [
        f"Session  : {session_name}",
        f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "",
    ]
    for subfolder, filepaths in sorted(subfolders.items()):
        lines.append(f"[{subfolder}] — {len(filepaths)} files")
        for fp in sorted(filepaths):
            lines.append(f"  {os.path.basename(fp)}")
        lines.append("")

    with open(manifest_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def main():
    print("=" * 60)
    print("  ORGANIZE DATA BY SESSION DATE")
    print("=" * 60)
    print(f"Data dir : {os.path.abspath(DATA_DIR)}")
    print()

    # 1. Scan dan kelompokkan file
    print("Scanning files...")
    sessions, misc = collect_test_files(DATA_DIR)

    # 2. Tampilkan preview apa yang akan dipindahkan
    print("\nSesi yang terdeteksi:")
    for session_name, subfolders in sorted(sessions.items()):
        total = sum(len(v) for v in subfolders.values())
        if session_name == "__reports__":
            print(f"  [reports/]  {total} file laporan/visualisasi")
        elif session_name == "__archive__":
            print(f"  [archive/]  {total} file ZIP/arsip lama")
        else:
            # Tampilkan breakdown per subfolder
            breakdown = ", ".join(
                f"{k}:{len(v)}" for k, v in sorted(subfolders.items())
            )
            print(f"  sessions/{session_name}/  ({total} files: {breakdown})")

    if misc:
        print(f"\n  [tidak dikelompokkan] {len(misc)} file:")
        for fp in misc:
            print(f"    {os.path.basename(fp)}")

    # 3. Konfirmasi
    print()
    confirm = input("Lanjutkan pemindahan file? (y/N): ").strip().lower()
    if confirm != "y":
        print("Dibatalkan.")
        return

    # 4. Buat folder tujuan
    os.makedirs(SESSION_DIR, exist_ok=True)
    os.makedirs(ARCHIVE_DIR, exist_ok=True)
    os.makedirs(REPORT_DIR,  exist_ok=True)

    # 5. Pindahkan file
    print("\nMemindahkan file...")
    result = move_files(sessions, dry_run=False)

    # 6. Buat manifest di setiap sesi
    for session_name, subfolders in sessions.items():
        if session_name.startswith("__"):
            continue
        write_session_manifest(session_name, subfolders)

    # 7. Tampilkan ringkasan
    print("\n" + "=" * 60)
    print("  SELESAI")
    print("=" * 60)
    for key, count in sorted(result.items()):
        if key == "reports":
            print(f"  reports/           : {count} file")
        elif key == "archive":
            print(f"  archive/           : {count} file")
        else:
            print(f"  sessions/{key}/  : {count} file")

    print()
    print("Struktur folder data/ sekarang:")
    _print_tree(DATA_DIR, max_depth=3)

    print()
    print("[PENTING] File berikut tetap di root data/ dan tidak dipindahkan:")
    for f in ROOT_KEEP:
        fp = os.path.join(DATA_DIR, f)
        if os.path.exists(fp):
            print(f"  - {f}")

    print()
    print("Langkah berikutnya:")
    print("  Jalankan run-randomized.ps1 untuk pengujian baru.")
    print("  Data baru akan disimpan langsung di data/ root,")
    print("  lalu jalankan script ini lagi setelah selesai untuk merapihkan.")


def _print_tree(path: str, prefix: str = "", max_depth: int = 3, depth: int = 0):
    """Cetak struktur folder secara sederhana."""
    if depth >= max_depth:
        return
    try:
        entries = sorted(os.listdir(path))
    except PermissionError:
        return
    for i, entry in enumerate(entries):
        full = os.path.join(path, entry)
        connector = "└── " if i == len(entries) - 1 else "├── "
        print(f"{prefix}{connector}{entry}")
        if os.path.isdir(full):
            extension = "    " if i == len(entries) - 1 else "│   "
            _print_tree(full, prefix + extension, max_depth, depth + 1)


if __name__ == "__main__":
    main()

