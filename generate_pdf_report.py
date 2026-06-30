from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
import os

def create_academic_pdf(report_name):
    doc = SimpleDocTemplate(report_name)
    story = []
    style_body = getSampleStyleSheet()['BodyText']
    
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

    doc.build(story)
    print("\n[SUCCESS]: PDF document compiled successfully!")

if __name__ == "__main__":
    report_name = "Official_AGE219_Report.pdf"
    create_academic_pdf(report_name)
    os.system(f"cp {report_name} /sdcard/Download/")
    print(f"[EXPORT]: Document duplicated to: /sdcard/Download/")
