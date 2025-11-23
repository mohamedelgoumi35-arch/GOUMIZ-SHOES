#!/usr/bin/env python3
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

def create_professional_cv():
    """Create a professional CV PDF"""
    
    # Create PDF
    pdf_file = "/vercel/sandbox/El_Goumi_Said_Professional_CV.pdf"
    doc = SimpleDocTemplate(pdf_file, pagesize=A4,
                           rightMargin=2*cm, leftMargin=2*cm,
                           topMargin=2*cm, bottomMargin=2*cm)
    
    # Container for the 'Flowable' objects
    elements = []
    
    # Define styles
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1a365d'),
        spaceAfter=6,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Normal'],
        fontSize=11,
        textColor=colors.HexColor('#4a5568'),
        spaceAfter=20,
        alignment=TA_CENTER,
        fontName='Helvetica'
    )
    
    section_header_style = ParagraphStyle(
        'SectionHeader',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#2c5282'),
        spaceAfter=12,
        spaceBefore=16,
        fontName='Helvetica-Bold',
        borderWidth=0,
        borderColor=colors.HexColor('#2c5282'),
        borderPadding=5,
        backColor=colors.HexColor('#e6f2ff')
    )
    
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['Normal'],
        fontSize=10,
        textColor=colors.HexColor('#2d3748'),
        spaceAfter=8,
        alignment=TA_JUSTIFY,
        fontName='Helvetica'
    )
    
    job_title_style = ParagraphStyle(
        'JobTitle',
        parent=styles['Normal'],
        fontSize=11,
        textColor=colors.HexColor('#1a365d'),
        spaceAfter=4,
        fontName='Helvetica-Bold'
    )
    
    # Header - Name and Contact
    elements.append(Paragraph("EL GOUMI SAID", title_style))
    elements.append(Paragraph("Digital Marketing & E-Commerce Professional", subtitle_style))
    
    # Contact Information
    contact_data = [
        ['📧 saidelgoumi4@gmail.com', '📱 0659866035', '📍 Rabat, Morocco']
    ]
    contact_table = Table(contact_data, colWidths=[6*cm, 5*cm, 5*cm])
    contact_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.HexColor('#4a5568')),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
    ]))
    elements.append(contact_table)
    elements.append(Spacer(1, 0.3*cm))
    
    # Professional Objective
    elements.append(Paragraph("PROFESSIONAL OBJECTIVE", section_header_style))
    objective_text = """Dynamic and results-oriented professional seeking to work in a challenging environment 
    that encourages success and professional growth. Committed to leveraging my skills and knowledge in digital 
    marketing, e-commerce, and sales to contribute to organizational success. Eager to take on responsibilities 
    and challenges that recognize hard work and dedication."""
    elements.append(Paragraph(objective_text, body_style))
    elements.append(Spacer(1, 0.4*cm))
    
    # Professional Experience
    elements.append(Paragraph("PROFESSIONAL EXPERIENCE", section_header_style))
    
    # Job 1
    elements.append(Paragraph("<b>Sales Manager</b> | Société Loma", job_title_style))
    elements.append(Paragraph("<i>2023 - 2025</i>", body_style))
    job1_text = """• Managed sales operations across social media platforms<br/>
    • Demonstrated excellent communication skills with clients<br/>
    • Oversaw sales management and customer relationship development<br/>
    • Achieved consistent sales targets through strategic planning"""
    elements.append(Paragraph(job1_text, body_style))
    elements.append(Spacer(1, 0.3*cm))
    
    # Job 2
    elements.append(Paragraph("<b>Digital Marketing Assistant</b> | Winxo Redal Invest Sarl", job_title_style))
    elements.append(Paragraph("<i>April 2022 - June 2022</i>", body_style))
    job2_text = """• Managed social media platforms and sales operations<br/>
    • Created and executed Facebook and Instagram advertising campaigns<br/>
    • Developed websites and designed promotional materials<br/>
    • Created professional logos and brand identity elements"""
    elements.append(Paragraph(job2_text, body_style))
    elements.append(Spacer(1, 0.3*cm))
    
    # Job 3
    elements.append(Paragraph("<b>Accounting Assistant</b> | Société Sattih", job_title_style))
    elements.append(Paragraph("<i>May 2021 - June 2021</i>", body_style))
    job3_text = """• Processed invoices using Synergy software<br/>
    • Managed financial documents and records<br/>
    • Handled VAT regularization and compliance"""
    elements.append(Paragraph(job3_text, body_style))
    elements.append(Spacer(1, 0.4*cm))
    
    # Education
    elements.append(Paragraph("EDUCATION", section_header_style))
    
    edu_data = [
        ['<b>Master in Digital Marketing & E-Commerce (MADICE)</b>', '<i>In Progress</i>'],
        ['FSJES SOUISSI BUSINESS SCHOOL - Rabat', ''],
        ['', ''],
        ['<b>Bachelor of Excellence in Digital Marketing & E-Commerce (MADICE)</b>', '<i>2024</i>'],
        ['FSJES SOUISSI BUSINESS SCHOOL - Rabat', 'Grade: Good'],
        ['', ''],
        ['<b>University Diploma in Technology</b>', '<i>2022</i>'],
        ['École Supérieure de Technologie (EST) Oujda', 'Grade: Good'],
        ['Major: Digital Marketing', ''],
        ['', ''],
        ['<b>Professional Baccalaureate in Economic Sciences</b>', '<i>2020</i>'],
        ['Lycée Sijilmassa', ''],
    ]
    
    edu_table = Table(edu_data, colWidths=[12*cm, 4*cm])
    edu_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('ALIGN', (1, 0), (1, -1), 'RIGHT'),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.HexColor('#2d3748')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    elements.append(edu_table)
    elements.append(Spacer(1, 0.4*cm))
    
    # Skills
    elements.append(Paragraph("CORE COMPETENCIES", section_header_style))
    
    skills_data = [
        ['<b>Digital Marketing</b>', '<b>Technical Skills</b>', '<b>Business Skills</b>'],
        ['• SEO & SEM', '• Website Development (CMS)', '• Sales Management'],
        ['• Social Media Management', '• WordPress', '• Client Communication'],
        ['• Facebook & Instagram Ads', '• SEO/SEA Optimization', '• Team Collaboration'],
        ['• Marketing Automation', '• Graphic Design', '• Strategic Planning'],
        ['• Content Strategy', '• Logo Creation', '• Customer Engagement'],
    ]
    
    skills_table = Table(skills_data, colWidths=[5.3*cm, 5.3*cm, 5.3*cm])
    skills_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.HexColor('#2d3748')),
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#e6f2ff')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, 0), 8),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#cbd5e0')),
    ]))
    elements.append(skills_table)
    elements.append(Spacer(1, 0.4*cm))
    
    # Languages & Certifications
    lang_cert_data = [
        ['<b>LANGUAGES</b>', '<b>CERTIFICATIONS</b>'],
        ['• Arabic (Native)', '• Blockchain Certificate'],
        ['• French (Fluent)', '• Marketing Automation Foundation'],
        ['• English (Professional)', ''],
    ]
    
    lang_cert_table = Table(lang_cert_data, colWidths=[8*cm, 8*cm])
    lang_cert_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.HexColor('#2d3748')),
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#e6f2ff')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, 0), 8),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#cbd5e0')),
    ]))
    elements.append(lang_cert_table)
    elements.append(Spacer(1, 0.4*cm))
    
    # Additional Information
    elements.append(Paragraph("ADDITIONAL INFORMATION", section_header_style))
    
    additional_data = [
        ['<b>Marital Status:</b> Single', '<b>Nationality:</b> Moroccan', '<b>Driver\'s License:</b> Category B'],
    ]
    
    additional_table = Table(additional_data, colWidths=[5.3*cm, 5.3*cm, 5.3*cm])
    additional_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.HexColor('#2d3748')),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    elements.append(additional_table)
    elements.append(Spacer(1, 0.3*cm))
    
    # Interests
    elements.append(Paragraph("INTERESTS & ACTIVITIES", section_header_style))
    interests_text = """• Travel and discovering new places • Agricultural activities • Sports and fitness"""
    elements.append(Paragraph(interests_text, body_style))
    
    # Build PDF
    doc.build(elements)
    print(f"✅ Professional CV created successfully: {pdf_file}")

if __name__ == "__main__":
    create_professional_cv()
