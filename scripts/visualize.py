import os
import pandas as pd
import numpy as np

try:
    import matplotlib.pyplot as plt
    import seaborn as sns
except ImportError:
    print("\n[PERINGATAN] Dependensi matplotlib dan seaborn diperlukan untuk membuat grafik.")
    print("Silakan install dependensi terlebih dahulu dengan menjalankan:")
    print(">>> pip install matplotlib seaborn\n")
    exit(1)

# Ensure the output directory exists
DATA_DIR = "./data"
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

# Load data
csv_path = os.path.join(DATA_DIR, "aggregated_results.csv")
if not os.path.exists(csv_path):
    print(f"Error: File {csv_path} tidak ditemukan. Harap jalankan scripts/aggregate.py terlebih dahulu.")
    exit(1)

df = pd.read_csv(csv_path)

# Calculate mean of all metrics grouped by scenario and server
summary_df = df.groupby(["scenario", "server"]).mean().reset_index()

# Define scenario order
scenario_order = ["steady-100", "steady-500", "steady-1000", "burst"]
summary_df["scenario"] = pd.Categorical(summary_df["scenario"], categories=scenario_order, ordered=True)
summary_df = summary_df.sort_values(["scenario", "server"])

# Set style
sns.set_theme(style="whitegrid")
plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.sans-serif': ['Arial', 'Liberation Sans', 'DejaVu Sans'],
    'axes.edgecolor': '#cccccc',
    'axes.linewidth': 0.8
})

colors = {
    "frankenphp": "#7A52B3",  # Deep Purple/Amethyst
    "roadrunner": "#00B4D8"   # Bright Blue/Teal
}

# Function to add value labels on top of the bars
def add_labels(ax, suffix=""):
    for p in ax.patches:
        height = p.get_height()
        if height > 0:
            ax.annotate(f'{height:.2f}{suffix}',
                        xy=(p.get_x() + p.get_width() / 2, height),
                        xytext=(0, 3),  # 3 points vertical offset
                        textcoords="offset points",
                        ha='center', va='bottom', fontsize=9, fontweight='semibold')

# 1. Chart: Throughput (RPS)
fig, ax = plt.subplots(figsize=(10, 6))
sns.barplot(
    data=summary_df, 
    x="scenario", 
    y="throughput_rps", 
    hue="server", 
    palette=colors,
    edgecolor="black",
    linewidth=0.5,
    ax=ax
)
ax.set_title("Perbandingan Throughput (Requests per Second)", fontsize=14, fontweight="bold", pad=15)
ax.set_xlabel("Skenario Pengujian", fontsize=12, labelpad=10)
ax.set_ylabel("Rata-rata Throughput (RPS)", fontsize=12, labelpad=10)
ax.legend(title="Web Server", frameon=True)
add_labels(ax)
plt.tight_layout()
fig.savefig(os.path.join(DATA_DIR, "throughput_comparison.png"), dpi=300)
plt.close(fig)

# 2. Chart: Average Latency (ms)
fig, ax = plt.subplots(figsize=(10, 6))
sns.barplot(
    data=summary_df, 
    x="scenario", 
    y="latency_avg_ms", 
    hue="server", 
    palette=colors,
    edgecolor="black",
    linewidth=0.5,
    ax=ax
)
ax.set_title("Perbandingan Rata-rata Latensi (Response Time)", fontsize=14, fontweight="bold", pad=15)
ax.set_xlabel("Skenario Pengujian", fontsize=12, labelpad=10)
ax.set_ylabel("Rata-rata Latensi (ms)", fontsize=12, labelpad=10)
ax.legend(title="Web Server", frameon=True)
add_labels(ax, " ms")
plt.tight_layout()
fig.savefig(os.path.join(DATA_DIR, "latency_avg_comparison.png"), dpi=300)
plt.close(fig)

# 3. Chart: P95 Latency (ms)
fig, ax = plt.subplots(figsize=(10, 6))
sns.barplot(
    data=summary_df, 
    x="scenario", 
    y="latency_p95_ms", 
    hue="server", 
    palette=colors,
    edgecolor="black",
    linewidth=0.5,
    ax=ax
)
ax.set_title("Perbandingan Latensi Persentil 95 (P95 Response Time)", fontsize=14, fontweight="bold", pad=15)
ax.set_xlabel("Skenario Pengujian", fontsize=12, labelpad=10)
ax.set_ylabel("Latensi P95 (ms)", fontsize=12, labelpad=10)
ax.legend(title="Web Server", frameon=True)
add_labels(ax, " ms")
plt.tight_layout()
fig.savefig(os.path.join(DATA_DIR, "latency_p95_comparison.png"), dpi=300)
plt.close(fig)

# 3b. Chart: P99 Latency (ms)
fig, ax = plt.subplots(figsize=(10, 6))
sns.barplot(
    data=summary_df, 
    x="scenario", 
    y="latency_p99_ms", 
    hue="server", 
    palette=colors,
    edgecolor="black",
    linewidth=0.5,
    ax=ax
)
ax.set_title("Perbandingan Latensi Persentil 99 (P99 Response Time)", fontsize=14, fontweight="bold", pad=15)
ax.set_xlabel("Skenario Pengujian", fontsize=12, labelpad=10)
ax.set_ylabel("Latensi P99 (ms)", fontsize=12, labelpad=10)
ax.legend(title="Web Server", frameon=True)
add_labels(ax, " ms")
plt.tight_layout()
fig.savefig(os.path.join(DATA_DIR, "latency_p99_comparison.png"), dpi=300)
plt.close(fig)

# 4. Chart: CPU Usage (%)
fig, ax = plt.subplots(figsize=(10, 6))
sns.barplot(
    data=summary_df, 
    x="scenario", 
    y="cpu_avg_pct", 
    hue="server", 
    palette=colors,
    edgecolor="black",
    linewidth=0.5,
    ax=ax
)
ax.set_title("Perbandingan Rata-rata Penggunaan CPU", fontsize=14, fontweight="bold", pad=15)
ax.set_xlabel("Skenario Pengujian", fontsize=12, labelpad=10)
ax.set_ylabel("Rata-rata Penggunaan CPU (%)", fontsize=12, labelpad=10)
ax.legend(title="Web Server", frameon=True)
add_labels(ax, "%")
plt.tight_layout()
fig.savefig(os.path.join(DATA_DIR, "cpu_avg_comparison.png"), dpi=300)
plt.close(fig)

# 5. Chart: Memory Usage (MB)
fig, ax = plt.subplots(figsize=(10, 6))
sns.barplot(
    data=summary_df, 
    x="scenario", 
    y="mem_avg_mb", 
    hue="server", 
    palette=colors,
    edgecolor="black",
    linewidth=0.5,
    ax=ax
)
ax.set_title("Perbandingan Rata-rata Penggunaan Memori (RAM)", fontsize=14, fontweight="bold", pad=15)
ax.set_xlabel("Skenario Pengujian", fontsize=12, labelpad=10)
ax.set_ylabel("Rata-rata Penggunaan RAM (MB)", fontsize=12, labelpad=10)
ax.legend(title="Web Server", frameon=True)
add_labels(ax, " MB")
plt.tight_layout()
fig.savefig(os.path.join(DATA_DIR, "mem_avg_comparison.png"), dpi=300)
plt.close(fig)

print("Visualisasi berhasil dibuat!")
print("File tersimpan di:")
print("- ./data/throughput_comparison.png")
print("- ./data/latency_avg_comparison.png")
print("- ./data/latency_p95_comparison.png")
print("- ./data/latency_p99_comparison.png")
print("- ./data/cpu_avg_comparison.png")
print("- ./data/mem_avg_comparison.png")
