"""
report_content_ch4_part2.py
===========================
Chapter 4: SYSTEM DESIGN (Part 2 - Pages 56 to 64)
Page 56: 4.5 Class Diagram (Object-Oriented Architecture)
Page 57: 4.5 Class Diagram Specifications (Method Contracts)
Page 58: 4.6 Entity Relationship (ER) Diagram
Page 59: 4.7 Database Design (Relational Schema & 3NF Normalization)
Page 60: 4.7 Database Design (Contd. - Comprehensive Data Dictionary)
Page 61: 4.8 Input and Output Design (Part 1 - Input Validation & Schemas)
Page 62: 4.8 Input and Output Design (Part 2 - Output Visualizations & Gauge Cards)
Page 63: Supplementary Design: UML Sequence Diagram
Page 64: Supplementary Design: UML Activity Diagram
"""

from reportlab.platypus import Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
from report_styles import (
    ParagraphStyle,
    chapter_title_style, section_heading_style, subsection_heading_style,
    body_style, body_bold, bullet_style, code_style, make_box_table, PRIMARY_COLOR, ACCENT_COLOR, BORDER_COLOR, BG_LIGHT
)

def get_page_56():
    """Page 56: 4.5 Class Diagram (Object-Oriented Architecture)"""
    elements = []
    elements.append(Paragraph("<b>4.5 CLASS DIAGRAM:</b>", section_heading_style))
    elements.append(Spacer(1, 6))
    elements.append(Paragraph("The Class Diagram illustrates the object-oriented design, class relationships, attributes, and methods:", body_style))
    elements.append(Spacer(1, 8))
    
    class_boxes = [
        [
            Paragraph("<b>FeatureExtractor</b><br/>───────────────────────────<br/>- SUSPICIOUS_WORDS: list<br/>- IP_PATTERN: Pattern<br/>- SHORTENERS: Pattern<br/>- TLD_PATTERN: Pattern<br/>───────────────────────────<br/>+ _entropy(s: str): float<br/>+ _digit_ratio(s: str): float<br/>+ _special_ratio(s: str): float<br/>+ extract_features(url: str): dict<br/>+ features_to_list(url: str): list", ParagraphStyle('CBox1', parent=code_style, fontSize=7.2, leading=10.5)),
            Paragraph("<b>FraudClassifier</b><br/>───────────────────────────<br/>- MODEL_PATH: Path<br/>- CLF: RandomForestClassifier<br/>- METRIC_CACHE: dict<br/>───────────────────────────<br/>+ _load_model(): tuple<br/>+ predict_proba(X: list): ndarray<br/>+ predict(X: list): int<br/>+ get_model_info(): dict<br/>+ calculate_risk(probs): float", ParagraphStyle('CBox2', parent=code_style, fontSize=7.2, leading=10.5))
        ],
        [
            Paragraph("<b>FlaskAPIController</b><br/>────────────────────────────────────────────<br/>- app: Flask<br/>- DB_PATH: Path<br/>────────────────────────────────────────────<br/>+ index(): HTMLTemplate<br/>+ api_predict(): JSONResponse<br/>+ api_history(): JSONResponse<br/>+ api_stats(): JSONResponse<br/>+ api_model_info(): JSONResponse<br/>+ api_delete_history(id: int): JSONResponse", ParagraphStyle('CBox3', parent=code_style, fontSize=7.2, leading=10.5)),
            Paragraph("<b>ScanRecord (Entity)</b><br/>───────────────────────────<br/>+ id: int (PK AUTO)<br/>+ url: str (NOT NULL)<br/>+ prediction: str<br/>+ confidence: float<br/>+ risk_score: float<br/>+ features: str (JSON)<br/>+ scanned_at: str (ISO UTC)", ParagraphStyle('CBox4', parent=code_style, fontSize=7.2, leading=10.5))
        ]
    ]
    t = Table(class_boxes, colWidths=[250, 255])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (0,0), 1, ACCENT_COLOR),
        ('BOX', (1,0), (1,0), 1, ACCENT_COLOR),
        ('BOX', (0,1), (0,1), 1, PRIMARY_COLOR),
        ('BOX', (1,1), (1,1), 1, PRIMARY_COLOR),
        ('PADDING', (0,0), (-1,-1), 5),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    elements.append(t)
    elements.append(Spacer(1, 8))
    
    desc = (
        "<b>Architectural Relationships:</b><br/>"
        "• <b>Dependency (Controller → Extractor):</b> `FlaskAPIController` depends on `FeatureExtractor` to transform URLs into vectors.<br/>"
        "• <b>Association (Controller → Classifier):</b> `FlaskAPIController` invokes `FraudClassifier` to query tree class distributions.<br/>"
        "• <b>Persistence Mapping (Controller → ScanRecord):</b> `FlaskAPIController` writes and reads `ScanRecord` entities from SQLite."
    )
    elements.append(Paragraph(desc, ParagraphStyle('ClassDesc', parent=body_style, fontSize=8.5, leading=13)))
    elements.append(Spacer(1, 6))
    elements.append(Paragraph("<b>Fig 4.6:</b> Unified Modeling Language (UML) Class Diagram.", ParagraphStyle('FigCap46', parent=body_style, alignment=TA_CENTER, fontName='Helvetica-Bold', fontSize=8.5)))
    return elements

def get_page_57():
    """Page 57: 4.5 Class Diagram Specifications (Method Contracts)"""
    elements = []
    elements.append(Paragraph("<b>4.5 CLASS SPECIFICATIONS & METHOD CONTRACTS:</b>", section_heading_style))
    elements.append(Spacer(1, 6))
    elements.append(Paragraph("Formal interface specifications and method contracts for the primary domain classes:", body_style))
    elements.append(Spacer(1, 8))
    
    specs = [
        [Paragraph("<b>Class & Method Signature</b>", body_bold), Paragraph("<b>Parameters & Types</b>", body_bold), Paragraph("<b>Return Type & Behavioral Contract</b>", body_bold)],
        [
            Paragraph("`FeatureExtractor.extract_features`", code_style),
            Paragraph("`url: str` (Raw Uniform Resource Locator)", body_style),
            Paragraph("`dict`: Computes 35 key-value pairs (entropy, delimiter counts, ratios, brand flags). O(L) complexity.", body_style)
        ],
        [
            Paragraph("`FeatureExtractor._entropy`", code_style),
            Paragraph("`s: str` (Input string token)", body_style),
            Paragraph("`float`: Calculates Shannon entropy <i>-Σ p log₂ p</i> in bits per character. Zero for empty strings.", body_style)
        ],
        [
            Paragraph("`FraudClassifier.predict_proba`", code_style),
            Paragraph("`X: list` (35-dimensional float vector)", body_style),
            Paragraph("`ndarray`: Returns `[P(legit), P(phishing)]` averaged across all 200 trees in the ensemble.", body_style)
        ],
        [
            Paragraph("`FlaskAPIController.api_predict`", code_style),
            Paragraph("`request.json: {'url': str}`", body_style),
            Paragraph("`JSONResponse`: Returns HTTP 200 containing verdict, risk percentage, diagnostic badges, and scan ID.", body_style)
        ],
        [
            Paragraph("`ScanRecord.to_dict`", code_style),
            Paragraph("`None`", body_style),
            Paragraph("`dict`: Serializes SQLite table row into JSON-compatible dictionary for API response delivery.", body_style)
        ],
    ]
    t_spec = Table(specs, colWidths=[150, 130, 225])
    t_spec.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), BG_LIGHT),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 4.5),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    elements.append(t_spec)
    elements.append(Spacer(1, 10))
    
    p1 = (
        "Strict encapsulation is enforced: all feature calculation methods are pure functions without side effects, "
        "allowing safe multi-threaded execution within the Flask WSGI application server."
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch4_P57_1', parent=body_style, fontSize=9, leading=13.5)))
    return elements

def get_page_58():
    """Page 58: 4.6 Entity Relationship (ER) Diagram"""
    elements = []
    elements.append(Paragraph("<b>4.6 ENTITY RELATIONSHIP (ER) DIAGRAM:</b>", section_heading_style))
    elements.append(Spacer(1, 6))
    elements.append(Paragraph("The Entity Relationship (ER) Diagram models the logical data structure, entity sets, attributes, and relationships:", body_style))
    elements.append(Spacer(1, 8))
    
    er_boxes = [
        [Paragraph("<b>ENTITY RELATIONSHIP DATA MODEL (CROW'S FOOT NOTATION)</b>", ParagraphStyle('ERH', parent=body_bold, alignment=TA_CENTER))],
        [Paragraph(
            "<font face='Courier' size='7.5'>"
            "+-----------------------------+ &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; +-----------------------------+<br/>"
            "| &emsp;&emsp;&emsp;&emsp;&emsp; USERS &emsp;&emsp;&emsp;&emsp;&emsp; | &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; | &emsp;&emsp;&emsp; MODEL_METRICS &emsp;&emsp;&emsp;|<br/>"
            "+-----------------------------+ &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; +-----------------------------+<br/>"
            "| PK user_id &emsp;&emsp;&emsp;: INTEGER &emsp;| &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; | PK model_id &emsp;&emsp;: INTEGER &emsp;|<br/>"
            "| &emsp;&emsp;username &emsp;&emsp;: VARCHAR &emsp;| &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; | &emsp;&emsp;version &emsp;&emsp; : VARCHAR &emsp;|<br/>"
            "| &emsp;&emsp;role &emsp;&emsp;&emsp;&emsp;: VARCHAR &emsp;| &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; | &emsp;&emsp;n_estimators: INTEGER &emsp;|<br/>"
            "| &emsp;&emsp;created_at &emsp;: DATETIME &emsp;| &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; | &emsp;&emsp;accuracy &emsp;&emsp;: FLOAT &emsp;&emsp;|<br/>"
            "+-----------------------------+ &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; | &emsp;&emsp;roc_auc &emsp;&emsp; : FLOAT &emsp;&emsp;|<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;| 1 &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; +-----------------------------+<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;| submits (1:N) &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; ^ 1<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;v N &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; | classifies (1:N)<br/>"
            "+---------------------------------------------------------------+<br/>"
            "| &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; SCANS (AUDIT LOG) &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;|<br/>"
            "+---------------------------------------------------------------+<br/>"
            "| PK id &emsp;&emsp;&emsp;&emsp;&emsp;: INTEGER AUTOINCREMENT &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; |<br/>"
            "| FK user_id &emsp;&emsp;: INTEGER (Nullable - Public Session) &emsp;&emsp;&emsp;&emsp; |<br/>"
            "| FK model_id &emsp;: INTEGER (References MODEL_METRICS) &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;|<br/>"
            "| &emsp;&emsp;url &emsp;&emsp;&emsp;&emsp;: TEXT NOT NULL &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;|<br/>"
            "| &emsp;&emsp;prediction : VARCHAR(20) ('legitimate' / 'phishing') &emsp;|<br/>"
            "| &emsp;&emsp;confidence : FLOAT (0.0 to 100.0%) &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;|<br/>"
            "| &emsp;&emsp;risk_score : FLOAT (Calibrated Probability 0.0-100%) &emsp;|<br/>"
            "| &emsp;&emsp;features &emsp; : JSON / TEXT (35 Scalar Metrics Blob) &emsp;&emsp;&emsp;|<br/>"
            "| &emsp;&emsp;scanned_at : DATETIME (ISO UTC Default CURRENT_TIMESTAMP) |<br/>"
            "+---------------------------------------------------------------+<br/>"
            "</font>",
            body_style
        )]
    ]
    t_er = Table(er_boxes, colWidths=[500])
    t_er.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (-1,-1), 1, PRIMARY_COLOR),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    elements.append(t_er)
    elements.append(Spacer(1, 8))
    elements.append(Paragraph("<b>Fig 4.7:</b> Entity Relationship Data Model Diagram.", ParagraphStyle('FigCap47', parent=body_style, alignment=TA_CENTER, fontName='Helvetica-Bold', fontSize=8.5)))
    return elements

def get_page_59():
    """Page 59: 4.7 Database Design (Relational Schema & 3NF Normalization)"""
    elements = []
    elements.append(Paragraph("<b>4.7 DATABASE DESIGN & NORMALIZATION:</b>", section_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "The persistent data layer is implemented using <b>SQLite 3</b>, an ACID-compliant embedded relational engine. "
        "The schema design satisfies <b>Third Normal Form (3NF)</b>, eliminating data redundancy and update anomalies:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch4_P59_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 8))
    
    ddl_box = [
        [Paragraph("<b>Physical DDL Schema Definition (`scans.db`)</b>", body_bold)],
        [Paragraph(
            "<font face='Courier' size='7.5'>"
            "-- Master Audit Log Table for URL Verifications<br/>"
            "CREATE TABLE IF NOT EXISTS scans (<br/>"
            "&emsp;&emsp;id &emsp;&emsp;&emsp;&emsp;&emsp;INTEGER PRIMARY KEY AUTOINCREMENT,<br/>"
            "&emsp;&emsp;url &emsp;&emsp;&emsp;&emsp; TEXT NOT NULL,<br/>"
            "&emsp;&emsp;prediction &emsp;VARCHAR(20) NOT NULL,<br/>"
            "&emsp;&emsp;confidence &emsp;REAL NOT NULL,<br/>"
            "&emsp;&emsp;risk_score &emsp;REAL NOT NULL,<br/>"
            "&emsp;&emsp;features &emsp;&emsp;TEXT NOT NULL,<br/>"
            "&emsp;&emsp;scanned_at &emsp;DATETIME DEFAULT CURRENT_TIMESTAMP<br/>"
            ");<br/><br/>"
            "-- Index for Accelerated History Queries<br/>"
            "CREATE INDEX IF NOT EXISTS idx_scans_scanned_at ON scans(scanned_at DESC);<br/>"
            "CREATE INDEX IF NOT EXISTS idx_scans_prediction ON scans(prediction);<br/>"
            "</font>",
            body_style
        )]
    ]
    t_ddl = Table(ddl_box, colWidths=[500])
    t_ddl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (-1,-1), 1, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    elements.append(t_ddl)
    elements.append(Spacer(1, 8))
    
    norm_rules = [
        "<b>1NF Compliance:</b> All attributes contain atomic values. The serialized `features` column stores a validated JSON string, preserving relational atomicity.",
        "<b>2NF Compliance:</b> All non-key attributes (`url`, `prediction`, `risk_score`) depend entirely on the primary key `id`.",
        "<b>3NF Compliance:</b> There are no transitive functional dependencies between non-primary key attributes.",
        "<b>WAL Mode Concurrency:</b> Configured with Write-Ahead Logging (`PRAGMA journal_mode=WAL`), allowing concurrent readers without locking."
    ]
    for nr in norm_rules:
        elements.append(Paragraph(f"• {nr}", ParagraphStyle('Ch4_Norm', parent=bullet_style, fontSize=8.8, leading=13)))
        elements.append(Spacer(1, 2.5))
    return elements

def get_page_60():
    """Page 60: 4.7 Database Design (Contd. - Comprehensive Data Dictionary)"""
    elements = []
    elements.append(Paragraph("<b>4.7 DATABASE DESIGN (CONTINUED):</b>", section_heading_style))
    elements.append(Paragraph("<b>Comprehensive Relational Data Dictionary (`scans` Table):</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    dict_data = [
        [Paragraph("<b>Column Name</b>", body_bold), Paragraph("<b>Data Type</b>", body_bold), Paragraph("<b>Null / Constraints</b>", body_bold), Paragraph("<b>Default Value</b>", body_bold), Paragraph("<b>Description & Business Rule</b>", body_bold)],
        [Paragraph("`id`", code_style), Paragraph("INTEGER", body_style), Paragraph("PRIMARY KEY AUTO", body_style), Paragraph("Auto-generated", body_style), Paragraph("Unique monotonically increasing identifier.", body_style)],
        [Paragraph("`url`", code_style), Paragraph("TEXT", body_style), Paragraph("NOT NULL", body_style), Paragraph("None", body_style), Paragraph("Normalized candidate web URL string.", body_style)],
        [Paragraph("`prediction`", code_style), Paragraph("VARCHAR(20)", body_style), Paragraph("NOT NULL", body_style), Paragraph("None", body_style), Paragraph("Class verdict: 'legitimate' or 'phishing'.", body_style)],
        [Paragraph("`confidence`", code_style), Paragraph("REAL (FLOAT)", body_style), Paragraph("NOT NULL", body_style), Paragraph("None", body_style), Paragraph("Winning class probability (0.0 to 100.0%).", body_style)],
        [Paragraph("`risk_score`", code_style), Paragraph("REAL (FLOAT)", body_style), Paragraph("NOT NULL", body_style), Paragraph("None", body_style), Paragraph("Calibrated phishing probability percentage.", body_style)],
        [Paragraph("`features`", code_style), Paragraph("TEXT (JSON)", body_style), Paragraph("NOT NULL", body_style), Paragraph("None", body_style), Paragraph("Serialized JSON blob of all 35 features.", body_style)],
        [Paragraph("`scanned_at`", code_style), Paragraph("DATETIME", body_style), Paragraph("NOT NULL", body_style), Paragraph("CURRENT_TIMESTAMP", code_style), Paragraph("UTC timestamp of verification execution.", body_style)],
    ]
    t_dict = Table(dict_data, colWidths=[70, 75, 95, 90, 175])
    t_dict.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), BG_LIGHT),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 4),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    elements.append(t_dict)
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("<b>Table 4.2:</b> Relational Data Dictionary for Database Tables (`scans`).", ParagraphStyle('FigCap48', parent=body_style, alignment=TA_CENTER, fontName='Helvetica-Bold', fontSize=8.5)))
    return elements

def get_page_61():
    """Page 61: 4.8 Input and Output Design (Part 1 - Input Validation & Schemas)"""
    elements = []
    elements.append(Paragraph("<b>4.8 INPUT AND OUTPUT DESIGN:</b>", section_heading_style))
    elements.append(Paragraph("<b>4.8.1 Input Design, Sanitization & API Schemas:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "Input design focuses on capturing user and programmatic queries accurately while rejecting malformed or malicious payloads. "
        "The system supports two input channels: an interactive web form and a programmatic RESTful JSON API endpoint (`/api/predict`)."
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch4_P61_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 8))
    
    elements.append(Paragraph("<b>Input Validation and Sanitization Rules:</b>", subsection_heading_style))
    elements.append(Spacer(1, 4))
    
    val_rules = [
        "<b>1. Empty & Whitespace Rejection:</b> Input strings containing only spaces or null characters trigger immediate HTTP 400 Bad Request.",
        "<b>2. Length Bound Check:</b> URLs exceeding 2,048 characters (the maximum RFC URI limit) are truncated to prevent memory flooding.",
        "<b>3. Protocol Scheme Normalization:</b> If an input omits `http://` or `https://` (e.g., `paypal-update.com`), the controller prepends `http://` before URL parsing to ensure proper hostname tokenization.",
        "<b>4. Character Encoding Handling:</b> Automatically normalizes percent-encoded sequences (e.g., `%20` → space) and punycode strings."
    ]
    for vr in val_rules:
        elements.append(Paragraph(f"• {vr}", ParagraphStyle('Ch4_VR', parent=bullet_style, fontSize=8.8, leading=13)))
        elements.append(Spacer(1, 2.5))
        
    elements.append(Spacer(1, 6))
    
    req_box = [
        [Paragraph("<b>Sample RESTful JSON Request Payload (`POST /api/predict`)</b>", body_bold)],
        [Paragraph(
            "<font face='Courier' size='7.5'>"
            "POST /api/predict HTTP/1.1<br/>"
            "Host: localhost:5000<br/>"
            "Content-Type: application/json<br/><br/>"
            "{<br/>"
            "&emsp;&emsp;\"url\": \"http://secure-login-paypal.com.verify-account.tk/signin\"<br/>"
            "}<br/>"
            "</font>",
            body_style
        )]
    ]
    t_req = Table(req_box, colWidths=[500])
    t_req.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (-1,-1), 1, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    elements.append(t_req)
    return elements

def get_page_62():
    """Page 62: 4.8 Input and Output Design (Part 2 - Output Visualizations & Gauge Cards)"""
    elements = []
    elements.append(Paragraph("<b>4.8.2 Output Design, Visual Risk Gauges & Payloads:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "Output design ensures that classification results are intuitive, actionable, and mathematically transparent for both human "
        "operators and downstream software systems:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch4_P62_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 6))
    
    resp_box = [
        [Paragraph("<b>Sample JSON Response Payload (`HTTP 200 OK`)</b>", body_bold)],
        [Paragraph(
            "<font face='Courier' size='7.2'>"
            "{<br/>"
            "&emsp;&emsp;\"url\": \"http://secure-login-paypal.com.verify-account.tk/signin\",<br/>"
            "&emsp;&emsp;\"prediction\": \"phishing\",<br/>"
            "&emsp;&emsp;\"is_phishing\": true,<br/>"
            "&emsp;&emsp;\"confidence\": 98.4,<br/>"
            "&emsp;&emsp;\"risk_score\": 98.4,<br/>"
            "&emsp;&emsp;\"risk_level\": \"high\",<br/>"
            "&emsp;&emsp;\"risk_factors\": [<br/>"
            "&emsp;&emsp;&emsp;&emsp;\"Contains suspicious word: 'login'\",<br/>"
            "&emsp;&emsp;&emsp;&emsp;\"Contains suspicious word: 'paypal'\",<br/>"
            "&emsp;&emsp;&emsp;&emsp;\"High hostname entropy (3.82 bits/char)\",<br/>"
            "&emsp;&emsp;&emsp;&emsp;\"Suspicious top-level domain: .tk\",<br/>"
            "&emsp;&emsp;&emsp;&emsp;\"No HTTPS (plain HTTP)\"<br/>"
            "&emsp;&emsp;],<br/>"
            "&emsp;&emsp;\"radar_data\": {\"labels\": [\"Entropy\", \"Length\", \"Tokens\", \"Delimiters\", \"Brand Spoof\"], \"values\": [88, 75, 92, 80, 100]}<br/>"
            "}<br/>"
            "</font>",
            body_style
        )]
    ]
    t_resp = Table(resp_box, colWidths=[500])
    t_resp.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (-1,-1), 1, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 5),
    ]))
    elements.append(t_resp)
    elements.append(Spacer(1, 8))
    
    p2 = (
        "<b>Visual Output Components:</b><br/>"
        "• <b>Status Banner:</b> Green glow for 'Legitimate'; Crimson pulse for 'Phishing Warning'.<br/>"
        "• <b>Continuous Risk Gauge:</b> Animated SVG progress meter mapping calibrated risk (0–100%).<br/>"
        "• <b>Threat Radar Polygon:</b> 5-axis Chart.js radar comparing URL metrics against normal baselines."
    )
    elements.append(Paragraph(p2, ParagraphStyle('Ch4_OutDesc', parent=body_style, fontSize=8.5, leading=12.5)))
    return elements

def get_page_63():
    """Page 63: Supplementary Design: UML Sequence Diagram"""
    elements = []
    elements.append(Paragraph("<b>SUPPLEMENTARY DESIGN: UML SEQUENCE DIAGRAM:</b>", section_heading_style))
    elements.append(Spacer(1, 6))
    elements.append(Paragraph("The Sequence Diagram traces the chronological message exchanges during an asynchronous URL scan lifecycle:", body_style))
    elements.append(Spacer(1, 8))
    
    seq_steps = [
        [Paragraph("<b>Step</b>", body_bold), Paragraph("<b>Sender → Receiver</b>", body_bold), Paragraph("<b>Invocation / Message Description</b>", body_bold), Paragraph("<b>Return Payload / State</b>", body_bold)],
        [Paragraph("1", body_style), Paragraph("Data User → Web UI", body_style), Paragraph("User pastes target URL and clicks 'Analyze URL'", body_style), Paragraph("Form submit event triggered", body_style)],
        [Paragraph("2", body_style), Paragraph("Web UI → Flask API", body_style), Paragraph("Dispatches asynchronous HTTP POST to `/api/predict`", body_style), Paragraph("JSON payload `{'url': target}`", code_style)],
        [Paragraph("3", body_style), Paragraph("Flask API → Feature Extractor", body_style), Paragraph("Invokes `extract_features(url)`", body_style), Paragraph("Tokenization & parsing initiated", body_style)],
        [Paragraph("4", body_style), Paragraph("Feature Extractor → Flask API", body_style), Paragraph("Computes Shannon entropy, delimiters, length ratios", body_style), Paragraph("35-feature dictionary returned", body_style)],
        [Paragraph("5", body_style), Paragraph("Flask API → Random Forest", body_style), Paragraph("Passes feature vector to `predict_proba([vector])`", body_style), Paragraph("Vector traversed across 200 trees", body_style)],
        [Paragraph("6", body_style), Paragraph("Random Forest → Flask API", body_style), Paragraph("Aggregates tree voting; calculates class probabilities", body_style), Paragraph("`[P(legit), P(phishing)]`", code_style)],
        [Paragraph("7", body_style), Paragraph("Flask API → SQLite DB", body_style), Paragraph("Executes `INSERT INTO scans` with verdict & features", body_style), Paragraph("Row written to disk", body_style)],
        [Paragraph("8", body_style), Paragraph("SQLite DB → Flask API", body_style), Paragraph("Confirms transaction commit", body_style), Paragraph("Returns generated `scan_id`", code_style)],
        [Paragraph("9", body_style), Paragraph("Flask API → Web UI", body_style), Paragraph("Serializes results into JSON response", body_style), Paragraph("HTTP 200 JSON payload", body_style)],
        [Paragraph("10", body_style), Paragraph("Web UI → Data User", body_style), Paragraph("Updates status banner, animates gauge, plots radar", body_style), Paragraph("Render complete in &lt;15 ms", body_style)],
    ]
    t_seq = Table(seq_steps, colWidths=[35, 135, 210, 120])
    t_seq.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), BG_LIGHT),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 4),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    elements.append(t_seq)
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("<b>Fig 4.10:</b> UML Sequence Diagram Execution Table for URL Verification Flow.", ParagraphStyle('FigCap410', parent=body_style, alignment=TA_CENTER, fontName='Helvetica-Bold', fontSize=8.5)))
    return elements

def get_page_64():
    """Page 64: Supplementary Design: UML Activity Diagram"""
    elements = []
    elements.append(Paragraph("<b>SUPPLEMENTARY DESIGN: UML ACTIVITY DIAGRAM:</b>", section_heading_style))
    elements.append(Spacer(1, 6))
    elements.append(Paragraph("The Activity Diagram models internal logical control flow, decision branches, and terminal states:", body_style))
    elements.append(Spacer(1, 8))
    
    act_data = [
        [Paragraph("<b>Lifecycle Phase</b>", body_bold), Paragraph("<b>Activity Node</b>", body_bold), Paragraph("<b>Operational Logic & Decision Branching</b>", body_bold)],
        [Paragraph("Initialization", body_style), Paragraph("Start & URL Input", body_style), Paragraph("System enters listening state; user inputs raw URL string into web form.", body_style)],
        [Paragraph("Validation", body_style), Paragraph("Syntax Verification", body_style), Paragraph("Decision: Is input non-empty and well-formed? If NO → Return 400 Bad Request error. If YES → Normalize scheme.", body_style)],
        [Paragraph("Decomposition", body_style), Paragraph("URL String Parsing", body_style), Paragraph("Splits URL into scheme, network location, port, directory path, query string, and fragment.", body_style)],
        [Paragraph("Feature Extraction", body_style), Paragraph("Vector Calculation", body_style), Paragraph("Computes 35 numerical metrics: length counters, delimiter tallies, Shannon entropy, brand keywords, punycode.", body_style)],
        [Paragraph("Inference", body_style), Paragraph("Tree Ensemble Evaluation", body_style), Paragraph("Passes feature vector through 200 decision trees; aggregates individual leaf node class distributions.", body_style)],
        [Paragraph("Risk Evaluation", body_style), Paragraph("Threshold Decision Branch", body_style), Paragraph("Decision: Is Phishing Probability >= 0.50? If YES → Assign 'PHISHING' verdict. If NO → Assign 'LEGITIMATE' verdict.", body_style)],
        [Paragraph("Badge Generation", body_style), Paragraph("Risk Factor Tagging", body_style), Paragraph("Generates contextual risk badges (e.g. 'Suspicious Word', 'Missing HTTPS', 'High Entropy').", body_style)],
        [Paragraph("Persistence", body_style), Paragraph("Audit Record Commit", body_style), Paragraph("Connects to SQLite database; safely writes transaction row into `scans` table with UTC timestamp.", body_style)],
        [Paragraph("Presentation", body_style), Paragraph("Render UI & Visual Badges", body_style), Paragraph("Serializes payload into JSON; client DOM dynamically animates risk gauge, radar chart, and history list.", body_style)],
        [Paragraph("Termination", body_style), Paragraph("End State", body_style), Paragraph("System returns to ready state awaiting next user interaction or administrative query.", body_style)],
    ]
    t_act = Table(act_data, colWidths=[90, 135, 275])
    t_act.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), BG_LIGHT),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 4),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    elements.append(t_act)
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("<b>Fig 4.11:</b> UML Activity Diagram Decision Logic and Control Flow.", ParagraphStyle('FigCap411', parent=body_style, alignment=TA_CENTER, fontName='Helvetica-Bold', fontSize=8.5)))
    return elements
