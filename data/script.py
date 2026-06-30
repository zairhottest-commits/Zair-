# ==============================================================================
# SOKOINE UNIVERSITY OF AGRICULTURE (SUA)
# DEPARTMENT OF AGRICULTURAL ENGINEERING
# COURSE: AGE 219 - AGRICULTURAL DATA SCIENCE & AUTOMATION
# SUPERVISOR: DR. KADEGHE FUE
# DATE: JUNE 25, 2026
# TASK COMPLETED TODAY: Automatically load, merge, and clean 10 raw FAOSTAT CSV files 
#                       for Tanzania, aggregate crop yields, and export a unified report.
# ==============================================================================

import os
import pandas as pd

# Define data directory containing raw FAOSTAT CSVs
data_dir = "data"
all_files = []

print("--- [AGE219] DR. FUE DATA PIPELINE: LOADING FILES ---")

# 1. Loop through data directory and read CSV files
for file_name in os.listdir(data_dir):
    # Process only raw FAOSTAT CSV files and ignore previous summaries
    if file_name.endswith(".csv") and file_name != "faostat_summary_report.csv":
        file_path = os.path.join(data_dir, file_name)
        df = pd.read_csv(file_path)
        all_files.append(df)

# 2. Concatenate all loaded files into a single master DataFrame
master_data = pd.concat(all_files, ignore_index=True)
print(f"[SUCCESS]: Total integrated records loaded: {len(master_data)} rows.")

# 3. Data Processing & Aggregation (Group by Crop Item)
# Compute Average, Maximum, and Minimum Yield values for each crop
summary_report = master_data.groupby('Item')['Value'].agg(['mean', 'max', 'min']).reset_index()

# Rename columns professionally for the final output
summary_report.columns = ['Crop Item', 'Average Yield (kg/ha)', 'Max Yield (kg/ha)', 'Min Yield (kg/ha)']

# Sort data descending based on the highest average yield
summary_report = summary_report.sort_values(by='Average Yield (kg/ha)', ascending=False)

# 4. Export results to an output CSV file for Dr. Fue's review
output_filename = os.path.join(data_dir, "faostat_summary_report.csv")
summary_report.to_csv(output_filename, index=False)

print(f"[EXPORT]: Summary metrics saved successfully to: {output_filename}")
print("\n--- TOP 10 HIGH-YIELDING CROPS IN TANZANIA ---")
print(summary_report.head(10).to_string(index=False))
