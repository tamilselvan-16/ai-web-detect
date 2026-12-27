"""
generate_sample_matched_ppt.py
Generates the 9-slide PowerPoint matching the SRM MCA sample presentation format
with increased content size, rich technical points, and optimized typography.
"""

import os
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    blank_layout = prs.slide_layouts[6]

    bg_path = "/app/sample_images/droplet_bg.png"
    logo_path = "/app/sample_images/srm_logo_hd.png"

    BLACK      = RGBColor(0, 0, 0)
    DARK_GRAY  = RGBColor(30, 41, 59)
    GRAY_TEXT  = RGBColor(80, 80, 80)
    WHITE      = RGBColor(255, 255, 255)
    TIER_BG    = RGBColor(248, 250, 252)
    BORDER_COL = RGBColor(170, 185, 205)

    FONT_SERIF = "Times New Roman"

    def apply_background(slide):
        if os.path.exists(bg_path):
            slide.shapes.add_picture(bg_path, 0, 0, width=Inches(13.333), height=Inches(7.5))

    def add_slide_title(slide, title_text, font_size=24):
        title_box = slide.shapes.add_textbox(Inches(1.0), Inches(0.45), Inches(11.333), Inches(0.85))
        tf = title_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        p.text = title_text.upper()
        p.font.name = FONT_SERIF
        p.font.size = Pt(font_size)
        p.font.bold = True
        p.font.color.rgb = BLACK

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 1: Title Slide (Cover Page)
    # ══════════════════════════════════════════════════════════════════════════
    slide1 = prs.slides.add_slide(blank_layout)
    apply_background(slide1)

    if os.path.exists(logo_path):
        slide1.shapes.add_picture(logo_path, Inches(5.35), Inches(0.75), width=Inches(2.6))

    tbox = slide1.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.333), Inches(3.3))
    tf1 = tbox.text_frame
    tf1.word_wrap = True

    p_dept = tf1.paragraphs[0]
    p_dept.alignment = PP_ALIGN.CENTER
    p_dept.text = "DEPARTMENT OF COMPUTER APPLICATIONS"
    p_dept.font.name = FONT_SERIF
    p_dept.font.size = Pt(14)
    p_dept.font.bold = True
    p_dept.font.color.rgb = BLACK
    p_dept.space_after = Pt(20)

    p_title = tf1.add_paragraph()
    p_title.alignment = PP_ALIGN.CENTER
    p_title.text = "MACHINE LEARNING BASED ONLINE FRAUD DETECTION"
    p_title.font.name = FONT_SERIF
    p_title.font.size = Pt(25)
    p_title.font.bold = True
    p_title.font.color.rgb = BLACK
    p_title.space_after = Pt(14)

    p_mini = tf1.add_paragraph()
    p_mini.alignment = PP_ALIGN.CENTER
    p_mini.text = "A PROJECT PRESENTATION"
    p_mini.font.name = FONT_SERIF
    p_mini.font.size = Pt(12.5)
    p_mini.font.bold = True
    p_mini.font.color.rgb = BLACK
    p_mini.space_after = Pt(8)

    p_sub = tf1.add_paragraph()
    p_sub.alignment = PP_ALIGN.CENTER
    p_sub.text = "Submitted in partial fulfillment of the requirements for the degree of"
    p_sub.font.name = FONT_SERIF
    p_sub.font.size = Pt(13)
    p_sub.font.color.rgb = BLACK
    p_sub.space_after = Pt(6)

    p_mca = tf1.add_paragraph()
    p_mca.alignment = PP_ALIGN.CENTER
    p_mca.text = "Master of Computer Applications"
    p_mca.font.name = FONT_SERIF
    p_mca.font.size = Pt(15.5)
    p_mca.font.bold = True
    p_mca.font.color.rgb = BLACK

    # Left box: Submitted by
    left_box = slide1.shapes.add_textbox(Inches(1.8), Inches(5.05), Inches(4.5), Inches(1.3))
    tf_l = left_box.text_frame
    tf_l.word_wrap = True
    p_sub_lbl = tf_l.paragraphs[0]
    p_sub_lbl.alignment = PP_ALIGN.CENTER
    p_sub_lbl.text = "Submitted by"
    p_sub_lbl.font.name = FONT_SERIF
    p_sub_lbl.font.size = Pt(12)
    p_sub_lbl.font.color.rgb = BLACK
    p_sub_lbl.space_after = Pt(3)

    p_name = tf_l.add_paragraph()
    p_name.alignment = PP_ALIGN.CENTER
    p_name.text = "BALAMURUGAN G"
    p_name.font.name = FONT_SERIF
    p_name.font.size = Pt(13.5)
    p_name.font.bold = True
    p_name.font.color.rgb = BLACK
    p_name.space_after = Pt(2)

    p_reg = tf_l.add_paragraph()
    p_reg.alignment = PP_ALIGN.CENTER
    p_reg.text = "Reg No: DC2332306010025"
    p_reg.font.name = FONT_SERIF
    p_reg.font.size = Pt(12.5)
    p_reg.font.color.rgb = BLACK

    # Right box: Project Guide
    right_box = slide1.shapes.add_textbox(Inches(7.0), Inches(5.05), Inches(4.5), Inches(1.3))
    tf_r = right_box.text_frame
    tf_r.word_wrap = True
    p_g_lbl = tf_r.paragraphs[0]
    p_g_lbl.alignment = PP_ALIGN.CENTER
    p_g_lbl.text = "Project Guide"
    p_g_lbl.font.name = FONT_SERIF
    p_g_lbl.font.size = Pt(12)
    p_g_lbl.font.color.rgb = BLACK
    p_g_lbl.space_after = Pt(3)

    p_gname = tf_r.add_paragraph()
    p_gname.alignment = PP_ALIGN.CENTER
    p_gname.text = "Dr. A. THIRUMURTHI RAJA"
    p_gname.font.name = FONT_SERIF
    p_gname.font.size = Pt(13.5)
    p_gname.font.bold = True
    p_gname.font.color.rgb = BLACK
    p_gname.space_after = Pt(2)

    p_gdesig = tf_r.add_paragraph()
    p_gdesig.alignment = PP_ALIGN.CENTER
    p_gdesig.text = "Assistant Professor, SRMIST-DDE"
    p_gdesig.font.name = FONT_SERIF
    p_gdesig.font.size = Pt(12.5)
    p_gdesig.font.color.rgb = BLACK

    date_box = slide1.shapes.add_textbox(Inches(4.5), Inches(6.5), Inches(4.333), Inches(0.5))
    tf_d = date_box.text_frame
    p_date = tf_d.paragraphs[0]
    p_date.alignment = PP_ALIGN.CENTER
    p_date.text = "NOVEMBER 2026"
    p_date.font.name = FONT_SERIF
    p_date.font.size = Pt(12.5)
    p_date.font.bold = True
    p_date.font.color.rgb = BLACK

    # Helper function to add bulleted list content matching sample style
    def add_bullet_content(slide, items, bullet_symbol="➤", font_size=13.5, space_after=12):
        content_box = slide.shapes.add_textbox(Inches(1.3), Inches(1.4), Inches(10.733), Inches(5.6))
        tf = content_box.text_frame
        tf.word_wrap = True

        for i, (bold_prefix, rest_text) in enumerate(items):
            if i == 0:
                p = tf.paragraphs[0]
            else:
                p = tf.add_paragraph()

            p.font.name = FONT_SERIF
            p.space_after = Pt(space_after)

            if bullet_symbol:
                r_bullet = p.add_run()
                r_bullet.text = f"{bullet_symbol}  "
                r_bullet.font.bold = True
                r_bullet.font.size = Pt(font_size)
                r_bullet.font.color.rgb = BLACK

            r_bold = p.add_run()
            r_bold.text = bold_prefix + (" " if not bold_prefix.endswith(":") else " ")
            r_bold.font.bold = True
            r_bold.font.size = Pt(font_size)
            r_bold.font.color.rgb = BLACK

            r_text = p.add_run()
            r_text.text = rest_text
            r_text.font.bold = False
            r_text.font.size = Pt(font_size)
            r_text.font.color.rgb = BLACK

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 2: Abstract (Increased content & clarity)
    # ══════════════════════════════════════════════════════════════════════════
    slide2 = prs.slides.add_slide(blank_layout)
    apply_background(slide2)
    add_slide_title(slide2, "ABSTRACT")

    abstract_items = [
        ("Online Fraud and Phishing Threats:", "With the exponential expansion of digital payments, online banking, and e-commerce, over 85% of cyberattacks start with crafted deceptive links mimicking legitimate portals to steal credentials, credit card PINs, and personal identity data."),
        ("Online Fraud Detector System:", "An end-to-end intelligent web-based platform that inspects candidate URLs in real time to classify them as Safe (Legitimate) or Fraudulent (Phishing) before user access occurs."),
        ("Lexical Feature Engineering:", "Decomposes any candidate URL into 37 distinct mathematical and structural features (such as Shannon entropy, character lengths, special delimiters, brand keywords, and IP usage) strictly from the URL character text."),
        ("Zero Socket Safety Isolation:", "The system processes links completely in-memory without establishing any TCP connection to the suspicious destination server, ensuring 100% immunity to drive-by downloads and browser exploits."),
        ("Ensemble Machine Learning:", "Powered by a trained Random Forest classifier with 200 decision trees, delivering 97.2% classification accuracy and an ROC-AUC of 0.99 with an execution latency under 15 milliseconds."),
        ("Interactive Dashboard & Audit Logging:", "Integrates a responsive dark-themed web interface with live risk gauges, Chart.js radar threat plots, and persistent SQLite scan history for comprehensive forensic tracking.")
    ]
    add_bullet_content(slide2, abstract_items, bullet_symbol="➤", font_size=13, space_after=10)

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 3: Objectives (Increased content)
    # ══════════════════════════════════════════════════════════════════════════
    slide3 = prs.slides.add_slide(blank_layout)
    apply_background(slide3)
    add_slide_title(slide3, "OBJECTIVES")

    objectives_items = [
        ("Automated Phishing URL Detection:", "To identify fraudulent, phishing, and scam web links in real time before user credentials or financial assets are compromised."),
        ("Comprehensive Lexical Feature Extraction:", "To extract 37 distinct lexical, statistical, and structural features from raw URL strings without requiring human intervention or remote webpage downloads."),
        ("Proactive Zero-Hour Threat Protection:", "To detect newly registered, polymorphic scam URLs immediately upon their very first appearance, eliminating the time-lag of traditional blacklist repositories."),
        ("Client-Side Safety Isolation:", "To evaluate suspect web links strictly in computer memory without opening hazardous network sockets to cybercriminals' servers."),
        ("High-Accuracy Ensemble Classification:", "To train and evaluate an ensemble Random Forest model with 200 decision trees achieving over 97% accuracy, high precision, and minimal false alarms."),
        ("Explainable AI & Interactive Dashboard:", "To design a clean, responsive single-page web dashboard providing transparent 0–100% risk gauges, color-coded badges, and Chart.js feature radar plots."),
        ("Audit & Historical Telemetry Logging:", "To maintain an embedded SQLite database to log every analyzed URL, confidence rating, timestamp, and feature vector for compliance and forensic review.")
    ]
    add_bullet_content(slide3, objectives_items, bullet_symbol="✓", font_size=12.5, space_after=9)

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 4: Existing System (Increased content)
    # ══════════════════════════════════════════════════════════════════════════
    slide4 = prs.slides.add_slide(blank_layout)
    apply_background(slide4)
    add_slide_title(slide4, "EXISTING SYSTEM")

    existing_items = [
        ("Manual User Verification:", "Non-technical users depend on visual URL inspection or public security advisories to spot deceptive links, leading to severe human error and credential loss."),
        ("Static Blacklist Repositories:", "Legacy architectures rely on centralized blacklist feeds (such as Google Safe Browsing and PhishTank) that store hashed lists of confirmed malicious domain names."),
        ("Periodic Sync Latency:", "Client browsers and enterprise gateways periodically download delta update files every 30 to 120 minutes, leaving a massive window of exposure for active campaigns."),
        ("Zero-Hour Blindspot Vulnerability:", "Static blacklists are inherently reactive; they cannot flag newly created phishing URLs until multiple users fall victim and manual verification is completed."),
        ("Dangerous Dynamic Web Scraping:", "Some sandbox scanners download the remote HTML, CSS, and JavaScript to inspect DOM elements, exposing the scanning host to zero-day browser exploits and malware."),
        ("Vulnerability to Bot Cloaking & Evasion:", "Modern attackers deploy bot-detection scripts that display harmless pages to security crawlers while routing real human victims to fraudulent phishing portals."),
        ("Exorbitant Enterprise Licensing Costs:", "Commercial threat feeds and sandbox hardware firewalls cost between $15,000 and $45,000 annually, making them unaffordable for SMEs and ordinary web users.")
    ]
    add_bullet_content(slide4, existing_items, bullet_symbol="❑", font_size=12.5, space_after=9)

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 5: Proposed System (Increased content)
    # ══════════════════════════════════════════════════════════════════════════
    slide5 = prs.slides.add_slide(blank_layout)
    apply_background(slide5)
    add_slide_title(slide5, "PROPOSED SYSTEM")

    proposed_items = [
        ("Intelligent Machine Learning Paradigm:", "Replaces slow, static blacklists with an autonomous mathematical classifier that evaluates lexical URL patterns directly in real time."),
        ("Proactive Zero-Hour Threat Detection:", "Flags brand-new, unseen phishing websites immediately by identifying structural anomalies (such as high entropy and token counts) on their first appearance."),
        ("Safe In-Memory Feature Engineering:", "Computes 37 unique features (lengths, delimiters, Shannon entropy, brand keywords, IP addresses) purely as text strings without establishing external connections."),
        ("Lightning-Fast Response Latency:", "Feature extraction (~2ms) and Random Forest tree traversal (~8ms) execute in under 15 milliseconds on commodity computer CPUs."),
        ("Ensemble Random Forest Classification:", "Traverses 200 decorrelated decision trees using majority voting to compute calibrated probabilities, achieving 97.2% accuracy and 0.99 ROC-AUC."),
        ("Explainable Threat Scoring & Visualization:", "Delivers an interactive 0–100% risk percentage gauge, color-coded safety badges (Green = Safe, Red = Phishing), and multi-axis Chart.js radar plots."),
        ("100% Open-Source & Self-Contained:", "Constructed entirely with open-source tools with zero recurring software licenses, complete data privacy, and zero external API dependencies.")
    ]
    add_bullet_content(slide5, proposed_items, bullet_symbol="❑", font_size=12.5, space_after=9)

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 6: Technologies Used for Development (Enhanced Table)
    # ══════════════════════════════════════════════════════════════════════════
    slide6 = prs.slides.add_slide(blank_layout)
    apply_background(slide6)
    add_slide_title(slide6, "TECHNOLOGIES USED FOR DEVELOPMENT")

    table_shape = slide6.shapes.add_table(11, 2, Inches(1.8), Inches(1.4), Inches(9.733), Inches(5.4))
    table = table_shape.table
    table.columns[0].width = Inches(3.6)
    table.columns[1].width = Inches(6.133)

    tech_data = [
        ("COMPONENT", "PURPOSE & SPECIFICATION"),
        ("Frontend Application", "HTML5, CSS3, Modern ES6+ JavaScript for responsive single-page web UI"),
        ("UI Styling Framework", "Glassmorphism dark theme, modern design tokens, CSS flexbox and grid"),
        ("Backend Framework", "Python 3.12 and Flask 3.x WSGI framework managing RESTful API endpoints"),
        ("Production Web Server", "Gunicorn 22.0 WSGI HTTP server with multi-worker concurrent request execution"),
        ("Reverse Proxy & Gateway", "Nginx (Alpine Linux) on port 8080 managing SSL termination and static caching"),
        ("Machine Learning Algorithm", "Scikit-learn 1.3+ Random Forest Classifier with 200 estimators and balanced weights"),
        ("Feature Engineering Engine", "tldextract, Python re module, and Shannon entropy algorithms (37 features)"),
        ("Data Manipulation & Math", "Pandas 2.0+ and NumPy 1.24+ for numerical vectorization and data frames"),
        ("Data Visualization Engine", "Chart.js 4 rendering real-time radar threat plots, risk gauges, and trend charts"),
        ("Storage & DevOps Stack", "SQLite3 embedded database and Docker Compose for seamless container orchestration")
    ]

    for row_idx, (col0, col1) in enumerate(tech_data):
        row = table.rows[row_idx]
        cell0, cell1 = row.cells[0], row.cells[1]

        cell0.text = col0
        cell1.text = col1

        for c in (cell0, cell1):
            p = c.text_frame.paragraphs[0]
            p.font.name = FONT_SERIF
            p.alignment = PP_ALIGN.LEFT
            if row_idx == 0:
                p.alignment = PP_ALIGN.CENTER
                p.font.bold = True
                p.font.size = Pt(13)
                p.font.color.rgb = BLACK
            else:
                p.font.size = Pt(11.5)
                p.font.color.rgb = BLACK

        if row_idx == 0:
            cell0.text_frame.paragraphs[0].font.bold = True
            cell1.text_frame.paragraphs[0].font.bold = True
        else:
            cell0.text_frame.paragraphs[0].font.bold = True

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 7: Feasibility Study (Increased content)
    # ══════════════════════════════════════════════════════════════════════════
    slide7 = prs.slides.add_slide(blank_layout)
    apply_background(slide7)
    add_slide_title(slide7, "FEASIBILITY STUDY")

    feas_items = [
        ("1)  User-Friendly Interface & Usability:", "The single-page web dashboard is engineered for effortless operation; users simply paste a candidate link and receive an instant, color-coded verdict (Green = Safe, Red = Phishing) with clear visual explanation."),
        ("2)  Easy Scan Management & Forensic History:", "Users and administrators can access, search, and review historical URL scan logs, confidence ratings, and timestamps in real time, satisfying compliance and audit requirements."),
        ("3)  Automated Processing & High-Throughput Speed:", "Feature extraction and Random Forest inference execute in under 15 milliseconds, introducing zero perceptible latency into user web browsing or payment flows."),
        ("4)  Zero Additional Hardware Infrastructure Cost:", "The system runs smoothly on commodity consumer computers (Intel Core i3/i5, 4GB RAM) without requiring expensive GPU accelerators or specialized server clusters."),
        ("5)  100% Open-Source Economic Viability:", "Built entirely with free, open-source software libraries, completely eliminating expensive annual commercial security feed subscriptions (saving $15,000–$45,000 per year)."),
        ("6)  Legal and Data Privacy Compliance:", "All feature analysis and database operations occur locally within the host environment; no user browsing telemetry or URLs are shared with third-party servers, ensuring full GDPR compliance.")
    ]
    add_bullet_content(slide7, feas_items, bullet_symbol="", font_size=12.5, space_after=11)

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 8: System Architecture (Increased content & clarity)
    # ══════════════════════════════════════════════════════════════════════════
    slide8 = prs.slides.add_slide(blank_layout)
    apply_background(slide8)
    add_slide_title(slide8, "SYSTEM ARCHITECTURE")

    tiers = [
        ("TIER 1 - PRESENTATION / CLIENT DASHBOARD", "Single-Page Web UI (HTML5/CSS3/JS)  •  URL Input Field  •  Real-Time Safe/Phishing Verdict Badge  •  0–100% Risk Gauge  •  Chart.js Radar Threat Plot  •  Session History"),
        ("TIER 2 - REVERSE PROXY & GATEWAY (NGINX)", "Nginx Reverse Proxy on Port 8080  •  Static Asset Delivery (/static/)  •  Upstream Request Forwarding to Gunicorn  •  Connection Throttling & DDoS Mitigation"),
        ("TIER 3 - API ORCHESTRATION (FLASK & GUNICORN)", "Gunicorn WSGI Multi-Worker Server  •  Flask 3.x Framework  •  RESTful Endpoints: /api/predict (POST), /api/history (GET/DELETE), /api/stats (GET), /api/model-info (GET)"),
        ("TIER 4 - ML PROCESSING & FEATURE ENGINEERING", "Lexical Feature Engine (feature_extractor.py: 37 Features)  •  Ensemble Random Forest (train_model.py / rf_model.joblib: 200 Trees)  •  Calibrated Probability Estimator"),
        ("TIER 5 - DATA PERSISTENCE & STORAGE (SQLITE)", "Embedded Relational Database (scans.db)  •  Full Scan Audit Logs (URL, prediction, confidence, risk_score)  •  37-Feature JSON Blobs  •  ISO UTC Timestamps"),
        ("TIER 6 - INTERACTIVE EXPERIMENTATION RUNTIME", "Jupyter Notebook Environment on Port 8888  •  Quay.io/jupyter/scipy-notebook Container  •  Exploratory Data Analysis (Fraud_Detection_Analysis.ipynb)")
    ]

    tier_top = 1.38
    tier_height = 0.83
    tier_gap = 0.11

    for i, (thead, tdesc) in enumerate(tiers):
        y_pos = tier_top + i * (tier_height + tier_gap)
        box = slide8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.3), Inches(y_pos), Inches(10.733), Inches(tier_height))
        box.fill.solid()
        box.fill.fore_color.rgb = TIER_BG
        box.line.color.rgb = BORDER_COL
        box.line.width = Pt(1.2)

        tf_t = box.text_frame
        tf_t.word_wrap = True
        tf_t.margin_left = Inches(0.2)
        tf_t.margin_top = Inches(0.08)

        p1 = tf_t.paragraphs[0]
        p1.text = thead
        p1.font.name = FONT_SERIF
        p1.font.size = Pt(12)
        p1.font.bold = True
        p1.font.color.rgb = BLACK
        p1.space_after = Pt(2)

        p2 = tf_t.add_paragraph()
        p2.text = tdesc
        p2.font.name = FONT_SERIF
        p2.font.size = Pt(10.5)
        p2.font.color.rgb = DARK_GRAY

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 9: Fraud Detection Analysis (Increased content)
    # ══════════════════════════════════════════════════════════════════════════
    slide9 = prs.slides.add_slide(blank_layout)
    apply_background(slide9)
    add_slide_title(slide9, "FRAUD DETECTION ANALYSIS (JUPYTER NOTEBOOK)", font_size=20)

    notebook_items = [
        ("1)  Interactive Data Science Workspace:", "Runs in a dedicated Docker container on port 8888, directly mounted to the project directory (/home/jovyan/work) for real-time model verification, testing, and viva evaluation."),
        ("2)  Automated Dependency Installation:", "Executes in-notebook package management to dynamically load essential machine-learning libraries (tldextract, joblib, scikit-learn, pandas, seaborn)."),
        ("3)  Model Performance Verification:", "Loads the pre-trained Random Forest model and metadata, confirming 97.2% test accuracy, 0.99 ROC-AUC score, and 5-fold cross-validation reliability."),
        ("4)  Top-15 Feature Importance Visualization:", "Generates a horizontal Seaborn bar chart displaying the most decisive fraud indicators (Shannon entropy, URL length, delimiter counts, digit ratios, and brand keywords)."),
        ("5)  Confusion Matrix Heatmap:", "Produces an annotated 2x2 visual confusion matrix demonstrating high true-positive detection, low false-positive rates, and minimal false alarms."),
        ("6)  Comparative Feature Inspection:", "Provides a side-by-side DataFrame comparing all 37 extracted features for a genuine banking link (paypal.com) versus a crafted phishing URL (paypal-verify.xyz)."),
        ("7)  Live Interactive URL Testing Widget:", "Includes a custom test_url() Python function enabling examiners and students to type custom candidate links and observe immediate real-time predictions.")
    ]
    add_bullet_content(slide9, notebook_items, bullet_symbol="", font_size=12.5, space_after=9)

    output_path = "/app/Online_Fraud_Detection_SRM_Template.pptx"
    prs.save(output_path)
    print(f"[OK] Successfully updated presentation at: {output_path}")

if __name__ == "__main__":
    create_presentation()
