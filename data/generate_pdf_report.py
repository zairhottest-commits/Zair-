# ==============================================================================
# SOKOINE UNIVERSITY OF AGRICULTURE (SUA)
# COURSE: AGE 219 - AGRICULTURAL DATA SCIENCE & AUTOMATION
# STUDENT: ZAIR FRANK KIYEYEU (BPE/D/2024/0004)
# PROGRAM: BIOPROCESS AND POST-HARVEST ENGINEERING - YEAR 2
# DATE: JUNE 26, 2026
# TASK: OFFICIAL PROFESSIONAL ENGLISH PDF REPORT GENERATION WITH INLINE GRAPH
# ==============================================================================

import os

try:
    from weasyprint import HTML
except ImportError:
    print("[INFO]: Installing weasyprint framework...")
    os.system("pip install weasyprint")
    from weasyprint import HTML

html_content = """
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
    @page {
        size: A4;
        margin: 20mm 15mm 20mm 15mm;
        background-color: #ffffff;
        @bottom-right { content: "Page " counter(page) " of " counter(pages); font-family: 'Times New Roman', serif; font-size: 10pt; color: #555555; }
        @bottom-left { content: "SUA | Dept of Bioprocess & Post-Harvest Engineering"; font-family: 'Times New Roman', serif; font-size: 10pt; color: #555555; }
    }
    body { font-family: 'Times New Roman', Times, serif; line-height: 1.6; color: #111111; margin: 0; padding: 0; }
    .header-table { width: 100%; border-collapse: collapse; margin-bottom: 25px; border-bottom: 2px solid #004d26; }
    .title-area { text-align: center; padding-bottom: 15px; }
    .sua-title { font-size: 16pt; font-weight: bold; color: #004d26; text-transform: uppercase; margin: 0; }
    .dept-title { font-size: 13pt; font-weight: bold; color: #222222; margin: 5px 0 0 0; }
    .course-title { font-size: 11pt; font-style: italic; color: #444444; margin: 3px 0 0 0; }
    .meta-box { background-color: #f4f9f4; border: 1px solid #c2dcbc; border-left: 5px solid #004d26; padding: 12px 15px; margin-bottom: 25px; }
    .meta-table { width: 100%; border-collapse: collapse; }
    .meta-table td { padding: 4px 0; font-size: 11pt; }
    .meta-label { font-weight: bold; width: 18%; color: #333333; }
    .meta-val { width: 32%; color: #111111; }
    h1 { font-size: 14pt; color: #004d26; border-bottom: 1px solid #dddddd; padding-bottom: 4px; margin-top: 25px; margin-bottom: 12px; text-transform: uppercase; }
    p { font-size: 11.5pt; text-align: justify; margin-top: 0; margin-bottom: 12px; text-indent: 30px; }
    table.data-table { width: 100%; border-collapse: collapse; margin: 15px 0; }
    table.data-table th { background-color: #004d26; color: #ffffff; font-weight: bold; text-align: center; padding: 7px 5px; border: 1px solid #00331a; font-size: 10pt; }
    table.data-table td { border: 1px solid #cccccc; padding: 6px 5px; text-align: center; font-size: 10.5pt; }
    table.data-table tr:nth-child(even) { background-color: #f9f9f9; }
    .insight-card { background-color: #fafafa; border: 1px solid #e0e0e0; padding: 10px 15px; margin-bottom: 10px; }
    .insight-title { font-weight: bold; color: #004d26; font-size: 11pt; margin-bottom: 4px; }
    .insight-text { font-size: 11pt; margin: 0; }
    
    /* CSS Chart Styling */
    .chart-container { margin: 25px 0; padding: 15px; background: #fafafa; border: 1px solid #ddd; text-align: center; page-break-inside: avoid; }
    .chart-title { font-weight: bold; font-size: 11pt; color: #004d26; margin-bottom: 15px; text-transform: uppercase; }
    .bar-chart { display: table; width: 100%; height: 200px; margin: 0 auto; padding-top: 20px; }
    .bar-group { display: table-cell; vertical-align: bottom; text-align: center; height: 100%; }
    .bar { display: block; width: 35px; margin: 0 auto; background: #004d26; color: white; font-size: 9pt; font-weight: bold; padding-top: 5px; border-radius: 3px 3px 0 0; }
    .bar-sugar { background: #006633; }
    .bar-label { display: block; margin-top: 8px; font-size: 9.5pt; font-weight: bold; color: #333; }
    
    .signature-area { margin-top: 40px; width: 100%; }
</style>
</head>
<body>
    <table class="header-table">
        <tr>
            <td class="title-area">
                <div class="sua-title">Sokoine University of Agriculture</div>
                <div class="dept-title">Department of Bioprocess and Post-Harvest Engineering</div>
                <div class="course-title">AGE 219: Agricultural Data Science and Automation</div>
            </td>
        </tr>
    </table>

    <div class="meta-box">
        <table class="meta-table">
            <tr>
                <td class="meta-label">Student Name:</td>
                <td class="meta-val"><strong>Zair Frank Kiyeyeu</strong></td>
                <td class="meta-label">Registration No:</td>
                <td class="meta-val"><strong>BPE/D/2024/0004</strong></td>
            </tr>
            <tr>
                <td class="meta-label">Program / Year:</td>
                <td class="meta-val">BPE - Year 2</td>
                <td class="meta-label">Date:</td>
                <td class="meta-val">June 26, 2026</td>
            </tr>
            <tr>
                <td class="meta-label">Instructor:</td>
                <td class="meta-val">Dr. Fue</td>
                <td class="meta-label">Project:</td>
                <td class="meta-val">FAOSTAT Data Pipeline Automation</td>
            </tr>
        </table>
    </div>

    <div style="text-align: center; font-size: 13pt; font-weight: bold; margin-bottom: 15px; text-transform: uppercase; color: #004d26;">
        Official Technical Report: Engineering Analysis of Tanzania Crop Yield Trends (2014-2023)
    </div>

    <h1>1. Introduction and Project Objectives</h1>
    <p>
        This project was executed as a core practical component of the AGE 219 course (Agricultural Data Science and Automation). The primary objective is to develop an automated computational data pipeline using the Python programming language and the Pandas framework. The pipeline cleans, merges, and analyzes unstructured raw crop production data for Tanzania sourced from the Food and Agriculture Organization (FAOSTAT) database across a ten-year temporal scale (2014-2023). This programmatic approach replaces manual spreadsheet processing, delivering a robust analytics matrix for precision agricultural decision-making and post-harvest optimization frameworks.
    </p>

    <h1>2. Crop Yield Data Matrix</h1>
    <table class="data-table">
        <thead>
            <tr>
                <th>Year</th>
                <th>Chillies &amp; Peppers</th>
                <th>Mangoes &amp; Guavas</th>
                <th>Oil Palm Fruit</th>
                <th>Pineapples</th>
                <th>Sugar cane</th>
            </tr>
        </thead>
        <tbody>
            <tr><td>2014</td><td>27346.70</td><td>12510.80</td><td>13940.20</td><td>23495.40</td><td>56149.30</td></tr>
            <tr><td>2015</td><td>26076.60</td><td>12578.10</td><td>13909.20</td><td>24784.30</td><td>61256.60</td></tr>
            <tr><td>2016</td><td>27072.70</td><td>12775.30</td><td>13901.50</td><td>24372.80</td><td>65568.90</td></tr>
            <tr><td>2017</td><td>27435.10</td><td>12939.90</td><td>13900.60</td><td>23979.40</td><td>69910.50</td></tr>
            <tr><td>2018</td><td>27673.20</td><td>12307.20</td><td>13885.10</td><td>23668.20</td><td>69909.20</td></tr>
            <tr><td>2019</td><td>26125.30</td><td>12808.50</td><td>13871.40</td><td>23372.20</td><td>69910.00</td></tr>
            <tr><td>2020</td><td>25874.50</td><td>13027.80</td><td>13839.20</td><td>23170.20</td><td>69909.90</td></tr>
            <tr><td>2021</td><td>26545.90</td><td>13155.00</td><td>14180.30</td><td>24441.00</td><td>67984.50</td></tr>
            <tr><td>2022</td><td>26179.80</td><td>13215.80</td><td>13963.10</td><td>24506.10</td><td>70471.60</td></tr>
            <tr><td>2023</td><td>26197.80</td><td>13325.30</td><td>13993.40</td><td>24649.50</td><td>69002.40</td></tr>
        </tbody>
    </table>

    <h1>3. Data Visualization</h1>
    <div class="chart-container">
        <div class="chart-title">Figure 1: Sugar Cane Yield Growth Trajectory Vector (2014 - 2023)</div>
        <div class="bar-chart">
            <div class="bar-group"><div class="bar bar-sugar" style="height: 56px;">56k</div><span class="bar-label">2014</span></div>
            <div class="bar-group"><div class="bar bar-sugar" style="height: 61px;">61k</div><span class="bar-label">2015</span></div>
            <div class="bar-group"><div class="bar bar-sugar" style="height: 65px;">65k</div><span class="bar-label">2016</span></div>
            <div class="bar-group"><div class="bar bar-sugar" style="height: 69px;">69k</div><span class="bar-label">2017</span></div>
            <div class="bar-group"><div class="bar bar-sugar" style="height: 69px;">69k</div><span class="bar-label">2018</span></div>
            <div class="bar-group"><div class="bar bar-sugar" style="height: 69px;">69k</div><span class="bar-label">2019</span></div>
            <div class="bar-group"><div class="bar bar-sugar" style="height: 69px;">69k</div><span class="bar-label">2020</span></div>
            <div class="bar-group"><div class="bar bar-sugar" style="height: 67px;">67k</div><span class="bar-label">2021</span></div>
            <div class="bar-group"><div class="bar bar-sugar" style="height: 70px;">70k</div><span class="bar-label">2022</span></div>
            <div class="bar-group"><div class="bar bar-sugar" style="height: 69px;">69k</div><span class="bar-label">2023</span></div>
        </div>
    </div>

    <h1>4. Engineering Insights and Statistical Interpretation</h1>
    <div class="insight-card">
        <div class="insight-title">[*] NATIONAL PEAK PRODUCTION YEAR (Golden Year): 2022</div>
        <div class="insight-text">A multi-axis aggregation of total yields proves that the year 2022 generated the highest overall volume within the sector for these targeted crops, primarily catalyzed by Sugar cane reaching a historic peak of 70,471.60.</div>
    </div>
    <div class="insight-card">
        <div class="insight-title">-> Sugar cane - Growth Vector Leader [+22.89% Net Growth]</div>
        <div class="insight-text">Sugar cane demonstrated an assertive and sustained growth trajectory from 56,149.30 (2014) to 69,002.40 (2023). This represents a 22.89% performance increment, signaling efficient irrigation frameworks and improved factory mechanization.</div>
    </div>

    <h1>5. Conclusion and Automation Recommendations</h1>
    <p>
        The implementation of advanced Data Science practices within the agricultural engineering domain provides high-fidelity performance metrics superior to legacy paradigms. The engineered pipeline is scalable and can evaluate incoming future datasets seamlessly without code modification.
    </p>

    <div class="signature-area">
        <table style="width:100%;">
            <tr>
                <td>.......................................................<br><strong>Zair Frank Kiyeyeu (BPE/D/2024/0004)</strong><br>Dept. of Bioprocess and Post-Harvest Engineering<br>Sokoine University of Agriculture</td>
                <td style="text-align:right;">.......................................................<br><strong>Dr. Fue</strong><br>Course Instructor (AGE 219)</td>
            </tr>
        </table>
    </div>
</body>
</html>
"""

with open("data/ripoti_final.html", "w") as f:
    f.write(html_content)

print("[*] Generating official personalized English PDF Report for Zair...")
HTML("data/ripoti_final.html").write_pdf("data/Ripoti_Rasmi_AGE219.pdf")
print("[SUCCESS]: Report successfully generated for Zair Frank Kiyeyeu at: data/Ripoti_Rasmi_AGE219.pdf")
