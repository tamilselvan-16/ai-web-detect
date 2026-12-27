"""
report_content_ch4_part1.py
===========================
Chapter 4: SYSTEM DESIGN (Part 1 - Pages 47 to 55)
Page 47: 4.1 Design Overview (Architectural Principles & Modularity)
Page 48: 4.2 System Architecture (Multi-Tier Architecture Diagram)
Page 49: 4.2 System Architecture (Contd. - Detailed Layer Walkthrough)
Page 50: 4.3 Data Flow Diagrams - 4.3.1 Level 0 DFD (Context Diagram)
Page 51: 4.3.2 Level 1 DFD (Decomposed Functional Pipeline)
Page 52: 4.3.3 Level 2 DFD (Feature Engineering Engine Sub-Pipeline)
Page 53: 4.4 Use Case Diagram (Actor Matrix & Boundary Diagram)
Page 54: 4.4 Use Case Specifications (Part 1 - UC01 & UC02)
Page 55: 4.4 Use Case Specifications (Part 2 - UC03 & UC04)
"""

from reportlab.platypus import Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
from report_styles import (
    ParagraphStyle,
    chapter_title_style, section_heading_style, subsection_heading_style,
    body_style, body_bold, bullet_style, code_style, make_box_table, PRIMARY_COLOR, ACCENT_COLOR, BORDER_COLOR, BG_LIGHT
)

def get_page_47():
    """Page 47: Chapter 4 - 4.1 Design Overview"""
    elements = []
    elements.append(Paragraph("<b>CHAPTER 4</b>", chapter_title_style))
    elements.append(Paragraph("<b>4.1 DESIGN OVERVIEW:</b>", section_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "System design represents the vital engineering bridge between user requirements, system analysis, and physical implementation. "
        "The overarching architectural goal of the <b>Machine Learning based Online Fraud Detection System</b> is to realize a decoupled, "
        "highly scalable, secure, and low-latency software architecture capable of evaluating suspect web links in real time."
    )
    p2 = (
        "The software architecture adheres strictly to standard software engineering principles, incorporating the <b>Model-View-Controller (MVC)</b> "
        "pattern alongside microservices-style functional separation. Each subsystem—presentation, routing, feature extraction, probabilistic "
        "inference, and persistence—operates independently through formalized interface contracts, ensuring maximum maintainability."
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch4_P47_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 5))
    elements.append(Paragraph(p2, ParagraphStyle('Ch4_P47_2', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 8))
    
    elements.append(Paragraph("<b>Foundational Architectural Principles:</b>", subsection_heading_style))
    elements.append(Spacer(1, 4))
    
    principles = [
        "<b>Modularity and Single Responsibility:</b> Every software module handles exactly one operational task. The feature extractor (`feature_extractor.py`) computes scalar metrics without knowledge of web routing; the model wrapper (`train_model.py`) performs tree evaluation without UI logic; and the controller (`app.py`) coordinates HTTP data flow.",
        "<b>Security by Design & Zero Network Exposure:</b> Feature engineering processes raw string characters strictly in-memory. The architecture prohibits opening live TCP/UDP sockets to suspect domains, completely isolating the host system from network-borne threats.",
        "<b>High Throughput & Sub-Millisecond Scalability:</b> Computational algorithms are optimized for linear time complexity O(L) relative to URL length, ensuring sub-15 millisecond response times under heavy concurrent user loads.",
        "<b>Explainability & Observability:</b> Rather than operating as an opaque black box, every inference pipeline stage emits structured telemetry, generating detailed risk badges, confidence ratings, and persistent audit logs."
    ]
    for pr in principles:
        elements.append(Paragraph(f"• {pr}", ParagraphStyle('Ch4_Princ', parent=bullet_style, fontSize=8.8, leading=13)))
        elements.append(Spacer(1, 3))
    return elements

def get_page_48():
    """Page 48: 4.2 System Architecture (Multi-Tier Architecture Diagram)"""
    elements = []
    elements.append(Paragraph("<b>4.2 SYSTEM ARCHITECTURE:</b>", section_heading_style))
    elements.append(Spacer(1, 6))
    elements.append(Paragraph("The system is organized into a five-tier decoupled architecture separating presentation, controller routing, feature extraction, machine learning inference, and database persistence:", body_style))
    elements.append(Spacer(1, 8))
    
    arch_table_data = [
        [Paragraph("<b>LAYER 1: PRESENTATION & CLIENT DASHBOARD</b><br/>Web Browser Client (HTML5 / Modern Glassmorphism CSS3 / JavaScript ES6+ / Chart.js 4)<br/>[ Single-Page App • URL Input Form • Real-Time Threat Radar • Risk Badge Visualizer • Scan Audit Table ]", ParagraphStyle('Arch1', parent=body_style, alignment=TA_CENTER, fontSize=8.5, leading=12))],
        [Paragraph("↓ &emsp; <i>HTTP POST /api/predict &emsp; | &emsp; HTTP GET /api/history &emsp; | &emsp; HTTP GET /api/stats</i>", ParagraphStyle('Arrow1', parent=body_style, alignment=TA_CENTER, fontName='Helvetica-Oblique', fontSize=7.5, textColor=ACCENT_COLOR))],
        [Paragraph("<b>LAYER 2: APPLICATION CONTROLLER & REST API</b><br/>Flask 3.0.x WSGI Server (app.py)<br/>[ Input Validation • URI Normalization • Route Handlers • Payload Packaging • Error Management ]", ParagraphStyle('Arch2', parent=body_style, alignment=TA_CENTER, fontSize=8.5, leading=12))],
        [Paragraph("↓ &emsp; <i>Raw Normalized URL</i> &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; ↓ &emsp; <i>Commit Audit Records</i>", ParagraphStyle('Arrow2', parent=body_style, alignment=TA_CENTER, fontName='Helvetica-Oblique', fontSize=7.5, textColor=ACCENT_COLOR))],
        [
            Table([
                [
                    Paragraph("<b>LAYER 3: FEATURE EXTRACTION ENGINE</b><br/>(feature_extractor.py)<br/>• Lexical Length & Ratios<br/>• Overall & Host Shannon Entropy<br/>• Brand Mimicry & Token Check<br/>• Delimiter & Special Char Frequencies<br/><b>Outputs: 35-Dimensional Vector</b>", ParagraphStyle('FEBox', parent=body_style, fontSize=7.5, leading=11)),
                    Paragraph("<b>LAYER 5: STORAGE & AUDIT LAYER</b><br/>(SQLite 3 - scans.db)<br/>• Unique Auto-increment Scan ID<br/>• Target URL & UTC Timestamp<br/>• Binary Verdict & Confidence %<br/>• Calibrated Risk Score (0-100%)<br/>• Features JSON Array Blob", ParagraphStyle('DBBox', parent=body_style, fontSize=7.5, leading=11))
                ]
            ], colWidths=[245, 245])
        ],
        [Paragraph("↓ &emsp; <i>Feature Vector [x₁, x₂, ..., x₃₅] (1 × 35 Numerical Array)</i>", ParagraphStyle('Arrow3', parent=body_style, alignment=TA_CENTER, fontName='Helvetica-Oblique', fontSize=7.5, textColor=ACCENT_COLOR))],
        [Paragraph("<b>LAYER 4: MACHINE LEARNING INFERENCE ENGINE</b><br/>Random Forest Ensemble (200 Decision Estimators - rf_model.joblib)<br/>• Tree Traversal & Majority Class Voting [P(Legitimate), P(Phishing)]<br/>• Emits Posterior Calibrated Risk Percentage & Decision Verdict", ParagraphStyle('Arch4', parent=body_style, alignment=TA_CENTER, fontSize=8.5, leading=12))],
    ]
    t = Table(arch_table_data, colWidths=[500])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), BG_LIGHT),
        ('BACKGROUND', (0,2), (-1,2), BG_LIGHT),
        ('BACKGROUND', (0,6), (-1,6), BG_LIGHT),
        ('BOX', (0,0), (-1,0), 1, ACCENT_COLOR),
        ('BOX', (0,2), (-1,2), 1, PRIMARY_COLOR),
        ('BOX', (0,6), (-1,6), 1, ACCENT_COLOR),
        ('GRID', (0,4), (-1,4), 1, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 5),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    elements.append(t)
    elements.append(Spacer(1, 8))
    elements.append(Paragraph("<b>Fig 4.1:</b> Multi-Tier System Architecture and Data Pipeline.", ParagraphStyle('FigCap41', parent=body_style, alignment=TA_CENTER, fontName='Helvetica-Bold', fontSize=8.5)))
    return elements

def get_page_49():
    """Page 49: 4.2 System Architecture (Contd. - Detailed Layer Walkthrough)"""
    elements = []
    elements.append(Paragraph("<b>4.2 SYSTEM ARCHITECTURE (CONTINUED):</b>", section_heading_style))
    elements.append(Paragraph("<b>Detailed Layer-by-Layer Architectural Component Specifications:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    layers_desc = [
        ("Layer 1: Client Presentation Layer", "Executed within the user's web browser, this layer provides a modern single-page dashboard. Built with semantic HTML5, custom CSS3 glassmorphism, and asynchronous JavaScript (Fetch API), it features an interactive URL submission form, real-time risk gauges, animated result cards, and dynamic Chart.js threat radar visualizations."),
        ("Layer 2: Application Controller & REST API Layer", "Implemented in Python using the Flask 3.0 microframework, this layer coordinates application execution. It handles HTTP request dispatching, input sanitization, scheme normalization (prepending `http://` when omitted), error handling, and JSON serialization. It encapsulates business logic away from database and ML primitives."),
        ("Layer 3: Feature Extraction Engine Layer", "A deterministic mathematical engine (`feature_extractor.py`) that extracts 35+ numerical indicators from input URL strings. It calculates lexical token counts, delimiter distributions, brand spoofing flags, and Shannon entropy for both whole URLs and hostnames in under 2 ms, operating with zero external network connectivity."),
        ("Layer 4: Machine Learning Inference Layer", "The core classification subsystem, powered by an ensemble Random Forest model composed of 200 decorrelated decision trees (`rf_model.joblib`). It computes class probabilities via bootstrap aggregation, outputting binary labels ('legitimate' or 'phishing') and continuous risk scores (0–100%)."),
        ("Layer 5: Persistent Storage & Audit Layer", "Backed by SQLite 3, an ACID-compliant embedded database (`scans.db`). It records all user verification transactions, calculated risk metrics, and complete feature JSON blobs with UTC timestamps, ensuring tamper-evident auditability.")
    ]
    for l_title, l_body in layers_desc:
        elements.append(Paragraph(f"<b>• {l_title}:</b> {l_body}", ParagraphStyle('Ch4_Lay', parent=bullet_style, fontSize=8.8, leading=13.5)))
        elements.append(Spacer(1, 4))
    return elements

def get_page_50():
    """Page 50: 4.3 Data Flow Diagrams - 4.3.1 Level 0 DFD (Context Diagram)"""
    elements = []
    elements.append(Paragraph("<b>4.3 DATA FLOW DIAGRAMS (DFD):</b>", section_heading_style))
    elements.append(Paragraph("<b>4.3.1 Level 0 DFD (Context Diagram):</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "The Level 0 Data Flow Diagram (Context Diagram) models the entire platform as a single abstract process (0.0), "
        "delineating the boundary between external entities (Data User, Data Owner, System Administrator) and information flows:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch4_P50_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 10))
    
    dfd0_box = [
        [Paragraph("<b>LEVEL 0 CONTEXT DATA FLOW DIAGRAM (PROCESS 0.0)</b>", ParagraphStyle('D0H', parent=body_bold, alignment=TA_CENTER))],
        [Paragraph(
            "<font face='Courier' size='7.5'>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;+-----------------------------+<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;| &emsp;&emsp;&emsp; DATA USER &emsp;&emsp;&emsp;&emsp;|<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;+-----------------------------+<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;| &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; ^<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; Target URL &emsp;&emsp; | &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; | Threat Verdict, Risk Score<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;v &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; | &amp; Diagnostic Badges<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;+------------------------------------------------+<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;| &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; PROCESS 0.0 &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;|<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;| &emsp;&emsp; MACHINE LEARNING BASED ONLINE FRAUD &emsp;&emsp;|<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;| &emsp;&emsp;&emsp;&emsp;&emsp;&emsp; DETECTION SYSTEM &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;|<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;+------------------------------------------------+<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;^ &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; |<br/>"
            "&emsp;Threat Feeds &amp; &emsp;&emsp;&emsp;&emsp;| &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; | Audit Logs, Scan History<br/>"
            "&emsp;Training Corpora &emsp;&emsp;&emsp;| &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; | &amp; Model Performance Metrics<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;| &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; v<br/>"
            "&emsp;+-----------------------------+ &emsp;&emsp;&emsp; +-----------------------------+<br/>"
            "&emsp;| &emsp;&emsp;&emsp; DATA OWNER &emsp;&emsp;&emsp; | &emsp;&emsp;&emsp; | &emsp;&emsp; SYSTEM ADMINISTRATOR &emsp;|<br/>"
            "&emsp;+-----------------------------+ &emsp;&emsp;&emsp; +-----------------------------+<br/>"
            "</font>",
            body_style
        )]
    ]
    t_d0 = Table(dfd0_box, colWidths=[500])
    t_d0.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (-1,-1), 1, PRIMARY_COLOR),
        ('PADDING', (0,0), (-1,-1), 8),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ]))
    elements.append(t_d0)
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("<b>Fig 4.2:</b> Level 0 Context Data Flow Diagram (DFD).", ParagraphStyle('FigCap42', parent=body_style, alignment=TA_CENTER, fontName='Helvetica-Bold', fontSize=8.5)))
    return elements

def get_page_51():
    """Page 51: 4.3.2 Level 1 DFD (Decomposed Pipeline)"""
    elements = []
    elements.append(Paragraph("<b>4.3.2 LEVEL 1 DFD (FUNCTIONAL DECOMPOSITION):</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "The Level 1 Data Flow Diagram decomposes Process 0.0 into five interconnected functional sub-processes, "
        "illustrating data transformations and interactions with persistent data stores:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch4_P51_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 8))
    
    d1_processes = [
        [Paragraph("<b>Process ID & Name</b>", body_bold), Paragraph("<b>Input Data Flows</b>", body_bold), Paragraph("<b>Operational Function</b>", body_bold), Paragraph("<b>Output Data Flows</b>", body_bold)],
        [Paragraph("<b>1.0 Ingestion & Sanitization</b>", body_style), Paragraph("Raw URL string from Data User", body_style), Paragraph("Validates URI syntax, trims whitespace, prepends protocol scheme if missing.", body_style), Paragraph("Sanitized, normalized URL string", body_style)],
        [Paragraph("<b>2.0 Feature Extraction</b>", body_style), Paragraph("Normalized URL string", body_style), Paragraph("Deconstructs string; computes 35 scalar metrics (entropy, ratios, delimiters, brand tokens).", body_style), Paragraph("35-dimensional float feature vector", body_style)],
        [Paragraph("<b>3.0 Ensemble Classification</b>", body_style), Paragraph("35-dimensional feature vector, `rf_model.joblib`", body_style), Paragraph("Passes vector through 200 decision trees; computes average class probability.", body_style), Paragraph("Predicted class (0/1) & raw probability", body_style)],
        [Paragraph("<b>4.0 Risk Calibration & Tagging</b>", body_style), Paragraph("Raw class probability & feature dictionary", body_style), Paragraph("Scales probability to risk score (0-100%); generates contextual threat factor badges.", body_style), Paragraph("Calibrated risk % and diagnostic badge list", body_style)],
        [Paragraph("<b>5.0 Persistence & Logging</b>", body_style), Paragraph("URL, verdict, risk score, feature JSON", body_style), Paragraph("Opens ACID transaction; writes row into `scans` table in SQLite database.", body_style), Paragraph("Committed `scan_id` & UTC timestamp", body_style)],
    ]
    t_d1 = Table(d1_processes, colWidths=[90, 110, 185, 115])
    t_d1.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), BG_LIGHT),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 4.5),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    elements.append(t_d1)
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("<b>Fig 4.3:</b> Level 1 Decomposed Data Flow Diagram (DFD).", ParagraphStyle('FigCap43', parent=body_style, alignment=TA_CENTER, fontName='Helvetica-Bold', fontSize=8.5)))
    return elements

def get_page_52():
    """Page 52: 4.3.3 Level 2 DFD (Feature Engineering Engine Sub-Pipeline)"""
    elements = []
    elements.append(Paragraph("<b>4.3.3 LEVEL 2 DFD (FEATURE ENGINEERING SUB-PIPELINE):</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "The Level 2 Data Flow Diagram decomposes Process 2.0 (Feature Extraction) into four specialized mathematical sub-processes, "
        "detailing how raw URL characters are transformed into normalized vector components:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch4_P52_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 8))
    
    d2_steps = [
        [Paragraph("<b>Sub-Process</b>", body_bold), Paragraph("<b>Mathematical / Algorithmic Operation</b>", body_bold), Paragraph("<b>Generated Vector Features</b>", body_bold)],
        [
            Paragraph("<b>2.1 Lexical & Length Analysis</b>", body_style),
            Paragraph("Measures string length; tokenizes hostname, path, and query; counts dots, hyphens, underscores, slashes, equal signs, and query parameters.", body_style),
            Paragraph("`url_length`, `hostname_length`, `path_length`, `count_dots`, `count_hyphens`, `count_slashes`, `count_params`", code_style)
        ],
        [
            Paragraph("<b>2.2 Information Entropy Computation</b>", body_style),
            Paragraph("Computes Shannon entropy <i>H(S) = -Σ p(c) log₂ p(c)</i> across the entire URL string and isolated hostname token.", body_style),
            Paragraph("`entropy_url`, `entropy_hostname`", code_style)
        ],
        [
            Paragraph("<b>2.3 Token & Brand Mimicry Checking</b>", body_style),
            Paragraph("Scans tokens against curated dictionaries of sensitive banking/login keywords ('secure', 'bank', 'verify', 'update', 'login', 'account', 'token').", body_style),
            Paragraph("`has_suspicious_word`, `suspicious_word_count`, `brand_in_subdomain`", code_style)
        ],
        [
            Paragraph("<b>2.4 Obfuscation & Encoding Detection</b>", body_style),
            Paragraph("Matches regular expression patterns for raw IPv4/IPv6 addresses, URL shorteners (bit.ly, tinyurl), and punycode prefixes (`xn--`).", body_style),
            Paragraph("`is_ip`, `is_shortened`, `has_punycode`, `digit_ratio`, `special_char_ratio`", code_style)
        ],
    ]
    t_d2 = Table(d2_steps, colWidths=[110, 210, 180])
    t_d2.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), BG_LIGHT),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 5),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    elements.append(t_d2)
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("<b>Fig 4.4:</b> Level 2 Feature Engineering Sub-Pipeline DFD.", ParagraphStyle('FigCap44', parent=body_style, alignment=TA_CENTER, fontName='Helvetica-Bold', fontSize=8.5)))
    return elements

def get_page_53():
    """Page 53: 4.4 Use Case Diagram (Actor Matrix & Boundary Diagram)"""
    elements = []
    elements.append(Paragraph("<b>4.4 USE CASE DIAGRAM:</b>", section_heading_style))
    elements.append(Spacer(1, 6))
    elements.append(Paragraph("The Use Case Diagram defines the behavioral interactions between human actors and platform functional capabilities:", body_style))
    elements.append(Spacer(1, 8))
    
    uc_matrix = [
        [Paragraph("<b>Actor</b>", body_bold), Paragraph("<b>Associated System Use Cases</b>", body_bold), Paragraph("<b>Description & Security Scope</b>", body_bold)],
        [
            Paragraph("<b>Data User</b><br/>(Client / Analyst)", body_style),
            Paragraph("• UC01: Submit URL for Analysis<br/>• UC02: View Real-Time Verdict & Risk Score<br/>• UC03: Inspect Threat Radar Visualization<br/>• UC04: Review Diagnostic Risk Badges<br/>• UC05: View Session Scan History", body_style),
            Paragraph("Public and client interface. Read-only access to model predictions and local session logs.", body_style)
        ],
        [
            Paragraph("<b>Data Owner</b><br/>(Threat Feed Curator)", body_style),
            Paragraph("• UC06: Ingest Labeled Threat Corpora<br/>• UC07: Execute Feature Vector Pipeline<br/>• UC08: Audit Training/Testing Data Split<br/>• UC09: Execute Model Retraining Script<br/>• UC10: Validate Model ROC-AUC Metrics", body_style),
            Paragraph("Responsible for data governance, ground truth auditing, and refreshing serialized model weights.", body_style)
        ],
        [
            Paragraph("<b>Administrator</b><br/>(System Admin)", body_style),
            Paragraph("• UC11: Monitor Platform Verification Volume<br/>• UC12: Audit Complete Database Scan History<br/>• UC13: Delete Specific Records / Purge DB<br/>• UC14: Inspect Model Feature Importances<br/>• UC15: Monitor Server Uptime & API Latency", body_style),
            Paragraph("Privileged administrative access to database maintenance, audit logs, and service infrastructure.", body_style)
        ]
    ]
    t_uc = Table(uc_matrix, colWidths=[105, 230, 165])
    t_uc.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), BG_LIGHT),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 4.5),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    elements.append(t_uc)
    elements.append(Spacer(1, 8))
    elements.append(Paragraph("<b>Table 4.1:</b> Actor-Use Case Responsibility Matrix.", ParagraphStyle('FigCap45', parent=body_style, alignment=TA_CENTER, fontName='Helvetica-Bold', fontSize=8.5)))
    return elements

def get_page_54():
    """Page 54: 4.4 Use Case Specifications (Part 1 - UC01 & UC02)"""
    elements = []
    elements.append(Paragraph("<b>4.4 USE CASE SPECIFICATIONS:</b>", section_heading_style))
    elements.append(Paragraph("<b>Detailed Use Case Specifications (UC01 & UC02):</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    # UC01 Specification
    uc1_data = [
        [Paragraph("<b>Use Case ID: UC01</b>", body_bold), Paragraph("<b>Use Case Name: Submit URL for Analysis</b>", body_bold)],
        [Paragraph("<b>Primary Actor:</b>", body_bold), Paragraph("Data User", body_style)],
        [Paragraph("<b>Pre-Conditions:</b>", body_bold), Paragraph("User has opened the web portal; Flask backend server is active.", body_style)],
        [Paragraph("<b>Trigger:</b>", body_bold), Paragraph("User pastes a target URL into the input field and clicks 'Analyze URL'.", body_style)],
        [Paragraph("<b>Main Success Scenario:</b>", body_bold), Paragraph(
            "1. Client validates that the input field contains non-empty text.<br/>"
            "2. Client issues an asynchronous HTTP POST request to `/api/predict`.<br/>"
            "3. Controller validates and normalizes the URL string.<br/>"
            "4. Feature Extractor generates the 35-dimensional vector.<br/>"
            "5. Random Forest model computes class probabilities.<br/>"
            "6. Database logs transaction and returns HTTP 200 response.",
            body_style
        )],
        [Paragraph("<b>Post-Conditions:</b>", body_bold), Paragraph("Risk score and threat verdict rendered on client dashboard.", body_style)],
    ]
    t_uc1 = Table(uc1_data, colWidths=[130, 370])
    t_uc1.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), BG_LIGHT),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 3.5),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    elements.append(t_uc1)
    elements.append(Spacer(1, 8))
    
    # UC02 Specification
    uc2_data = [
        [Paragraph("<b>Use Case ID: UC02</b>", body_bold), Paragraph("<b>Use Case Name: View Threat Diagnostics & Radar</b>", body_bold)],
        [Paragraph("<b>Primary Actor:</b>", body_bold), Paragraph("Data User", body_style)],
        [Paragraph("<b>Pre-Conditions:</b>", body_bold), Paragraph("UC01 has executed successfully and returned classification payload.", body_style)],
        [Paragraph("<b>Trigger:</b>", body_bold), Paragraph("Arrival of HTTP 200 response containing risk score and feature dictionary.", body_style)],
        [Paragraph("<b>Main Success Scenario:</b>", body_bold), Paragraph(
            "1. Client DOM updates the risk percentage meter and animates gauge.<br/>"
            "2. System evaluates triggered risk badges and renders warning tags.<br/>"
            "3. Chart.js radar canvas updates with normalized feature coordinates.<br/>"
            "4. Scan record is appended to the local session verification table.",
            body_style
        )],
        [Paragraph("<b>Post-Conditions:</b>", body_bold), Paragraph("User visualizes complete multi-dimensional threat diagnostic profile.", body_style)],
    ]
    t_uc2 = Table(uc2_data, colWidths=[130, 370])
    t_uc2.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), BG_LIGHT),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 3.5),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    elements.append(t_uc2)
    return elements

def get_page_55():
    """Page 55: 4.4 Use Case Specifications (Part 2 - UC03 & UC04)"""
    elements = []
    elements.append(Paragraph("<b>4.4 USE CASE SPECIFICATIONS (CONTINUED):</b>", section_heading_style))
    elements.append(Paragraph("<b>Detailed Use Case Specifications (UC03 & UC04):</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    # UC03 Specification
    uc3_data = [
        [Paragraph("<b>Use Case ID: UC03</b>", body_bold), Paragraph("<b>Use Case Name: Retrain Random Forest Model</b>", body_bold)],
        [Paragraph("<b>Primary Actor:</b>", body_bold), Paragraph("Data Owner / Threat Intel Curator", body_style)],
        [Paragraph("<b>Pre-Conditions:</b>", body_bold), Paragraph("New verified threat datasets placed in data repository.", body_style)],
        [Paragraph("<b>Trigger:</b>", body_bold), Paragraph("Data Owner executes `python train_model.py` via CLI or administrative script.", body_style)],
        [Paragraph("<b>Main Success Scenario:</b>", body_bold), Paragraph(
            "1. Script loads raw labeled URLs and performs deduplication.<br/>"
            "2. Batch feature extractor computes 35-dimensional vectors for all URLs.<br/>"
            "3. Stratified split allocates 80% training and 20% test partitions.<br/>"
            "4. Random Forest trains 200 estimators across all CPU cores.<br/>"
            "5. Out-of-Bag (OOB) error and test-set ROC-AUC scores are evaluated.<br/>"
            "6. Optimized model is serialized to `model/rf_model.joblib`.",
            body_style
        )],
        [Paragraph("<b>Post-Conditions:</b>", body_bold), Paragraph("Updated model artifact deployed; Flask service loads new weights.", body_style)],
    ]
    t_uc3 = Table(uc3_data, colWidths=[130, 370])
    t_uc3.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), BG_LIGHT),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 3.5),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    elements.append(t_uc3)
    elements.append(Spacer(1, 8))
    
    # UC04 Specification
    uc4_data = [
        [Paragraph("<b>Use Case ID: UC04</b>", body_bold), Paragraph("<b>Use Case Name: Audit Platform Scan Logs</b>", body_bold)],
        [Paragraph("<b>Primary Actor:</b>", body_bold), Paragraph("System Administrator", body_style)],
        [Paragraph("<b>Pre-Conditions:</b>", body_bold), Paragraph("Administrator authenticated; SQLite database accessible.", body_style)],
        [Paragraph("<b>Trigger:</b>", body_bold), Paragraph("Admin accesses `/api/history` or administrative audit panel.", body_style)],
        [Paragraph("<b>Main Success Scenario:</b>", body_bold), Paragraph(
            "1. Controller executes `SELECT * FROM scans ORDER BY id DESC`.<br/>"
            "2. Returns paginated JSON records containing scan IDs, URLs, verdicts, confidence ratings, and timestamps.<br/>"
            "3. Admin inspects audit trail or triggers deletion of specific log IDs.",
            body_style
        )],
        [Paragraph("<b>Post-Conditions:</b>", body_bold), Paragraph("Complete forensic compliance verified; audit records maintained.", body_style)],
    ]
    t_uc4 = Table(uc4_data, colWidths=[130, 370])
    t_uc4.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), BG_LIGHT),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 3.5),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    elements.append(t_uc4)
    return elements
