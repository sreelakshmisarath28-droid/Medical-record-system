from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.units import inch
import os
from datetime import datetime

def generate_pdf(records, output_path=None):
    if output_path is None:
        output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                   f'Medical_Report_{datetime.now().strftime("%Y%m%d_%H%M%S")}.pdf')

    doc = SimpleDocTemplate(output_path, pagesize=A4,
                            rightMargin=30, leftMargin=30,
                            topMargin=30, bottomMargin=30)

    styles = getSampleStyleSheet()
    elements = []

    # Title
    title_style = ParagraphStyle('Title', parent=styles['Title'],
                                  fontSize=20, textColor=colors.HexColor('#1b5e20'),
                                  spaceAfter=6)
    elements.append(Paragraph("Medical Record Management System", title_style))

    sub_style = ParagraphStyle('Sub', parent=styles['Normal'],
                                fontSize=11, textColor=colors.HexColor('#2e7d32'),
                                spaceAfter=4)
    elements.append(Paragraph("Patient Records Report", sub_style))

    date_style = ParagraphStyle('Date', parent=styles['Normal'],
                                 fontSize=9, textColor=colors.grey)
    elements.append(Paragraph(f"Generated on: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}", date_style))
    elements.append(Spacer(1, 0.2 * inch))

    # Table header
    headers = ['Patient ID', 'Name', 'Age', 'Gender', 'Blood\nGroup',
               'Doctor', 'Diagnosis', 'Admission\nDate', 'Ward']

    data = [headers]
    for rec in records:
        row = [
            str(rec[0]), str(rec[1]), str(rec[2]), str(rec[3]),
            str(rec[4]), str(rec[7]), str(rec[8]), str(rec[10]), str(rec[12])
        ]
        data.append(row)

    if len(data) == 1:
        elements.append(Paragraph("No records found.", styles['Normal']))
    else:
        table = Table(data, repeatRows=1)
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2e7d32')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 9),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('FONTSIZE', (0, 1), (-1, -1), 8),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#f1f8e9'), colors.white]),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#a5d6a7')),
            ('TOPPADDING', (0, 0), (-1, -1), 4),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ]))
        elements.append(table)

    elements.append(Spacer(1, 0.3 * inch))
    elements.append(Paragraph(f"Total Records: {len(data) - 1}", sub_style))
    elements.append(Spacer(1, 0.1 * inch))
    elements.append(Paragraph("--- End of Report ---", date_style))

    doc.build(elements)
    return output_path
