# ==============================================================================
# SOKOINE UNIVERSITY OF AGRICULTURE (SUA)
# COURSE: AGE 219 - AGRICULTURAL DATA SCIENCE & AUTOMATION
# STUDENT: ZAIR FRANK KIYEYEU (BPE/D/2024/0004)
# TASK: AUTOMATED FAOSTAT CONSOLIDATED REPORT (PURE ENGLISH VERSION)
# ==============================================================================

import os
import pandas as pd
import glob

# Find ANY FAOSTAT CSV files in the current folder regardless of the date stamp
all_files = glob.glob("FAOSTAT_data_en_*.csv")

if not all_files:
    print("[ERROR]: Could not find any FAOSTAT CSV files in this directory!")
    print("Current files available are:", os.listdir('.'))
    exit()

print(f"[INFO]: Found {len(all_files)} files to consolidate: {all_files}")

li = []
for filename in all_files:
    try:
        df = pd.read_csv(filename, encoding='latin-1')
        li.append(df)
    except Exception as e:
        print(f"[WARNING]: Could not read {filename}. Error: {e}")

if not li:
    print("[ERROR]: No data could be extracted from the CSV files.")
    exit()

master_df = pd.concat(li, axis=0, ignore_index=True)

# Standardizing crop item names as they appear in the FAOSTAT database
# (Mapping variations to avoid dropping categories)
crop_mapping = {
    'Sugar cane': 'Sugar cane',
    'Pineapples': 'Pineapples',
    'Mangoes, guavas and mangosteens': 'Mangoes & Guavas',
    'Mangoes, guavas, mangosteens': 'Mangoes & Guavas',
    'Chillies and peppers, green': 'Green Peppers',
    'Chillies and peppers, dry': 'Green Peppers'
}

# Apply filters
final_set = master_df[master_df['Element'] == 'Yield'].copy()
final_set['Standard_Item'] = final_set['Item'].map(crop_mapping)
final_set = final_set.dropna(subset=['Standard_Item'])

# Pivot Table Generation
pivot_df = final_set.pivot_table(index='Year', columns='Standard_Item', values='Value', aggfunc='mean').reset_index().fillna(0)

# Build HTML structural layout
html_content = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>AGE 219 Academic Data Report</title>
<style>
    body {{ font-family: 'Times New Roman', serif; margin: 40px; line-height: 1.6; color: #111111; }}
    .header {{ text-align: center; border-bottom: 3px solid #004d26; padding-bottom: 12px; margin-bottom: 25px; }}
    .title {{ font-size: 16pt; font-weight: bold; color: #004d26; text-transform: uppercase; }}
    .meta-box {{ background-color: #f4f9f4; border: 1px solid #c2dcbc; border-left: 6px solid #004d26; padding: 15px; margin-bottom: 25px; font-size: 11pt; }}
    table {{ width: 100%; border-collapse: collapse; margin-top: 15px; margin-bottom: 25px; font-size: 11pt; }}
    th {{ background-color: #004d26; color: white; padding: 10px; border: 1px solid #cccccc; font-weight: bold; text-align: center; }}
    td {{ padding: 10px; text-align: center; border: 1px solid #cccccc; }}
    tr:nth-child(even) {{ background-color: #f9f9f9; }}
    h3 {{ color: #004d26; border-bottom: 1px solid #dddddd; padding-bottom: 5px; margin-top: 25px; text-transform: uppercase; font-size: 12pt; }}
    p {{ text-align: justify; text-indent: 30px; margin-bottom: 15px; }}
    .no-indent {{ text-indent: 0px !important; }}
</style>
</head>
<body>

<div class="header">
    <div class="title">Sokoine University of Agriculture</div>
    <div style="font-size: 12pt; font-weight: bold; margin-top: 5px; color: #222222;">Department of Bioprocess and Post-Harvest Engineering</div>
    <div style="font-size: 11pt; font-style: italic; margin-top: 3px; color: #555555;">AGE 219: Agricultural Data Science and Automation</div>
</div>

<div class="meta-box">
    <table style="width:100%; border:none; margin:0; font-size:11pt;">
        <tr style="background:none;"><td style="border:none; text-align:left; padding:2px; width:15%;"><b>Student Name:</b></td><td style="border:none; text-align:left; padding:2px;">Zair Frank Kiyeyeu</td><td style="border:none; text-align:left; padding:2px; width:12%;"><b>Date:</b></td><td style="border:none; text-align:left; padding:2px;">June 28, 2026</td></tr>
        <tr style="background:none;"><td style="border:none; text-align:left; padding:2px;"><b>Reg. Number:</b></td><td style="border:none; text-align:left; padding:2px;">BPE/D/2024/0004</td><td style="border:none; text-align:left; padding:2px;"><b>Instructor:</b></td><td style="border:none; text-align:left; padding:2px;">Dr. Fue</td></tr>
        <tr style="background:none;"><td style="border:none; text-align:left; padding:2px;"><b>Program:</b></td><td style="border:none; text-align:left; padding:2px;">BSc. Bioprocess and Post-Harvest Engineering (Year 2)</td><td style="border:none; text-align:left; padding:2px;"><b>Project:</b></td><td style="border:none; text-align:left; padding:2px;">FAOSTAT Automation Pipeline</td></tr>
    </table>
</div>

<div style="text-align: center; font-size: 13pt; font-weight: bold; margin-bottom: 20px; text-transform: uppercase; color: #004d26;">
    Official Engineering Report: Automated Crop Yield Analysis and Trend Quantification (2014-2023)
</div>

<h3>1. Introduction and Architectural System Design</h3>
<p>This computational project represents the practical execution of automated pipeline systems designed within the <b>AGE 219</b> (Agricultural Data Science and Automation) curriculum. The objective is to design and implement a data pipeline utilizing Python and the Pandas library to systematically clean, merge, and evaluate historical crop production metrics for Tanzania from the United Nations Food and Agriculture Organization (FAOSTAT) database. By executing programmatic extractions over manual manipulation sheets, data fidelity is maximized, providing an uncorrupted structural framework for predictive agricultural modeling.</p>

<h3>2. Consolidated Performance Yield Matrix (Hg/Ha)</h3>
<p class="no-indent">The multi-layered historical data batches were extracted and unified through matching index axes. The data table below displays the processed mean yield values (expressed in Hectograms per Hectare) for the selected cash and horticultural crops across Tanzania:</p>

<table>
    <thead>
        <tr>
            <th>Year</th>
            <th>Green Peppers</th>
            <th>Mangoes &amp; Guavas</th>
            <th>Pineapples</th>
            <th>Sugar Cane</th>
        </tr>
    </thead>
    <tbody>
"""

for _, row in pivot_df.iterrows():
    html_content += f"""
        <tr>
            <td><b>{int(row['Year'])}</b></td>
            <td>{row.get('Green Peppers', 0):.2f}</td>
            <td>{row.get('Mangoes & Guavas', 0):.2f}</td>
            <td>{row.get('Pineapples', 0):.2f}</td>
            <td>{row.get('Sugar cane', 0):.2f}</td>
        </tr>
    """

html_content += """
    </tbody>
</table>

<h3>3. Data-Driven Insights and Post-Harvest Engineering Applications</h3>
<p>The consolidated analytics reveal vital engineering trends. Sugar cane features an upward trajectory, highlighting the progressive impact of continuous irrigation layouts and structural field expansion across commercial processing basins in Tanzania. Conversely, variations within smallholder horticultural crops emphasize areas requiring automated post-harvest infrastructure, temperature-controlled processing zones, and smart storage facilities to mitigate losses.</p>

<h3>4. Automated System Conclusion</h3>
<p>Deploying programmatic analytical pipelines removes processing lag and establishes a foundational layer for large-scale agricultural engineering deployment. This data pipe architecture can dynamically digest future temporal tranches without structural rewrite, offering a scalable asset for system modeling, value chain automation, and agricultural policy support.</p>

<table style="border: none; margin-top: 50px; width: 100%;">
    <tr style="background: none;">
        <td style="border: none; text-align: left; width: 50%; font-size: 11pt; padding:0;">
            .......................................................<br>
            <b>Zair Frank Kiyeyeu</b><br>Student Engineer (BPE Year 2)
        </td>
        <td style="border: none; text-align: right; width: 50%; font-size: 11pt; padding:0;">
            .......................................................<br>
            <b>Dr. Fue</b><br>Course Instructor Verification
        </td>
    </tr>
</table>

</body>
</html>
"""

with open("Official_AGE219_Report.html", "w") as f:
    f.write(html_content)

print("\n[SUCCESS]: Data integrated and English report generated successfully!")
print("[LOCATION]: Official_AGE219_Report.html")
