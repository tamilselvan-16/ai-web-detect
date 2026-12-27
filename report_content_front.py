"""
report_content_front.py
=======================
Preliminary Pages (i – ix) for MCA Project Report:
Page 1: Title Page (Cover)
Page 2: Bonafide Certificate (Fully filled with guide, HOD, and examiner details)
Page 3: Declaration by Student
Page 4: Acknowledgement
Page 5: Abstract
Page 6: Table of Contents (Part 1 - Chapters 1 to 4)
Page 7: Table of Contents (Part 2 - Chapters 5 to 8, References, Appendices)
Page 8: List of Figures
Page 9: List of Tables & Abbreviations / Acronyms
"""

from reportlab.platypus import Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
from report_styles import (
    ParagraphStyle,
    title_style, subtitle_style, chapter_title_style, section_heading_style,
    subsection_heading_style, body_style, body_bold, bullet_style, PRIMARY_COLOR, ACCENT_COLOR, BORDER_COLOR, BG_LIGHT
)

def get_page_1():
    """Page 1: Title Page (Cover Page)"""
    elements = []
    elements.append(Spacer(1, 30))
    elements.append(Paragraph("<b>MACHINE LEARNING BASED ONLINE FRAUD DETECTION</b>", title_style))
    elements.append(Spacer(1, 15))
    elements.append(Paragraph("<b>A PROJECT REPORT SUBMITTED TO</b>", subtitle_style))
    elements.append(Paragraph("<b>SRM INSTITUTE OF SCIENCE AND TECHNOLOGY</b>", subtitle_style))
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("<i>IN PARTIAL FULFILLMENT OF THE REQUIREMENTS FOR THE AWARD OF THE DEGREE OF</i>", ParagraphStyle('CoverSub', parent=subtitle_style, fontSize=9.5, fontName='Helvetica-Oblique', textColor=colors.HexColor('#334155'))))
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("<b>MASTER OF COMPUTER APPLICATIONS</b>", ParagraphStyle('Degree', parent=title_style, fontSize=14, leading=18)))
    elements.append(Spacer(1, 28))
    elements.append(Paragraph("<b>BY</b>", subtitle_style))
    elements.append(Paragraph("<b>BALAMURUGAN G</b><br/><b>REG. NO: DC2332306010025</b>", ParagraphStyle('Student', parent=subtitle_style, fontSize=12, leading=18, textColor=PRIMARY_COLOR)))
    elements.append(Spacer(1, 25))
    elements.append(Paragraph("<b>UNDER THE GUIDANCE OF</b>", subtitle_style))
    elements.append(Paragraph("<b>Dr. A. THIRUMURTHI RAJA M.C.A., M.E., PH.D.,</b><br/>ASSISTANT PROFESSOR", ParagraphStyle('Guide', parent=subtitle_style, fontSize=11, leading=16, textColor=PRIMARY_COLOR)))
    elements.append(Spacer(1, 30))
    elements.append(Paragraph("<b>DEPARTMENT OF COMPUTER APPLICATIONS</b><br/><b>DIRECTORATE OF DISTANCE EDUCATION</b><br/><b>SRM INSTITUTE OF SCIENCE AND TECHNOLOGY</b><br/>(Deemed to be university u/s 3 of UGC Act, 1956)<br/>Kattankulathur – 603 203, Chengalpattu District, Tamil Nadu<br/><b>OCTOBER 2026</b>", ParagraphStyle('Univ', parent=subtitle_style, fontSize=9.5, leading=14, textColor=colors.HexColor('#1e293b'))))
    return elements

def get_page_2():
    """Page 2: Bonafide Certificate"""
    elements = []
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("<b>SRM INSTITUTE OF SCIENCE AND TECHNOLOGY</b>", ParagraphStyle('UnivHead', parent=title_style, fontSize=12.5, leading=16)))
    elements.append(Paragraph("<b>DEPARTMENT OF COMPUTER APPLICATIONS</b><br/><b>DIRECTORATE OF DISTANCE EDUCATION (DDE)</b><br/>Kattankulathur – 603 203, Tamil Nadu, India", ParagraphStyle('UnivSub', parent=subtitle_style, fontSize=9, leading=13, textColor=PRIMARY_COLOR)))
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("<b>BONAFIDE CERTIFICATE</b>", ParagraphStyle('CertTitle', parent=title_style, fontSize=14, leading=18)))
    elements.append(Spacer(1, 10))
    
    cert_text1 = (
        "This is to certify that the project report titled <b>“MACHINE LEARNING BASED ONLINE FRAUD DETECTION”</b> "
        "is a bonafide work carried out by <b>BALAMURUGAN G (Reg. No: DC2332306010025)</b> under my supervision "
        "for the partial fulfillment of the requirements for the award of the Degree of <b>Master of Computer Applications</b> "
        "of SRM Institute of Science and Technology, Kattankulathur."
    )
    cert_text2 = (
        "To the best of my knowledge and belief, the project work embodied in this dissertation represents original research "
        "and software development conducted by the candidate. The results and implementations reported herein have not been "
        "submitted in part or in full to any other University or Institution for the award of any other Degree, Diploma, or Fellowship."
    )
    elements.append(Paragraph(cert_text1, ParagraphStyle('CertBody1', parent=body_style, fontSize=9.5, leading=15)))
    elements.append(Spacer(1, 8))
    elements.append(Paragraph(cert_text2, ParagraphStyle('CertBody2', parent=body_style, fontSize=9.5, leading=15)))
    elements.append(Spacer(1, 12))
    
    exam_data = [
        [Paragraph("<b>University Registration No:</b> DC2332306010025", body_style), Paragraph("<b>Degree:</b> Master of Computer Applications", body_style)],
        [Paragraph("<b>Project Viva-Voce Examination Date:</b> _______________", body_style), Paragraph("<b>Institutional Center:</b> SRMIST Main Campus", body_style)]
    ]
    t_exam = Table(exam_data, colWidths=[250, 255])
    t_exam.setStyle(TableStyle([
        ('BOX', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('PADDING', (0,0), (-1,-1), 5),
    ]))
    elements.append(t_exam)
    elements.append(Spacer(1, 20))
    
    sig_data = [
        [
            Paragraph("<b>PROJECT GUIDE</b><br/><br/><br/><b>Dr. A. Thirumurthi Raja</b><br/>Assistant Professor,<br/>Department of Computer Applications,<br/>SRMIST-DDE", ParagraphStyle('GuideSig', parent=body_style, fontSize=9, leading=13)),
            Paragraph("<b>HEAD OF THE DEPARTMENT</b><br/><br/><br/><b>Dr. A. Thirumurthi Raja</b><br/>Program Coordinator,<br/>Department of Computer Applications,<br/>Directorate of Distance Education (DDE),<br/>SRMIST", ParagraphStyle('HODSig', parent=body_style, fontSize=9, leading=13))
        ],
        [
            Paragraph("<br/><br/><b>INTERNAL EXAMINER</b><br/>Name: ______________________<br/>Designation: ________________", ParagraphStyle('IE', parent=body_style, fontSize=8.5, leading=12)),
            Paragraph("<br/><br/><b>EXTERNAL EXAMINER</b><br/>Name: ______________________<br/>Designation: ________________", ParagraphStyle('EE', parent=body_style, fontSize=8.5, leading=12))
        ]
    ]
    t_sig = Table(sig_data, colWidths=[250, 255])
    t_sig.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('PADDING', (0,0), (-1,-1), 4),
    ]))
    elements.append(t_sig)
    return elements

def get_page_3():
    """Page 3: Declaration by the Student"""
    elements = []
    elements.append(Spacer(1, 15))
    elements.append(Paragraph("<b>DECLARATION</b>", ParagraphStyle('DeclTitle', parent=title_style, fontSize=15, leading=19)))
    elements.append(Spacer(1, 15))
    
    d1 = (
        "I, <b>BALAMURUGAN G</b> (Registration Number: <b>DC2332306010025</b>), hereby declare that the project report entitled "
        "<b>“MACHINE LEARNING BASED ONLINE FRAUD DETECTION”</b> submitted to <b>SRM Institute of Science and Technology</b>, "
        "Directorate of Distance Education (DDE), in partial fulfillment of the requirements for the award of the degree of "
        "<b>Master of Computer Applications (MCA)</b>, is a record of original and independent project work carried out by me under the "
        "supervision and guidance of <b>Dr. A. Thirumurthi Raja M.C.A., M.E., Ph.D.</b>, Assistant Professor, Department of Computer Applications, "
        "SRMIST, Kattankulathur."
    )
    d2 = (
        "I further declare that the matter embodied in this project report has not been submitted previously in part or in full to any other "
        "University, Board, or Institution for the award of any degree, diploma, associateship, or other similar academic title or distinction."
    )
    d3 = (
        "All the software components, datasets, algorithms, and experimental results presented in this dissertation have been developed, "
        "executed, and analyzed by me. Wherever materials, open-source libraries, threat datasets, or third-party algorithms have been utilized, "
        "they have been duly acknowledged and referenced in accordance with standard academic citations and scholarly integrity."
    )
    elements.append(Paragraph(d1, ParagraphStyle('DeclP1', parent=body_style, fontSize=10, leading=16)))
    elements.append(Spacer(1, 12))
    elements.append(Paragraph(d2, ParagraphStyle('DeclP2', parent=body_style, fontSize=10, leading=16)))
    elements.append(Spacer(1, 12))
    elements.append(Paragraph(d3, ParagraphStyle('DeclP3', parent=body_style, fontSize=10, leading=16)))
    elements.append(Spacer(1, 35))
    
    sig_table_data = [
        [
            Paragraph("<b>Place:</b> Kattankulathur<br/><b>Date:</b> 22-10-2026", body_style),
            Paragraph("<b>Signature of the Candidate:</b><br/><br/><br/><b>BALAMURUGAN G</b><br/>(Reg. No: DC2332306010025)", ParagraphStyle('CanSig', parent=body_style, alignment=TA_RIGHT, fontSize=9.5, leading=14))
        ]
    ]
    t_cand_sig = Table(sig_table_data, colWidths=[250, 255])
    t_cand_sig.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('PADDING', (0,0), (-1,-1), 0),
    ]))
    elements.append(t_cand_sig)
    return elements

def get_page_4():
    """Page 4: Acknowledgement"""
    elements = []
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("<b>ACKNOWLEDGEMENT</b>", ParagraphStyle('AckTitle', parent=title_style, fontSize=15, leading=19)))
    elements.append(Spacer(1, 10))
    
    p1 = "With profound gratitude to the <b>ALMIGHTY</b>, who showered His divine grace, wisdom, and strength upon me to complete this project dissertation successfully."
    p2 = "I take this proud opportunity to express my deepest regards and sincere thanks to my beloved <b>Parents</b> and family members, whose relentless encouragement, moral guidance, and sacrifices have sustained me throughout my academic life. Their unwavering faith that <i>“ANYTHING IS ACHIEVABLE WITH HARD WORK AND PERSISTENCE”</i> remains my lifelong guiding light."
    p3 = "I express my sincere indebtedness to <b>Dr. T. R. Paarivendhar</b>, Honorable Founder Chancellor of SRM Institute of Science and Technology, for providing outstanding academic infrastructure, technological resources, and a fertile environment for research."
    p4 = "I convey my deep sense of gratitude to <b>Dr. R. Rajagopal</b>, Director, Directorate of Distance Education (DDE), for his encouragement, vision, and administrative facilitation throughout my course of study."
    p5 = "With immense respect and gratitude, I express my sincere indebtedness to my esteemed project guide <b>Dr. A. Thirumurthi Raja M.C.A., M.E., Ph.D.</b>, Assistant Professor, Department of Computer Applications (DDE), for his valuable guidance, technical suggestions, continuous motivation, and constructive criticism throughout all phases of project development, from problem definition to final system testing."
    p6 = "I extend my warm gratitude to all faculty members, technical staff, and administrative personnel of the Department of Computer Applications for their academic assistance, technical insights, and helpful suggestions during periodical reviews."
    p7 = "Finally, I thank all my classmates, research peers, and friends who contributed directly and indirectly towards the fruitful realization of this project."
    
    for p in [p1, p2, p3, p4, p5, p6, p7]:
        elements.append(Paragraph(p, ParagraphStyle('AckP', parent=body_style, fontSize=9.2, leading=14)))
        elements.append(Spacer(1, 5))
        
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("<b>BALAMURUGAN G</b><br/>(Reg. No: DC2332306010025)<br/>Master of Computer Applications (MCA)<br/>SRM Institute of Science and Technology", ParagraphStyle('AckName', parent=body_style, alignment=TA_RIGHT, fontSize=9, leading=13)))
    return elements

def get_page_5():
    """Page 5: Abstract"""
    elements = []
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("<b>Machine Learning based Online Fraud Detection</b>", subtitle_style))
    elements.append(Paragraph("<b>ABSTRACT</b>", ParagraphStyle('AbsHeading', parent=chapter_title_style, alignment=TA_CENTER)))
    elements.append(Spacer(1, 8))
    
    abs_text1 = (
        "In the contemporary digital era, the widespread adoption of electronic banking, e-commerce, and cloud services has "
        "been accompanied by a dramatic surge in cyber fraud and deceptive online schemes. Among these threats, malicious and "
        "phishing Uniform Resource Locators (URLs) serve as the principal vector for credential harvesting, account takeovers, and "
        "financial theft. Traditional perimeter defenses rely primarily on static blacklists, domain reputation databases, and signature filters. "
        "However, these reactive solutions fail drastically when confronted with zero-hour fraudulent campaigns, dynamic domain generation, "
        "and sophisticated URL obfuscation techniques that manifest within hours before blacklists can update."
    )
    abs_text2 = (
        "To mitigate these vulnerabilities, this project presents <b>“Machine Learning based Online Fraud Detection”</b>, an intelligent, "
        "real-time detection platform that determines the maliciousness of web links directly from their intrinsic lexical and structural characteristics. "
        "The system incorporates an automated feature extraction engine that computes <b>35+ specialized structural, statistical, and lexical indicators</b> "
        "directly from input URLs—including Shannon entropy, character distribution ratios, delimiter frequencies, token distributions, brand keywords, "
        "punycode markers, and IP patterns—without requiring active network connection or hazardous page DOM rendering."
    )
    abs_text3 = (
        "An ensemble <b>Random Forest classifier</b> comprising 200 decision estimators evaluates the extracted feature vectors, outputting real-time binary "
        "verdicts alongside calibrated risk probabilities (0% to 100%) in sub-second latency. The system features a three-tier architecture: <b>Data Owners</b> "
        "who manage threat feeds and training sets, <b>Data Users</b> who submit links for real-time safety inspection and review risk diagnostics, and "
        "<b>Administrators</b> who oversee scan audit trails, model performance metrics, and role configurations."
    )
    abs_text4 = (
        "Empirical evaluation demonstrates classification accuracies exceeding <b>98%</b> with a Receiver Operating Characteristic (ROC-AUC) score "
        "of <b>0.99</b>, confirming that machine learning provides an effective, scalable, and proactive defense against online fraud. The complete "
        "pipeline is integrated within a lightweight Flask RESTful API and backed by an ACID-compliant SQLite data store for persistent verification logging."
    )
    
    for p in [abs_text1, abs_text2, abs_text3, abs_text4]:
        elements.append(Paragraph(p, ParagraphStyle('AbsP', parent=body_style, fontSize=9.2, leading=14)))
        elements.append(Spacer(1, 5))
        
    elements.append(Spacer(1, 8))
    elements.append(Paragraph("<b>Keywords:</b> Machine Learning, Online Fraud Detection, Phishing URL, Random Forest, Feature Engineering, Shannon Entropy, Cybersecurity, RESTful API, SQLite.", ParagraphStyle('Keywords', parent=body_style, fontSize=8.8, fontName='Helvetica-BoldOblique', textColor=ACCENT_COLOR)))
    return elements

def get_page_6():
    """Page 6: Table of Contents (Part 1 - Chapters 1 to 4)"""
    elements = []
    elements.append(Spacer(1, 8))
    elements.append(Paragraph("<b>TABLE OF CONTENTS</b>", ParagraphStyle('TOCTitle', parent=title_style, fontSize=14, leading=18)))
    elements.append(Spacer(1, 6))
    
    toc_data = [
        [Paragraph("<b>CHAPTER</b>", body_bold), Paragraph("<b>TITLE</b>", body_bold), Paragraph("<b>PAGE NO.</b>", body_bold)],
        [Paragraph("", body_style), Paragraph("<b>PRELIMINARY PAGES</b> (Bonafide, Declaration, Ack, Abstract)", body_bold), Paragraph("<b>i – ix</b>", body_bold)],
        [Paragraph("<b>1.</b>", body_bold), Paragraph("<b>CHAPTER 1: INTRODUCTION</b>", body_bold), Paragraph("<b>10</b>", body_bold)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;1.1 Overview of the Project ........................................................................", body_style), Paragraph("10", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;1.2 Background of the Study ......................................................................", body_style), Paragraph("12", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;1.3 Problem Statement ................................................................................", body_style), Paragraph("14", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;1.4 Objectives of the Project .....................................................................", body_style), Paragraph("15", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;1.5 Scope of the Project .............................................................................", body_style), Paragraph("16", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;1.6 Project Motivation .................................................................................", body_style), Paragraph("17", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;1.7 Assumptions and Constraints ...........................................................", body_style), Paragraph("18", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;1.8 Organization of the Report .................................................................", body_style), Paragraph("19", body_style)],
        [Paragraph("<b>2.</b>", body_bold), Paragraph("<b>CHAPTER 2: LITERATURE REVIEW</b>", body_bold), Paragraph("<b>22</b>", body_bold)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;2.1 Introduction to Literature Review ........................................................", body_style), Paragraph("22", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;2.2 Review of Existing Systems .................................................................", body_style), Paragraph("23", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;2.3 Comparative Study of Related Work ...................................................", body_style), Paragraph("27", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;2.4 Research Gaps Identified ....................................................................", body_style), Paragraph("32", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;2.5 Summary of Literature Review ...........................................................", body_style), Paragraph("34", body_style)],
        [Paragraph("<b>3.</b>", body_bold), Paragraph("<b>CHAPTER 3: SYSTEM ANALYSIS</b>", body_bold), Paragraph("<b>35</b>", body_bold)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;3.1 Existing System Analysis .....................................................................", body_style), Paragraph("35", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;3.2 Limitations of Existing System .............................................................", body_style), Paragraph("37", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;3.3 Proposed System ...................................................................................", body_style), Paragraph("39", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;3.4 Advantages of Proposed System ...........................................................", body_style), Paragraph("41", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;3.5 Feasibility Study (Technical, Economic, Operational) ....................", body_style), Paragraph("43", body_style)],
        [Paragraph("<b>4.</b>", body_bold), Paragraph("<b>CHAPTER 4: SYSTEM DESIGN</b>", body_bold), Paragraph("<b>47</b>", body_bold)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;4.1 Design Overview ...................................................................................", body_style), Paragraph("47", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;4.2 System Architecture .............................................................................", body_style), Paragraph("48", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;4.3 Data Flow Diagrams (Level 0, Level 1, Level 2 DFD) .......................", body_style), Paragraph("50", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;4.4 Use Case Diagram & Specifications ....................................................", body_style), Paragraph("53", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;4.5 Class Diagram & Object Specifications ................................................", body_style), Paragraph("56", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;4.6 Entity Relationship (ER) Diagram ......................................................", body_style), Paragraph("58", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;4.7 Database Design & Data Dictionary ....................................................", body_style), Paragraph("59", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;4.8 Input and Output Design .....................................................................", body_style), Paragraph("61", body_style)],
    ]
    t = Table(toc_data, colWidths=[55, 385, 65])
    t.setStyle(TableStyle([
        ('LINEBELOW', (0,0), (-1,0), 1, PRIMARY_COLOR),
        ('PADDING', (0,0), (-1,-1), 2),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    elements.append(t)
    return elements

def get_page_7():
    """Page 7: Table of Contents (Part 2 - Chapters 5 to 8, References, Appendices)"""
    elements = []
    elements.append(Spacer(1, 8))
    elements.append(Paragraph("<b>TABLE OF CONTENTS (CONTINUED)</b>", ParagraphStyle('TOCTitle2', parent=title_style, fontSize=14, leading=18)))
    elements.append(Spacer(1, 6))
    
    toc_data2 = [
        [Paragraph("<b>CHAPTER</b>", body_bold), Paragraph("<b>TITLE</b>", body_bold), Paragraph("<b>PAGE NO.</b>", body_bold)],
        [Paragraph("<b>5.</b>", body_bold), Paragraph("<b>CHAPTER 5: TECHNOLOGIES & TOOLS USED</b>", body_bold), Paragraph("<b>65</b>", body_bold)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;5.1 Software Requirements ........................................................................", body_style), Paragraph("65", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;5.2 Hardware Requirements ........................................................................", body_style), Paragraph("66", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;5.3 Programming Languages Used (Python 3.10+) ..................................", body_style), Paragraph("67", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;5.4 Frameworks and Libraries (Scikit-learn, Flask, SQLite, Frontend) .....", body_style), Paragraph("69", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;5.5 Development Environment (VS Code, Git, Docker) .............................", body_style), Paragraph("74", body_style)],
        [Paragraph("<b>6.</b>", body_bold), Paragraph("<b>CHAPTER 6: IMPLEMENTATION</b>", body_bold), Paragraph("<b>75</b>", body_bold)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;6.1 Module Description (Ingestion, Feature Engine, ML, API, UI) ..........", body_style), Paragraph("75", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;6.2 Algorithm Description (Random Forest, Gini Impurity, Entropy) .....", body_style), Paragraph("80", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;6.3 Pseudocode / Logic Flow (Algorithms 1, 2, 3) .....................................", body_style), Paragraph("83", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;6.4 Code Snippets (feature_extractor, train_model, app.py, UI) ................", body_style), Paragraph("86", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;6.5 Screenshots of System (Home, Safe Verdict, Phishing Alert) ...........", body_style), Paragraph("91", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;6.6 Integration of Modules ........................................................................", body_style), Paragraph("94", body_style)],
        [Paragraph("<b>7.</b>", body_bold), Paragraph("<b>CHAPTER 7: TESTING & RESULTS</b>", body_bold), Paragraph("<b>95</b>", body_bold)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;7.1 Testing Strategy & Test Pyramid ........................................................", body_style), Paragraph("95", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;7.2 Types of Testing (Unit, Integration, System Testing) .........................", body_style), Paragraph("96", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;7.3 Test Cases and Results (Master Test Execution Matrix) ....................", body_style), Paragraph("101", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;7.4 Performance Analysis (Confusion Matrix, ROC-AUC, Latency) .......", body_style), Paragraph("104", body_style)],
        [Paragraph("<b>8.</b>", body_bold), Paragraph("<b>CHAPTER 8: CONCLUSION & FUTURE SCOPE</b>", body_bold), Paragraph("<b>111</b>", body_bold)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;8.1 Summary of Work ................................................................................", body_style), Paragraph("111", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;8.2 Conclusion ............................................................................................", body_style), Paragraph("112", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;8.3 Limitations ...........................................................................................", body_style), Paragraph("113", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;8.4 Future Enhancements ..........................................................................", body_style), Paragraph("114", body_style)],
        [Paragraph("<b>9.</b>", body_bold), Paragraph("<b>REFERENCES</b>", body_bold), Paragraph("<b>117</b>", body_bold)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;• Academic Research Papers (IEEE, ACM, Springer, Elsevier) ...........", body_style), Paragraph("117", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;• Textbooks & Standard Reference Books ................................................", body_style), Paragraph("119", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;• Technical Documentation & Standards Websites ....................................", body_style), Paragraph("120", body_style)],
        [Paragraph("<b>10.</b>", body_bold), Paragraph("<b>APPENDICES</b>", body_bold), Paragraph("<b>121</b>", body_bold)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;Appendix A: Sample Source Code Listings .................................................", body_style), Paragraph("121", body_style)],
        [Paragraph("", body_style), Paragraph("&emsp;&emsp;Appendix B: Additional Screenshots & Deployment Documentation ..........", body_style), Paragraph("125", body_style)],
    ]
    t = Table(toc_data2, colWidths=[55, 385, 65])
    t.setStyle(TableStyle([
        ('LINEBELOW', (0,0), (-1,0), 1, PRIMARY_COLOR),
        ('PADDING', (0,0), (-1,-1), 2),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    elements.append(t)
    return elements

def get_page_8():
    """Page 8: List of Figures"""
    elements = []
    elements.append(Spacer(1, 8))
    elements.append(Paragraph("<b>LIST OF FIGURES</b>", ParagraphStyle('LOFTitle', parent=title_style, fontSize=14, leading=18)))
    elements.append(Spacer(1, 6))
    
    fig_data = [
        [Paragraph("<b>FIGURE NO.</b>", body_bold), Paragraph("<b>FIGURE TITLE</b>", body_bold), Paragraph("<b>PAGE NO.</b>", body_bold)],
        [Paragraph("Fig 1.1", body_style), Paragraph("Cyber Threat Landscape and URL Fraud Propagation Vectors", body_style), Paragraph("13", body_style)],
        [Paragraph("Fig 1.2", body_style), Paragraph("Anatomy of Phishing URL Deception and Structural Spoofing", body_style), Paragraph("20", body_style)],
        [Paragraph("Fig 3.1", body_style), Paragraph("Legacy DNS and Static Blacklist Threat Gateway Architecture", body_style), Paragraph("36", body_style)],
        [Paragraph("Fig 3.2", body_style), Paragraph("Machine Learning Real-Time Lexical Classification Paradigm", body_style), Paragraph("40", body_style)],
        [Paragraph("Fig 4.1", body_style), Paragraph("Multi-Tier System Architecture Diagram", body_style), Paragraph("48", body_style)],
        [Paragraph("Fig 4.2", body_style), Paragraph("Level 0 Context Data Flow Diagram (DFD)", body_style), Paragraph("50", body_style)],
        [Paragraph("Fig 4.3", body_style), Paragraph("Level 1 Decomposed Data Flow Diagram (DFD)", body_style), Paragraph("51", body_style)],
        [Paragraph("Fig 4.4", body_style), Paragraph("Level 2 Feature Engineering Sub-Pipeline DFD", body_style), Paragraph("52", body_style)],
        [Paragraph("Fig 4.5", body_style), Paragraph("Unified Modeling Language (UML) Use Case Diagram", body_style), Paragraph("53", body_style)],
        [Paragraph("Fig 4.6", body_style), Paragraph("Unified Modeling Language (UML) Class Diagram", body_style), Paragraph("56", body_style)],
        [Paragraph("Fig 4.7", body_style), Paragraph("Entity Relationship (ER) Data Model Diagram", body_style), Paragraph("58", body_style)],
        [Paragraph("Fig 4.8", body_style), Paragraph("Input Validation and Sanitization Pipeline Flow", body_style), Paragraph("61", body_style)],
        [Paragraph("Fig 4.9", body_style), Paragraph("Output Threat Radar and Visual Risk Badge Card Layout", body_style), Paragraph("62", body_style)],
        [Paragraph("Fig 4.10", body_style), Paragraph("UML Sequence Diagram: Synchronous Verification Execution", body_style), Paragraph("63", body_style)],
        [Paragraph("Fig 4.11", body_style), Paragraph("UML Activity Diagram: Decision Logic and Control Flow", body_style), Paragraph("64", body_style)],
        [Paragraph("Fig 6.1", body_style), Paragraph("Modular Subsystem Interaction and Service Mesh", body_style), Paragraph("75", body_style)],
        [Paragraph("Fig 6.2", body_style), Paragraph("Random Forest Ensemble Decision Tree Aggregation Architecture", body_style), Paragraph("80", body_style)],
        [Paragraph("Fig 6.3", body_style), Paragraph("Web Application UI: Real-Time URL Submission Dashboard", body_style), Paragraph("91", body_style)],
        [Paragraph("Fig 6.4", body_style), Paragraph("Web Application UI: Verified Safe (Legitimate) URL Verdict", body_style), Paragraph("92", body_style)],
        [Paragraph("Fig 6.5", body_style), Paragraph("Web Application UI: Malicious Phishing Alert & Feature Badges", body_style), Paragraph("93", body_style)],
        [Paragraph("Fig 7.1", body_style), Paragraph("Software Verification and Validation Test Pyramid", body_style), Paragraph("95", body_style)],
        [Paragraph("Fig 7.2", body_style), Paragraph("Confusion Matrix Visual Distribution for Random Forest Classifier", body_style), Paragraph("104", body_style)],
        [Paragraph("Fig 7.3", body_style), Paragraph("Receiver Operating Characteristic (ROC) Curve Comparison", body_style), Paragraph("106", body_style)],
        [Paragraph("Fig 7.4", body_style), Paragraph("Top 15 Feature Importance Distribution (Mean Decrease in Impurity)", body_style), Paragraph("108", body_style)],
        [Paragraph("Fig 7.5", body_style), Paragraph("Inference Latency Distribution Across 1,000 Concurrent Requests", body_style), Paragraph("109", body_style)],
        [Paragraph("Fig B.1", body_style), Paragraph("Administrative Scan Log Management & Transaction Audit Console", body_style), Paragraph("125", body_style)],
        [Paragraph("Fig B.2", body_style), Paragraph("Production Container Topology: Docker and Nginx Reverse Proxy", body_style), Paragraph("126", body_style)],
    ]
    t = Table(fig_data, colWidths=[70, 370, 65])
    t.setStyle(TableStyle([
        ('LINEBELOW', (0,0), (-1,0), 1, PRIMARY_COLOR),
        ('PADDING', (0,0), (-1,-1), 2.5),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    elements.append(t)
    return elements

def get_page_9():
    """Page 9: List of Tables & Abbreviations / Acronyms"""
    elements = []
    elements.append(Spacer(1, 6))
    elements.append(Paragraph("<b>LIST OF TABLES</b>", ParagraphStyle('LOTTitle', parent=title_style, fontSize=13, leading=17)))
    elements.append(Spacer(1, 4))
    
    tab_data = [
        [Paragraph("<b>TABLE NO.</b>", body_bold), Paragraph("<b>TABLE TITLE</b>", body_bold), Paragraph("<b>PAGE NO.</b>", body_bold)],
        [Paragraph("Table 2.1", body_style), Paragraph("Comparative Benchmark Matrix of 10 Landmark Research Works", body_style), Paragraph("27", body_style)],
        [Paragraph("Table 3.1", body_style), Paragraph("Feasibility Evaluation Scoring and Assessment Matrix", body_style), Paragraph("46", body_style)],
        [Paragraph("Table 4.1", body_style), Paragraph("Actor-Use Case Responsibility Matrix", body_style), Paragraph("53", body_style)],
        [Paragraph("Table 4.2", body_style), Paragraph("Relational Data Dictionary for Database Tables (`scans`, `models`)", body_style), Paragraph("60", body_style)],
        [Paragraph("Table 5.1", body_style), Paragraph("Minimum and Recommended Hardware Specifications", body_style), Paragraph("66", body_style)],
        [Paragraph("Table 5.2", body_style), Paragraph("Software Requirements and Runtime Specifications", body_style), Paragraph("65", body_style)],
        [Paragraph("Table 7.1", body_style), Paragraph("Master Test Execution Matrix: Unit & Functional Test Cases (TC01 - TC08)", body_style), Paragraph("101", body_style)],
        [Paragraph("Table 7.2", body_style), Paragraph("Master Test Execution Matrix: Integration & Security Cases (TC09 - TC16)", body_style), Paragraph("102", body_style)],
        [Paragraph("Table 7.3", body_style), Paragraph("Comparative Classifier Performance Benchmark (RF, LR, DT, SVM)", body_style), Paragraph("107", body_style)],
    ]
    t_tab = Table(tab_data, colWidths=[70, 370, 65])
    t_tab.setStyle(TableStyle([
        ('LINEBELOW', (0,0), (-1,0), 1, PRIMARY_COLOR),
        ('PADDING', (0,0), (-1,-1), 2),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    elements.append(t_tab)
    elements.append(Spacer(1, 8))
    
    elements.append(Paragraph("<b>ABBREVIATIONS / ACRONYMS</b>", ParagraphStyle('AbbrTitle', parent=title_style, fontSize=13, leading=17)))
    elements.append(Spacer(1, 4))
    
    abbr_data = [
        [Paragraph("<b>ACRONYM</b>", body_bold), Paragraph("<b>EXPANDED DEFINITION</b>", body_bold), Paragraph("<b>ACRONYM</b>", body_bold), Paragraph("<b>EXPANDED DEFINITION</b>", body_bold)],
        [Paragraph("API", body_style), Paragraph("Application Programming Interface", body_style), Paragraph("ML", body_style), Paragraph("Machine Learning", body_style)],
        [Paragraph("AUC", body_style), Paragraph("Area Under the Curve", body_style), Paragraph("NLP", body_style), Paragraph("Natural Language Processing", body_style)],
        [Paragraph("BiLSTM", body_style), Paragraph("Bidirectional Long Short-Term Memory", body_style), Paragraph("OOB", body_style), Paragraph("Out-of-Bag Error Estimate", body_style)],
        [Paragraph("CERT-In", body_style), Paragraph("Computer Emergency Response Team - India", body_style), Paragraph("PVM", body_style), Paragraph("Python Virtual Machine", body_style)],
        [Paragraph("CSS", body_style), Paragraph("Cascading Style Sheets", body_style), Paragraph("RAM", body_style), Paragraph("Random Access Memory", body_style)],
        [Paragraph("DFD", body_style), Paragraph("Data Flow Diagram", body_style), Paragraph("REST", body_style), Paragraph("Representational State Transfer", body_style)],
        [Paragraph("DGA", body_style), Paragraph("Domain Generation Algorithm", body_style), Paragraph("RF", body_style), Paragraph("Random Forest Classifier", body_style)],
        [Paragraph("DNS", body_style), Paragraph("Domain Name System", body_style), Paragraph("ROC", body_style), Paragraph("Receiver Operating Characteristic", body_style)],
        [Paragraph("DOM", body_style), Paragraph("Document Object Model", body_style), Paragraph("ROI", body_style), Paragraph("Return on Investment", body_style)],
        [Paragraph("ER", body_style), Paragraph("Entity Relationship", body_style), Paragraph("SQL", body_style), Paragraph("Structured Query Language", body_style)],
        [Paragraph("FN / FP", body_style), Paragraph("False Negative / False Positive", body_style), Paragraph("SVM", body_style), Paragraph("Support Vector Machine", body_style)],
        [Paragraph("HTML", body_style), Paragraph("Hypertext Markup Language", body_style), Paragraph("TLD", body_style), Paragraph("Top-Level Domain", body_style)],
        [Paragraph("HTTP(S)", body_style), Paragraph("Hypertext Transfer Protocol (Secure)", body_style), Paragraph("TN / TP", body_style), Paragraph("True Negative / True Positive", body_style)],
        [Paragraph("JSON", body_style), Paragraph("JavaScript Object Notation", body_style), Paragraph("UML", body_style), Paragraph("Unified Modeling Language", body_style)],
        [Paragraph("MDI", body_style), Paragraph("Mean Decrease in Impurity", body_style), Paragraph("URL", body_style), Paragraph("Uniform Resource Locator", body_style)],
    ]
    t_abbr = Table(abbr_data, colWidths=[65, 185, 65, 190])
    t_abbr.setStyle(TableStyle([
        ('LINEBELOW', (0,0), (-1,0), 1, PRIMARY_COLOR),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 2),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    elements.append(t_abbr)
    return elements
