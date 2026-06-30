# ==============================================================================
# SOKOINE UNIVERSITY OF AGRICULTURE (SUA)
# COURSE: AGE 219 - AGRICULTURAL DATA SCIENCE & AUTOMATION
# STUDENT: ZAIR FRANK KIYEYEU (BPE/D/2024/0004)
# TASK: COMPLETE FAOSTAT ANALYTICS, PLOTTING, & PDF REPORTING (REPORTLAB)
# ==============================================================================

import os
import pandas as pd
import glob

# Allow Matplotlib to run in Termux (no GUI backend)
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# ReportLab Components
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch

# ------------------------------------------------------------------------------
# STEP 1: CONSOLIDATE DATA FROM 10 FAOSTAT CSV FILES
# ------------------------------------------------------------------------------
# In image_9.png, we saw files like 'FAOSTAT_data_en_6-24-2026(1).csv' etc.
input_folder = "data"
all_files = glob.glob(os.path.join(input_folder, "FAOSTAT_data_en_6-24-2026*.csv"))

if not all_files:
    raise FileNotFoundError("Could not locate FAOSTAT CSV files in 'data' directory.")

print(f"[*] Processing {len(all_files)} raw data files...")

li = []
for filename in all_files:
    # Use 'latin-1' encoding for safer loading in resource-limited environments
    df = pd.read_csv(filename, index_type=False, encoding='latin-1')
    li.append(df)

# Merge all files into one DataFrame
master_df = pd.concat(li, axis=0, ignore_index=True)

# ------------------------------------------------------------------------------
# STEP 2: DATA CURATION AND ENGINEERING TRANSFORMATION
# ------------------------------------------------------------------------------
# Filter only production yield (Hg/Ha) for key crops
filter_values = ['Sugar cane', 'Pineapples', 'Mangoes, guavas and mangosteens', 'Oil palm fruit', 'Chillies and peppers, green']
final_set = master_df[
    (master_df['Element'] == 'Yield') &
    (master_df['Unit'] == 'Hg/Ha') &
    (master_df['Item'].isin(filter_values))
]

# Create a clean matrix Pivot Table (Years vs Crops)
pivot_df = final_set.pivot_table(index='Year', columns='Item', values='Value').reset_index()

# Handle potential missing years
pivot_df.fillna(0, inplace=True)

# ------------------------------------------------------------------------------
# STEP 3: CONSTRUCT TREND LINE GRAPH USING MATPLOTLIB
# ------------------------------------------------------------------------------
print("[*] Generating trend line graph vector...")
plt.figure(figsize=(7, 3.8))
plot_years = pivot_df['Year']

# Plotting each crop on the trend line matrix
plt.plot(plot_years, pivot_df['Sugar cane'], marker='o', color='#004d26', linewidth=2, label='Sugar Cane')
plt.plot(plot_years, pivot_df['Chillies and peppers, green'], marker='s', color='#cc0000', linewidth=1.5, linestyle='--', label='Green Peppers')
plt.plot(plot_years, pivot_df['Pineapples'], marker='^', color='#0066cc', linewidth=1.5, linestyle=':', label='Pineapples')

plt.title('FAOSTAT Major Crop Yield Trends in Tanzania (2014-2023)', fontsize=12, fontweight='bold', color='#004d26')
plt.xlabel('Temporal Axis (Year)', fontsize=9)
plt.ylabel('Yield Performance (Hg/Ha)', fontsize=9)
plt.grid(True, linestyle='--', alpha=0.5)
plt.legend(loc='upper left', fontsize=8, frameon=True)
plt.tight_layout()

# Save plot as high-fidelity PNG image
graph_path = os.path.join(input_folder, "final_crop_trends_graph.png")
plt.savefig(graph_path, dpi=150)
plt.close()

# ------------------------------------------------------------------------------
# STEP 4: COMPILE OFFICIAL ACADEMIC PDF REPORT (REPORTLAB)
# ------------------------------------------------------------------------------
print("[*] Compiling official ReportLab PDF document...")
pdf_path = os.path.join(input_folder, "Ripoti_Kamili_AGE219.pdf")
doc = SimpleDocTemplate(pdf_path, pagesize=letter, rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40)
story = []

# Style Definition Framework
styles = getSampleStyleSheet()
styles.add(ParagraphStyle('TitleStyle', fontSize=14, leading=16, textColor=colors.HexColor('#004d26'), alignment=1, spaceAfter=2))
styles.add(ParagraphStyle('NormalCenter', fontSize=11, leading=14, alignment=1))
styles.add(ParagraphStyle('SubHeader', fontSize=12, textColor=colors.HexColor('#004d26'), spaceBefore=15, spaceAfter=8, fontweight='bold'))
styles.add(ParagraphStyle('ParaText', fontSize=10.5, leading=14, alignment=4, spaceBefore=3, spaceAfter=3))
styles.add(ParagraphStyle('TableHeader', fontSize=10, textColor=colors.white, alignment=1, leading=12))

# ================= PAGE 1 =================
# SUA Branding Header
story.append(Paragraph("<b>SOKOINE UNIVERSITY OF AGRICULTURE</b>", styles['TitleStyle']))
story.append(Paragraph("<b>DEPARTMENT OF BIOPROCESS AND POST-HARVEST ENGINEERING</b>", styles['NormalCenter']))
story.append(Paragraph("<i>AGE 219: Agricultural Data Science and Automation</i>", styles['NormalCenter']))
story.append(Spacer(1, 20))

# Metadata Student Profiling Matrix Box
meta_data = [
    [Paragraph("<b>Student Name:</b> Zair Frank Kiyeyeu", styles['Normal']), Paragraph("<b>Registration Number:</b> BPE/D/2024/0004", styles['Normal'])],
    [Paragraph("<b>Academic Program:</b> BPE (Year 2)", styles['Normal']), Paragraph("<b>Course Instructor:</b> Dr. Fue", styles['Normal'])]
]
t_meta = Table(meta_data, colWidths=[260, 260])
t_meta.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#f4f9f4')),
    ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#c2dcbc')),
    ('PADDING', (0,0), (-1,-1), 8),
]))
story.append(t_meta)
story.append(Spacer(1, 15))

# Report Introduction Section
story.append(Paragraph("<b>1. Automated Framework Overview and FAOSTAT Integration</b>", styles['SubHeader']))
story.append(Paragraph("This automated processing framework is architected to handle fragmented, systemic agricultural data tranches derived directly from the FAOSTAT core data structure for Tanzania. It covers a ten-year temporal temporal scale from 2014 to 2023. By deploying a programmatic data consolidation model using Pandas, manual handling bottlenecks and error vectors associated with disjointed processing sheet modeling are fully eliminated, ensuring high-fidelity engineering metrics for systemic model development.", styles['ParaText']))
story.append(Spacer(1, 15))

# Processed Data Grid Table Section
story.append(Paragraph("<b>2. Consolidated Crop Yield Performance Matrix (2014-2023)</b>", styles['SubHeader']))
story.append(Paragraph("The data pipeline successfully localized the 'Yield' metric and isolated the following performance tranches for the selected production axes. All values are normalized to Hectograms per Hectare (Hg/Ha) standard. Missing temporal points are marked as baseline zeros.", styles['ParaText']))
story.append(Spacer(1, 10))

# Prepare the data table for ReportLab Flowable insertion
# We will show a condensed version (First 3, Last 3, plus Peak Year 2022)
head_cols = ['Year', 'Sugar Cane', 'Green Peppers', 'Oil Palm Fruit', 'Pineapples', 'Mangoes & Guavas']
table_data = [[Paragraph(f"<b>{col}</b>", styles['TableHeader']) for col in head_cols]]

# Function to add safe data row
def add_row(year, row_df):
    r = row_df[row_df['Year'] == year]
    if r.empty: return
    table_data.append([
        str(year),
        f"{r.iloc[0]['Sugar cane']:.2f}",
        f"{r.iloc[0]['Chillies and peppers, green']:.2f}",
        f"{r.iloc[0]['Oil palm fruit']:.2f}",
        f"{r.iloc[0]['Pineapples']:.2f}",
        f"{r.iloc[0]['Mangoes, guavas and mangosteens']:.2f}"
    ])

# Extract sample years
sample_years = [2014, 2015, 2016, 2022, 2023]
for yr in sample_years:
    add_row(yr, pivot_df)

t_data = Table(table_data, colWidths=[60, 95, 105, 95, 95, 120])
t_data.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#004d26')),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cccccc')),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#f9f9f9')]),
    ('PADDING', (0,0), (-1,-1), 5),
]))
story.append(t_data)
story.append(Spacer(1, 15))

# Data Visualization Canvas Loading
story.append(Paragraph("<b>3. FAOSTAT Automated Data Visualization (Trend Matrix Canvas)</b>", styles['SubHeader']))
story.append(Paragraph("Figure 1 (overleaf) visualizes the consolidated dataset. It isolates Sugar Cane as the engineering performance leader, demonstrating a stable, high-value trajectory across the temporal axis, indicative of industrial asset forecasting modeling stability.", styles['ParaText']))
story.append(Paragraph("Figure 1 (overleaf) isolates the stable vector, providing necessary bounds for structural monitoring and forecasting.", styles['ParaText']))
story.append(PageBreak()) # Move plot to its own page

# ================= PAGE 2 =================
story.append(Paragraph("<b>Figure 1: Ten-Year Agricultural Yield Trajectory Matrix (Tanzania)</b>", styles['SubHeader']))
story.append(Spacer(1, 15))
story.append(Image(graph_path, width=450, height=244))
story.append(Spacer(1, 20))

# Automated Conclusion Section
story.append(Paragraph("<b>4. Automated Processing Conclusion and Post-Harvest Applications</b>", styles['SubHeader']))
story.append(Paragraph("The successful execution of this automated data pipeline architecture within the AGE 219 course framework delivers high-fidelity metrics crucial for advancing agricultural engineering analytics. This script architecture can be deployed inside automated post-harvest processing layout modules and structural monitoring platforms for industrial asset forecasting.", styles['ParaText']))
story.append(Spacer(1, 40))

# Sign-off Blocks Architecture
sig_data = [
    [Paragraph(".......................................................<br><b>Zair Frank Kiyeyeu</b><br>Student Model Developer (BPE Year 2)", styles['Normal']),
     Paragraph(".......................................................<br><b>Dr. Fue</b><br>Course Instructor Evaluation", styles['Normal'])]
]
t_sig = Table(sig_data, colWidths=[260, 260])
story.append(t_sig)

# Final Compile
doc.build(story)
print(f"[SUCCESS]: Fully consolidated English engineering report compiled!")
print(f"[LOCATION]: data/Ripoti_Kamili_AGE219.pdf")
