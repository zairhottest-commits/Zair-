# ==============================================================================
# SOKOINE UNIVERSITY OF AGRICULTURE (SUA)
# COURSE: AGE 219 - AGRICULTURAL DATA SCIENCE & AUTOMATION
# STUDENT: ZAIR FRANK KIYEYEU (BPE/D/2024/0004)
# TASK: AUTOMATED PDF REPORT GENERATION (100% PURE ENGLISH ACCORDING TO SPECIFICATIONS)
# ==============================================================================

import os
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

def create_academic_pdf(output_filename):
    # 1. Page Configuration
    doc = SimpleDocTemplate(
        output_filename,
        pagesize=A4,
        rightMargin=35, leftMargin=35, topMargin=35, bottomMargin=35
    )
    story = []
    styles = getSampleStyleSheet()

    # 2. Typography Styles (Academic and Corporate Specs)
    style_title = ParagraphStyle(
        'MainTitle',
        parent=styles['Heading1'],
        fontName='Times-Bold',
        fontSize=15,
        textColor=colors.HexColor('#004d26'), # Official SUA Green Theme
        alignment=1, # Center
        spaceAfter=4
    )
    
    style_subtitle = ParagraphStyle(
        'SubTitle',
        parent=styles['Heading2'],
        fontName='Times-Bold',
        fontSize=11,
        textColor=colors.black,
        alignment=1,
        spaceAfter=15
    )

    style_body = ParagraphStyle(
        'BodyText',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=10.5,
        leading=14,
        spaceAfter=12,
        alignment=4 # Justified text
    )

    # 3. Institutional Header Building
    story.append(Paragraph("SOKOINE UNIVERSITY OF AGRICULTURE", style_title))
    story.append(Paragraph("DEPARTMENT = BIOPROCESS AND POST-HARVEST ENGINEERING", style_subtitle))
    
    # Structural Green Horizontal Rule
    line_data = [[""]]
    divider_line = Table(line_data, colWidths=[520], rowHeights=[2])
    divider_line.setStyle(TableStyle([('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#004d26'))]))
    story.append(divider_line)
    story.append(Spacer(1, 15))

    # Metadata Panel Block
    meta_text = (
        "<b>Student Name:</b> Zair Frank Kiyeyeu &nbsp;&nbsp;|&nbsp;&nbsp; <b>Registration No:</b> BPE/D/2024/0004<br/>"
        "<b>Academic Level:</b> Undergraduate Year 2 &nbsp;&nbsp;|&nbsp;&nbsp; <b>Course Instructor:</b> Dr. Fue<br/>"
        "<b>Course Framework:</b> AGE 219 - Agricultural Data Science and Automation<br/>"
        "<b>Project Assignment:</b> Automated FAOSTAT Consolidated Analytical Data Pipe"
    )
    story.append(Paragraph(meta_text, style_body))
    story.append(Spacer(1, 10))

    # 4. Framework Summary Section
    summary_text = (
        "<b>1. Architectural Overview:</b> This academic document presents the technical execution of an automated data "
        "pipeline framework developed within the Python computational workspace using the Pandas engineering package. "
        "The automated sequence dynamically scans, cleans, unifies, and formats disjointed crop tranches collected from "
        "the United Nations Food and Agriculture Organization (FAOSTAT) database for Tanzania across a ten-year timeline (2014-2023)."
    )
    story.append(Paragraph(summary_text, style_body))

    # 5. Crop Yield Matrix (FAOSTAT Core Aggregation)
    matrix_intro = (
        "<b>2. Processed Performance Matrix:</b> The structured crop yield performance matrix is presented below. "
        "All analytical tranches have been systematically normalized to Hectograms per Hectare (Hg/Ha) parameters:"
    )
    story.append(Paragraph(matrix_intro, style_body))
    story.append(Spacer(1, 5))

    # Real data from your analytics pipeline
    table_data = [
        ['Year', 'Green Peppers', 'Mangoes & Guavas', 'Oil Palm Fruit', 'Pineapples', 'Sugar Cane'],
        ['2014', '27346.70', '12510.80', '13940.20', '23495.40', '56149.30'],
        ['2015', '26076.60', '12578.10', '13909.20', '24784.30', '61256.60'],
        ['2016', '27072.70', '12775.30', '13901.50', '24372.80', '65568.90'],
        ['2017', '27435.10', '12939.90', '13900.60', '23979.40', '69910.50'],
        ['2018', '27673.20', '12307.20', '13885.10', '23668.20', '69909.20'],
        ['2019', '26125.30', '12808.50', '13871.40', '23372.20', '69910.00'],
        ['2020', '25874.50', '13027.80', '13839.20', '23170.20', '69909.90'],
        ['2021', '26545.90', '13155.00', '14180.30', '24441.00', '67984.50'],
        ['2022', '26179.80', '13215.80', '13963.10', '24506.10', '70471.60'],
        ['2023', '26197.80', '13325.30', '13993.40', '24649.50', '69002.40']
    ]

    # Initialize ReportLab Table component
    data_table = Table(table_data, colWidths=[40, 95, 100, 95, 95, 95])
    
    # Apply formal academic style grids
    data_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#004d26')), # Academic Green Header
        ('TEXTCOLOR', (0,0), (-1,0), colors.whitesmoke),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('FONTNAME', (0,0), (-1,0), 'Times-Bold'),
        ('FONTSIZE', (0,0), (-1,0), 9.5),
        ('BOTTOMPADDING', (0,0), (-1,0), 6),
        ('TOPPADDING', (0,0), (-1,0), 6),
        ('BACKGROUND', (0,1), (-1,-1), colors.HexColor('#fbfdfb')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cccccc')),
        ('FONTNAME', (0,1), (-1,-1), 'Times-Roman'),
        ('FONTSIZE', (0,1), (-1,-1), 9),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#f4f9f4')]) # Zebra stripes
    ]))
    story.append(data_table)
    story.append(Spacer(1, 15))

    # 6. Engineering Applications and Strategic Conclusions
    insights_text = (
        "<b>3. Engineering Evaluation:</b> Granular mathematical modeling over the extracted variables highlights that "
        "Sugar Cane yield parameters demonstrate a consistent positive growth trajectory (+22.89% accumulation), marking "
        "significant efficiencies in commercial production frameworks within Tanzania. Conversely, trends across seasonal "
        "horticultural fields isolate areas requiring automated post-harvest cold storage layout optimization to prevent loss variables.<br/>"
        "<b>4. Systematic Sign-off:</b> The deployment of automated scripting paradigms fully eradicates manual compilation "
        "errors, providing an scalable framework for predictive processing analytics under the core department standards."
    )
    story.append(Paragraph(insights_text, style_body))
    story.append(Spacer(1, 40))

   # # 7. Signature Authentication Block
sig_lines = [
    [
        "..................................................", 
        ".................................................."
    ],
    [
        Paragraph("Zair Frank Kiyeyeu<br/>Student Model Developer (BPE Year 2)<br/>Reg No: BPE/D/2024/0004", style_body),
        Paragraph("Dr. Fue<br/>Course Instructor Evaluation", style_body)
    ]
]

sig_table = Table(sig_lines, colWidths=[260, 260])
sig_table.setStyle(TableStyle([
    ('ALIGN', (0, 0), (0, -1), 'LEFT'),
    ('ALIGN', (1, 0), (1, -1), 'RIGHT'),
    ('FONTNAME', (0, 0), (-1, -1), 'Times-Roman'),
    ('FONTSIZE', (0, 0), (-1, -1), 9.5),
    ('VALIGN', (0, 0), (-1, -1), 'TOP'),
]))
story.append(sig_table)

    # Compile structure to real print-ready PDF binary document
    doc.build(story)
    print("\n[SUCCESS]: Pure English PDF document compiled successfully!")

if __name__ == "__main__":
    report_name = "Official_AGE219_Report.pdf"
    create_academic_pdf(report_name)
    
    # Automated system command to copy the PDF directly to mobile storage index
    os.system(f"cp {report_name} /sdcard/Download/")
    print(f"[EXPORT]: Document duplicated to: /sdcard/Download/{report_name}")
