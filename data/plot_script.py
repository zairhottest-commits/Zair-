# ==============================================================================
# SOKOINE UNIVERSITY OF AGRICULTURE (SUA)
# COURSE: AGE 219 - AGRICULTURAL DATA SCIENCE & AUTOMATION
# DATE: JUNE 25, 2026
# TASK: HIGH-PERFORMANCE TREND VISUALIZATION USING PANDAS INTERNAL ENGINE
# ==============================================================================

import os
import pandas as pd

data_dir = "data"
all_files = []

print("--- [AGE219] DR. FUE DATA PIPELINE: GENERATING TREND GRAPH ---")

# 1. Load and merge files
for file_name in os.listdir(data_dir):
    if file_name.endswith(".csv") and "summary" not in file_name and "trends" not in file_name:
        all_files.append(pd.read_csv(os.path.join(data_dir, file_name)))

master_data = pd.concat(all_files, ignore_index=True)

# 2. Filter top 5 crops to keep the trend clean and readable
top_crops = master_data.groupby('Item')['Value'].mean().sort_values(ascending=False).head(5).index
filtered_data = master_data[master_data['Item'].isin(top_crops)]

# 3. Pivot the data: Years as Rows, Crops as Columns
yearly_trend = filtered_data.groupby(['Year', 'Item'])['Value'].mean().unstack()

# 4. Save the raw trend figures to a professional CSV backup
trend_csv_path = os.path.join(data_dir, "crop_yield_trends.csv")
yearly_trend.to_csv(trend_csv_path)
print(f"[SUCCESS]: Raw trend matrix saved to: {trend_csv_path}")

print("\n--- TANZANIA CROP YIELD TRENDS MATRIX (2013-2026) ---")
print(yearly_trend.round(2))
print("-----------------------------------------------------")
