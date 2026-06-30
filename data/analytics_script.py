# ==============================================================================
# SOKOINE UNIVERSITY OF AGRICULTURE (SUA)
# COURSE: AGE 219 - AGRICULTURAL DATA SCIENCE & AUTOMATION
# TAREHE: 26 JUNI 2026
# TASK: AUTOMATED CROP YIELD INSIGHTS & STATISTICAL INTERPRETATION
# ==============================================================================

import pandas as pd
import os

csv_path = "data/crop_yield_trends.csv"

if not os.path.exists(csv_path):
    print("[ERROR]: Faili la data halipatikani! Run plot_script.py kwanza.")
    exit()

# Load data
df = pd.read_csv(csv_path, index_col='Year')

print("=== [AGE 219] AUTOMATED AGRICULTURAL DATA INTERPRETATION ===")
print("------------------------------------------------------------")

# 1. Kupata Mwaka wa Dhahabu (Mwaka wenye uzalishaji mkubwa wa jumla)
total_yearly = df.sum(axis=1)
best_year = total_yearly.idxmax()
print(f"[*] MWAKA WA DHAHABU (Mavuno ya Juu Zaidi Kitaifa): {best_year}")

print("\n[*] UCHAMBUZI WA KILA ZAO (Peak Production & Growth Rate):")
print("------------------------------------------------------------")

for crop in df.columns:
    # Mwaka wenye uzalishaji wa juu kwa zao husika
    peak_year = df[crop].idxmax()
    peak_value = df[crop].max()
    
    # Kasi ya ukuaji (Growth Rate kutoka 2014 hadi 2023)
    val_2014 = df.loc[2014, crop]
    val_2023 = df.loc[2023, crop]
    growth_rate = ((val_2023 - val_2014) / val_2014) * 100
    
    status = "Inakua kwa kasi (Growth)" if growth_rate > 0 else "Inashuka (Decline)"
    
    print(f"-> Zao: {crop}")
    print(f"   - Mwaka wa kilele: {peak_year} (Mavuno: {peak_value:.2f})")
    print(f"   - Mwenendo tangu 2014 hadi 2023: {growth_rate:.2f}% [{status}]")
    print("-" * 40)

