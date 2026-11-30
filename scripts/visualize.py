import os
import pandas as pd
import numpy as np

try:
    import matplotlib.pyplot as plt
    import seaborn as sns
except ImportError:
    print("\n[PERINGATAN] Dependensi matplotlib dan seaborn diperlukan untuk membuat grafik.")
    print("Silakan install dependensi terlebih dahulu dengan menjalankan:")
    print(">>> pip install matplotlib seaborn\n", flush=True)
    exit(1)

DATA_DIR = "./data"
REPORT_DIR = os.path.join(DATA_DIR, "reports", "baru")
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)
os.makedirs(REPORT_DIR, exist_ok=True)

csv_path = os.path.join(DATA_DIR, "aggregated_results.csv")
if not os.path.exists(csv_path):
    print(f"Error: File {csv_path} tidak ditemukan. Harap jalankan scripts/aggregate.py terlebih dahulu.", flush=True)
    exit(1)

df = pd.read_csv(csv_path)

if "workers" not in df.columns:
    df["workers"] = 4

# Urutan standar skenario
scenario_order = ["steady-100", "steady-500", "steady-1000", "burst"]
df["scenario"] = pd.Categorical(df["scenario"], categories=scenario_order, ordered=True)

# Styling tema grafik
sns.set_theme(style="whitegrid")
plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.sans-serif': ['Arial', 'Liberation Sans', 'DejaVu Sans'],
    'axes.edgecolor': '#cccccc',
    'axes.linewidth': 0.8
})

colors = {
    "frankenphp": "#7A52B3",
    "roadrunner": "#00B4D8"
}

markers = {
    "frankenphp": "o",
    "roadrunner": "s"
}

worker_values = sorted(df["workers"].unique())
print(f"Memproses visualisasi untuk variasi worker: {worker_values}...", flush=True)

# -------------------------------------------------------------
# 1. GRAFIK RINGKASAN BAR CHART (OVERVIEW)
# -------------------------------------------------------------
summary_df = df.groupby(["scenario", "server", "workers"]).mean(numeric_only=True).reset_index()

# Jika hanya 1 worker, nama legend cukup 'Frankenphp' / 'Roadrunner'
# Jika > 1 worker, sertakan worker count di legend, misal 'Frankenphp (2w)'
if len(worker_values) > 1:
    summary_df["legend_label"] = summary_df.apply(
        lambda r: f"{r['server'].capitalize()} ({r['workers']}w)", axis=1
    )
else:
    summary_df["legend_label"] = summary_df["server"].str.capitalize()

def add_labels_bar(ax, suffix=""):
    for p in ax.patches:
        h = p.get_height()
        if h > 0:
            ax.annotate(f'{h:.1f}{suffix}',
                        xy=(p.get_x() + p.get_width() / 2, h),
                        xytext=(0, 3),
                        textcoords="offset points",
                        ha='center', va='bottom', fontsize=8, fontweight='semibold')

def plot_overview_bar(metric_col, metric_label, filename, suffix=""):
    fig, ax = plt.subplots(figsize=(11, 6))
    
    unique_labels = sorted(summary_df["legend_label"].unique())
    custom_palette = {}
    f_shades = ["#B8A2D8", "#7A52B3", "#4A287A"]
    r_shades = ["#80E1F2", "#00B4D8", "#0077A3"]
    
    f_idx = 0
    r_idx = 0
    for lbl in unique_labels:
        if "Franken" in lbl:
            custom_palette[lbl] = f_shades[f_idx % len(f_shades)]
            f_idx += 1
        else:
            custom_palette[lbl] = r_shades[r_idx % len(r_shades)]
            r_idx += 1

    sns.barplot(
        data=summary_df,
        x="scenario",
        y=metric_col,
        hue="legend_label",
        palette=custom_palette,
        edgecolor="black",
        linewidth=0.5,
        ax=ax
    )
    ax.set_title(f"Perbandingan {metric_label}", fontsize=13, fontweight="bold", pad=12)
    ax.set_xlabel("Skenario Pengujian", fontsize=11, labelpad=8)
    ax.set_ylabel(metric_label, fontsize=11, labelpad=8)
    ax.legend(title="Server & Worker", frameon=True, bbox_to_anchor=(1.02, 1), loc='upper left')
    add_labels_bar(ax, suffix)
    plt.tight_layout()
    out_path = os.path.join(DATA_DIR, filename)
    fig.savefig(out_path, dpi=300)
    fig.savefig(os.path.join(REPORT_DIR, filename), dpi=300)
    plt.close(fig)
    print(f"  [OK] Tersimpan: {filename}", flush=True)

print("Membuat grafik ringkasan bar chart...", flush=True)
plot_overview_bar("throughput_rps", "Throughput (RPS)", "throughput_comparison.png")
plot_overview_bar("latency_avg_ms", "Rata-rata Latensi (ms)", "latency_avg_comparison.png", suffix=" ms")
plot_overview_bar("latency_p95_ms", "Latensi Persentil 95 (ms)", "latency_p95_comparison.png", suffix=" ms")
plot_overview_bar("latency_p99_ms", "Latensi Persentil 99 (ms)", "latency_p99_comparison.png", suffix=" ms")
plot_overview_bar("cpu_avg_pct", "Penggunaan CPU (%)", "cpu_avg_pct_comparison.png", suffix="%")
plot_overview_bar("mem_avg_mb", "Penggunaan RAM (MB)", "mem_avg_comparison.png", suffix=" MB")

# -------------------------------------------------------------
# 2. GRAFIK SKALABILITAS WORKER (LINE CHART KURVA SCALING)
# -------------------------------------------------------------
# Dijalankan jika sudah ada lebih dari 1 variasi worker (misal 2, 4, 8)
if len(worker_values) > 1:
    print("Membuat kurva skalabilitas multi-worker...", flush=True)
    def plot_scaling_curves(metric_col, metric_label, filename, unit=""):
        fig, axes = plt.subplots(2, 2, figsize=(13, 9), sharex=True)
        axes = axes.flatten()

        for idx, scen in enumerate(scenario_order):
            ax = axes[idx]
            scen_df = df[df["scenario"] == scen]
            if scen_df.empty:
                continue
                
            mean_df = scen_df.groupby(["server", "workers"])[metric_col].mean().reset_index()

            for srv in ["frankenphp", "roadrunner"]:
                sub = mean_df[mean_df["server"] == srv].sort_values("workers")
                if not sub.empty:
                    ax.plot(
                        sub["workers"], 
                        sub[metric_col], 
                        marker=markers.get(srv, "o"), 
                        linewidth=2.5, 
                        markersize=8, 
                        color=colors.get(srv, "#333333"), 
                        label=srv.capitalize()
                    )
                    for _, row in sub.iterrows():
                        ax.annotate(
                            f"{row[metric_col]:.1f}{unit}",
                            (row["workers"], row[metric_col]),
                            textcoords="offset points",
                            xytext=(0, 7),
                            ha='center',
                            fontsize=8,
                            fontweight='bold',
                            color=colors.get(srv, "#333333")
                        )

            ax.set_title(f"Skenario: {scen.upper()}", fontsize=11, fontweight="bold", pad=8)
            ax.set_ylabel(f"{metric_label}", fontsize=10)
            ax.set_xlabel("Jumlah Worker", fontsize=10)
            ax.set_xticks(worker_values)
            ax.legend(title="Server", frameon=True)
            ax.grid(True, linestyle="--", alpha=0.6)

        fig.suptitle(f"Kurva Skalabilitas Worker: {metric_label}", fontsize=14, fontweight="bold", y=0.98)
        plt.tight_layout(rect=[0, 0, 1, 0.96])
        out_path = os.path.join(DATA_DIR, filename)
        fig.savefig(out_path, dpi=300)
        fig.savefig(os.path.join(REPORT_DIR, filename), dpi=300)
        plt.close(fig)
        print(f"  [OK] Tersimpan kurva: {filename}", flush=True)

    plot_scaling_curves("throughput_rps", "Throughput (RPS)", "scaling_throughput.png")
    plot_scaling_curves("latency_avg_ms", "Rata-rata Latensi (ms)", "scaling_latency_avg.png", unit=" ms")
    plot_scaling_curves("latency_p95_ms", "Latensi P95 (ms)", "scaling_latency_p95.png", unit=" ms")
    plot_scaling_curves("latency_p99_ms", "Latensi P99 (ms)", "scaling_latency_p99.png", unit=" ms")
    plot_scaling_curves("cpu_avg_pct", "Rata-rata CPU (%)", "scaling_cpu_avg.png", unit="%")
    plot_scaling_curves("mem_avg_mb", "Rata-rata Memori (MB)", "scaling_mem_avg.png", unit=" MB")
else:
    print("Info: Baru terdapat 1 variasi worker (4 worker). Kurva skalabilitas (line chart) akan otomatis digenerate begitu worker 2 dan 8 selesai diuji.", flush=True)

print("\nVisualisasi selesai dibuat!", flush=True)
