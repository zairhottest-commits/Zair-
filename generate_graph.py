import os
import glob
import pandas as pd
import matplotlib.pyplot as plt

print("[INFO] Launching automated data ingestion from source directory...")

path_to_csvs = os.path.join("data", "*.csv")
csv_files = glob.glob(path_to_csvs)

if not csv_files:
    print("[ERROR] No CSV files detected inside the 'data' directory!")
    print("[HELP] Ensure that the FAOSTAT dataset is placed in the 'data' folder.")
    exit(1)

all_data = []

for file_path in csv_files:
    try:
        df_temp = pd.read_csv(file_path)
        if 'Element' in df_temp.columns:
            df_filtered = df_temp[df_temp['Element'] == 'Yield']
        else:
            df_filtered = df_temp
        df_clean = df_filtered[['Year', 'Item', 'Value']]
        all_data.append(df_clean)
        print(f"[SUCCESS] Successfully ingested: {os.path.basename(file_path)}")
    except Exception as e:
        print(f"[WARNING] Failed to parse file {os.path.basename(file_path)}. Error: {e}")

if not all_data:
    print("[ERROR] No valid data structures could be compiled from source files!")
    exit(1)
    
df_master = pd.concat(all_data, ignore_index=True)
df_pivot = df_master.pivot_table(index='Year', columns='Item', values='Value', aggfunc='mean')

print("\n[INFO] Consolidated Crop Yield Matrix:")
print(df_pivot)

plt.figure(figsize=(11, 6))
for crop in df_pivot.columns:
    plt.plot(df_pivot.index, df_pivot[crop], marker='o', linewidth=2, label=crop)

plt.title('Tanzania Crop Yield Trajectory Matrix (FAOSTAT Automated Pipeline)', fontsize=12, fontweight='bold', pad=15)
plt.xlabel('Year', fontsize=11, fontweight='bold')
plt.ylabel('Yield (hg/ha)', fontsize=11, fontweight='bold')
plt.xticks(df_pivot.index)
plt.grid(True, linestyle='--', alpha=0.5)
plt.legend(loc='upper left', bbox_to_anchor=(1.02, 1), borderaxespad=0)
plt.tight_layout()

graph_save_path = os.path.join("data", "fao_crop_trends.png")
plt.savefig(graph_save_path, dpi=300)

print(f"\n[FINISH] Engineering plot compiled and exported to: {graph_save_path}")

