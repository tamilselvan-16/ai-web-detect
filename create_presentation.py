"""
create_presentation.py
Generates a professional 9-slide PowerPoint presentation (.pptx)
for 'Machine Learning based online fraud detection'.
"""

import sys
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def build_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # Color Palette
    NAVY_DARK   = RGBColor(15, 23, 42)      # #0F172A
    SLATE_DARK  = RGBColor(30, 41, 59)      # #1E293B
    BLUE_ACCENT = RGBColor(37, 99, 235)     # #2563EB
    BLUE_LIGHT  = RGBColor(239, 246, 255)   # #EFF6FF
    BORDER_COL  = RGBColor(203, 213, 225)   # #CBD5E1
    WHITE       = RGBColor(255, 255, 255)
    GRAY_TEXT   = RGBColor(71, 85, 105)     # #475569
    DARK_TEXT   = RGBColor(15, 23, 42)      # #0F172A
    RED_ACCENT  = RGBColor(220, 38, 38)     # #DC2626
    GREEN_ACC   = RGBColor(22, 163, 74)     # #16A34A

    blank_layout = prs.slide_layouts[6]

    def add_header(slide, title_text, category_text):
        # Header banner
        header_shape = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(0.4), Inches(11.733), Inches(1.1)
        )
        header_shape.fill.solid()
        header_shape.fill.fore_color.rgb = WHITE
        header_shape.line.color.rgb = BLUE_ACCENT
        header_shape.line.width = Pt(1.5)

        tf = header_shape.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.25)
        tf.margin_top = Inches(0.12)

        p_cat = tf.paragraphs[0]
        p_cat.text = category_text.upper()
        p_cat.font.size = Pt(11)
        p_cat.font.bold = True
        p_cat.font.color.rgb = BLUE_ACCENT
        p_cat.font.name = "Arial"

        p_title = tf.add_paragraph()
        p_title.text = title_text
        p_title.font.size = Pt(22)
        p_title.font.bold = True
        p_title.font.color.rgb = NAVY_DARK
        p_title.font.name = "Arial"

    def add_footer(slide, current_page):
        footer_box = slide.shapes.add_textbox(Inches(0.8), Inches(6.9), Inches(11.733), Inches(0.4))
        tf = footer_box.text_frame
        p = tf.paragraphs[0]
        p.text = f"Machine Learning Based Online Fraud Detection  |  MCA Project Presentation  |  Slide {current_page} of 9"
        p.font.size = Pt(9.5)
        p.font.color.rgb = GRAY_TEXT
        p.font.name = "Arial"

    def create_card(slide, left, top, width, height, title, items, border_color=BORDER_COL, bg_color=WHITE):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1.2)

        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.25)
        tf.margin_right = Inches(0.25)
        tf.margin_top = Inches(0.2)
        tf.margin_bottom = Inches(0.2)

        if title:
            p_head = tf.paragraphs[0]
            p_head.text = title
            p_head.font.size = Pt(15)
            p_head.font.bold = True
            p_head.font.color.rgb = BLUE_ACCENT
            p_head.font.name = "Arial"
            p_head.space_after = Pt(8)
            first_bullet = True
        else:
            first_bullet = False

        for i, item in enumerate(items):
            if first_bullet and i == 0:
                p = tf.add_paragraph()
            elif not title and i == 0:
                p = tf.paragraphs[0]
            else:
                p = tf.add_paragraph()

            p.space_after = Pt(6)
            p.font.name = "Arial"

            # Parse bold prefix like "• Header: details"
            if ":" in item:
                prefix, rest = item.split(":", 1)
                r1 = p.add_run()
                r1.text = prefix + ":"
                r1.font.bold = True
                r1.font.size = Pt(11.5)
                r1.font.color.rgb = NAVY_DARK

                r2 = p.add_run()
                r2.text = rest
                r2.font.bold = False
                r2.font.size = Pt(11.5)
                r2.font.color.rgb = DARK_TEXT
            else:
                r = p.add_run()
                r.text = item
                r.font.size = Pt(11.5)
                r.font.color.rgb = DARK_TEXT

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 1: Cover / Title Page (As requested: Page 1)
    # ══════════════════════════════════════════════════════════════════════════
    slide1 = prs.slides.add_slide(blank_layout)

    # Background banner
    bg = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = NAVY_DARK
    bg.line.fill.background()

    # Title Card
    tcard = slide1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.2), Inches(1.0), Inches(10.933), Inches(5.5))
    tcard.fill.solid()
    tcard.fill.fore_color.rgb = WHITE
    tcard.line.color.rgb = BLUE_ACCENT
    tcard.line.width = Pt(2.5)

    tf1 = tcard.text_frame
    tf1.word_wrap = True
    tf1.margin_left = Inches(0.5)
    tf1.margin_right = Inches(0.5)
    tf1.margin_top = Inches(0.4)

    p0 = tf1.paragraphs[0]
    p0.alignment = PP_ALIGN.CENTER
    p0.text = "SRM INSTITUTE OF SCIENCE AND TECHNOLOGY"
    p0.font.size = Pt(15)
    p0.font.bold = True
    p0.font.color.rgb = GRAY_TEXT
    p0.font.name = "Arial"
    p0.space_after = Pt(4)

    p_deg = tf1.add_paragraph()
    p_deg.alignment = PP_ALIGN.CENTER
    p_deg.text = "DEPARTMENT OF COMPUTER APPLICATIONS  |  MASTER OF COMPUTER APPLICATIONS (MCA)"
    p_deg.font.size = Pt(11)
    p_deg.font.bold = True
    p_deg.font.color.rgb = BLUE_ACCENT
    p_deg.font.name = "Arial"
    p_deg.space_after = Pt(20)

    p_main = tf1.add_paragraph()
    p_main.alignment = PP_ALIGN.CENTER
    p_main.text = "MACHINE LEARNING BASED ONLINE FRAUD DETECTION"
    p_main.font.size = Pt(26)
    p_main.font.bold = True
    p_main.font.color.rgb = NAVY_DARK
    p_main.font.name = "Arial"
    p_main.space_after = Pt(12)

    p_sub = tf1.add_paragraph()
    p_sub.alignment = PP_ALIGN.CENTER
    p_sub.text = "A Project Presentation on Real-Time Phishing URL Classification Using Random Forest"
    p_sub.font.size = Pt(13)
    p_sub.font.color.rgb = GRAY_TEXT
    p_sub.font.name = "Arial"
    p_sub.space_after = Pt(30)

    # Details Grid inside Title
    p_det1 = tf1.add_paragraph()
    p_det1.alignment = PP_ALIGN.CENTER
    p_det1.text = "Submitted by: BALAMURUGAN G  |  Register No: DC2332306010025"
    p_det1.font.size = Pt(13.5)
    p_det1.font.bold = True
    p_det1.font.color.rgb = BLUE_ACCENT
    p_det1.font.name = "Arial"
    p_det1.space_after = Pt(6)

    p_det2 = tf1.add_paragraph()
    p_det2.alignment = PP_ALIGN.CENTER
    p_det2.text = "Under the Guidance of: Dr. A. THIRUMURTHI RAJA, M.C.A., M.E., Ph.D. (Assistant Professor)"
    p_det2.font.size = Pt(12)
    p_det2.font.color.rgb = DARK_TEXT
    p_det2.font.name = "Arial"
    p_det2.space_after = Pt(16)

    p_det3 = tf1.add_paragraph()
    p_det3.alignment = PP_ALIGN.CENTER
    p_det3.text = "Academic Year 2026"
    p_det3.font.size = Pt(11)
    p_det3.font.color.rgb = GRAY_TEXT
    p_det3.font.name = "Arial"

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 2: Abstract
    # ══════════════════════════════════════════════════════════════════════════
    slide2 = prs.slides.add_slide(blank_layout)
    add_header(slide2, "Project Abstract", "Overview & Significance")
    add_footer(slide2, 2)

    col1_items = [
        "• Project Scope: Real-time intelligent web application designed to detect fraudulent, phishing, and scam URLs before user accounts are compromised.",
        "• Threat Environment: Digital payment systems (UPI, net banking) and e-commerce growth have led to over 85% of cyberattacks initiating via deceptive links.",
        "• Core Attack Vector: Fraudsters create identical replicas of legitimate websites to steal credentials, credit card PINs, and personal identity data.",
        "• Foundational Technique: Uses Lexical Feature Engineering to extract 37 distinct mathematical and structural features strictly from the URL character string."
    ]
    create_card(slide2, Inches(0.8), Inches(1.7), Inches(5.7), Inches(4.9), "Background & Problem", col1_items)

    col2_items = [
        "• Safe Architecture: The system never visits or downloads the remote website, completely protecting the user from malware and drive-by scripts.",
        "• Machine Learning Engine: Powered by a trained Random Forest Classifier with 200 decision trees for robust non-linear decision making.",
        "• Empirical Results: Demonstrates 97.2% classification accuracy and an ROC-AUC score of 0.99 on balanced test datasets.",
        "• Sub-15ms Latency: Feature extraction and classification execute in under 15 milliseconds on standard computer CPUs.",
        "• Explainable Delivery: Outputs clear risk percentages (0–100%) and radar plots explaining specific risk factors to end-users."
    ]
    create_card(slide2, Inches(6.833), Inches(1.7), Inches(5.7), Inches(4.9), "Proposed Solution & Results", col2_items)

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 3: Objectives
    # ══════════════════════════════════════════════════════════════════════════
    slide3 = prs.slides.add_slide(blank_layout)
    add_header(slide3, "Project Objectives", "Goals & Targets")
    add_footer(slide3, 3)

    obj_col1 = [
        "• Real-Time Threat Classification: Build an automated system that classifies any candidate web link as Legitimate or Phishing within milliseconds.",
        "• Automated Feature Extraction: Program an intelligent engine to extract 37 lexical features (lengths, character counts, ratios, entropy) without human effort.",
        "• Zero-Hour Threat Detection: Detect newly minted fraudulent URLs on their very first appearance, eliminating the delays of static blacklists.",
        "• Client-Side Safety Isolation: Analyze URLs safely in-memory so that client machines are never exposed to remote browser exploits or dangerous scripts."
    ]
    create_card(slide3, Inches(0.8), Inches(1.7), Inches(5.7), Inches(4.9), "Core Functional Objectives", obj_col1)

    obj_col2 = [
        "• High Accuracy & Minimal False Alarms: Train an ensemble Random Forest model to achieve over 95% accuracy and an ROC-AUC score greater than 0.98.",
        "• Transparent Explainability (XAI): Provide clear, interpretable visual evidence (risk badges, gauges, and radar charts) explaining why a link is unsafe.",
        "• Interactive Web Interface: Develop a single-page web dashboard using Flask and Chart.js for effortless copy-paste verification by any user.",
        "• Comprehensive Audit History: Persist every scanned URL, risk score, and feature vector in an embedded SQLite database for forensic reporting."
    ]
    create_card(slide3, Inches(6.833), Inches(1.7), Inches(5.7), Inches(4.9), "Architectural & User Objectives", obj_col2)

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 4: Existing System
    # ══════════════════════════════════════════════════════════════════════════
    slide4 = prs.slides.add_slide(blank_layout)
    add_header(slide4, "Existing System Analysis", "Legacy Defenses & Limitations")
    add_footer(slide4, 4)

    exist_col1 = [
        "• Static Blacklists: Relies on centralized databases (e.g., Google Safe Browsing, PhishTank, OpenPhish) that store lists of known malicious links.",
        "• Periodic Sync Mechanism: Browsers and security proxies download delta blacklist updates every 30 to 120 minutes.",
        "• Signature Matching: Matches exact domain names and IP addresses against pre-compiled threat feeds.",
        "• Sandboxed Dynamic Crawlers: Enterprise gateways download remote web pages into virtual machines to inspect HTML DOM and JavaScript execution."
    ]
    create_card(slide4, Inches(0.8), Inches(1.7), Inches(5.7), Inches(4.9), "How Existing Systems Work", exist_col1)

    exist_col2 = [
        "• Zero-Hour Blindspot: Completely ineffective against new scam links; cannot block a URL until victims are already scammed and report it.",
        "• High Update Latency: Takes hours to days for manual threat verification, while modern phishing sites live for only 4 to 8 hours.",
        "• Dangerous Client Exposure: Dynamic scanners must fetch the suspicious webpage, risking drive-by malware infections.",
        "• Evaded by Bot Cloaking: Hackers program servers to detect security crawlers and show harmless pages while attacking real victims.",
        "• Prohibitive Licensing Costs: Enterprise commercial threat intelligence feeds cost between $15,000 and $45,000 annually."
    ]
    create_card(slide4, Inches(6.833), Inches(1.7), Inches(5.7), Inches(4.9), "Critical Limitations & Vulnerabilities", exist_col2, border_color=RED_ACCENT)

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 5: Proposed System
    # ══════════════════════════════════════════════════════════════════════════
    slide5 = prs.slides.add_slide(blank_layout)
    add_header(slide5, "Proposed System", "Intelligent Machine Learning Approach")
    add_footer(slide5, 5)

    prop_col1 = [
        "• Machine Learning Paradigm: Replaces slow, static blacklists with an autonomous mathematical classifier evaluating lexical URL patterns.",
        "• Zero-Hour Proactive Defense: Flags unseen, polymorphic phishing links immediately based on structural anomalies rather than historical reputation.",
        "• Complete In-Memory Safety: Features are computed entirely in system memory; no network connection or socket is opened to the suspect website.",
        "• 37 Structural Features: Examines length parameters, special character delimiters, Shannon entropy, brand keywords, and IP usage."
    ]
    create_card(slide5, Inches(0.8), Inches(1.7), Inches(5.7), Inches(4.9), "Key Technical Innovations", prop_col1)

    prop_col2 = [
        "• Random Forest Classifier: Uses 200 decorrelated decision trees that aggregate individual votes to produce reliable, balanced probability scores.",
        "• Blazing Response Speed: Total pipeline latency is under 15 milliseconds, enabling frictionless integration into web proxies and user workflows.",
        "• Explainable Threat Scoring: Visualizes results through an interactive 0–100% risk meter, color-coded badges, and feature radar graphs.",
        "• 100% Free & Open-Source: Built using standard Python and open-source frameworks with zero recurring software licensing costs."
    ]
    create_card(slide5, Inches(6.833), Inches(1.7), Inches(5.7), Inches(4.9), "Operational Advantages", prop_col2, border_color=GREEN_ACC)

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 6: Technology and Purpose
    # ══════════════════════════════════════════════════════════════════════════
    slide6 = prs.slides.add_slide(blank_layout)
    add_header(slide6, "Technology Stack & Purpose", "Tools, Frameworks & Libraries")
    add_footer(slide6, 6)

    tech_col1 = [
        "• Python 3.12: Serves as the core programming runtime for feature extraction, ML training, data transformations, and backend services.",
        "• Scikit-learn: Powers the Random Forest ensemble model, k-fold cross-validation, hyperparameter tuning, and classification metrics.",
        "• Flask 3.x: Provides a fast, lightweight WSGI web framework to expose REST API endpoints (/api/predict, /api/history, /api/stats).",
        "• Gunicorn: Enterprise-grade WSGI HTTP server managing multi-worker concurrency and robust production application serving."
    ]
    create_card(slide6, Inches(0.8), Inches(1.7), Inches(5.7), Inches(4.9), "Backend & Machine Learning", tech_col1)

    tech_col2 = [
        "• Nginx Reverse Proxy: Manages incoming traffic on port 8080, serves cached static files, and routes API requests to the Flask server.",
        "• HTML5, CSS3 & JavaScript: Provides a modern single-page dashboard with glassmorphism design, responsive layouts, and real-time interaction.",
        "• Chart.js 4: Renders responsive client-side visualizations including 37-feature radar plots, threat gauges, and historical scan trends.",
        "• SQLite3 & Docker: Embedded database for zero-config persistence, packaged into Docker containers for reliable cross-platform execution."
    ]
    create_card(slide6, Inches(6.833), Inches(1.7), Inches(5.7), Inches(4.9), "Frontend, Web Server & Storage", tech_col2)

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 7: Feasibility Study
    # ══════════════════════════════════════════════════════════════════════════
    slide7 = prs.slides.add_slide(blank_layout)
    add_header(slide7, "Feasibility Study", "Technical, Economic & Operational Evaluation")
    add_footer(slide7, 7)

    f_col1 = [
        "• Hardware Feasibility: Completely verified on standard consumer PCs (Intel i3/i5 CPU, 4GB RAM) with zero need for expensive dedicated GPUs.",
        "• Software Feasibility: Built on mature, stable, open-source technologies (Python, Scikit-learn, Flask, Nginx) with vast documentation.",
        "• Performance Feasibility: Feature extraction takes ~2ms and Random Forest inference takes ~8ms, meeting sub-15ms real-time requirements.",
        "• Scalability: Linear computational complexity O(L) relative to URL length allows high concurrent transaction throughput."
    ]
    create_card(slide7, Inches(0.8), Inches(1.7), Inches(5.7), Inches(4.9), "1. Technical Feasibility (High - 100%)", f_col1)

    f_col2 = [
        "• 2. Economic Feasibility (100% Viable):",
        "  - Zero Software Cost: All frameworks, libraries, and database engines are 100% free under MIT/BSD open-source licenses.",
        "  - Subscription Elimination: Replaces commercial threat APIs, saving an estimated $15,000 to $45,000 per year in licensing fees.",
        "  - Zero Capital Expense: Operates on existing commodity computer hardware without infrastructure upgrades.",
        "• 3. Operational Feasibility (100% Usable):",
        "  - Frictionless UI: Users simply paste a link and instantly receive clear green (Safe) or red (Phishing) feedback.",
        "  - No Training Required: Accessible to non-technical users, school students, and corporate personnel alike.",
        "  - Minimal Maintenance: Embedded SQLite database requires zero manual server administration or configuration."
    ]
    create_card(slide7, Inches(6.833), Inches(1.7), Inches(5.7), Inches(4.9), "2. Economic & 3. Operational Feasibility", f_col2)

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 8: System Architecture
    # ══════════════════════════════════════════════════════════════════════════
    slide8 = prs.slides.add_slide(blank_layout)
    add_header(slide8, "System Architecture", "Multi-Tier Component Design")
    add_footer(slide8, 8)

    arch_col1 = [
        "• Presentation Layer (Client Browser):",
        "  - Responsive web interface designed with HTML5, CSS3, and JavaScript.",
        "  - Delivers an intuitive single-page URL scanning tool with animated risk score gauges and interactive Chart.js radar plots.",
        "• Reverse Proxy Layer (Nginx Web Server):",
        "  - Listens on external port 8080 and handles incoming client requests.",
        "  - Serves static CSS/JS assets directly and safely forwards API requests to the application server.",
        "• Application Controller Layer (Flask / Gunicorn):",
        "  - Coordinates data flow across REST endpoints: /api/predict, /api/history, /api/stats.",
        "  - Receives JSON payload, triggers feature extraction, queries model, and formats JSON response."
    ]
    create_card(slide8, Inches(0.8), Inches(1.7), Inches(5.7), Inches(4.9), "Front-End & Application Layers", arch_col1)

    arch_col2 = [
        "• Feature Engineering Engine (feature_extractor.py):",
        "  - Parses candidate URL into 37 scalar features (length, dot count, Shannon entropy, hyphens, brand keywords, digit ratios).",
        "  - Operates strictly in-memory with zero network socket exposure.",
        "• Inference Engine (train_model.py / rf_model.joblib):",
        "  - Pre-loaded Random Forest model with 200 decision trees.",
        "  - Computes probability distribution and outputs final classification verdict in <10ms.",
        "• Persistence Layer (SQLite Database - scans.db):",
        "  - Embedded relational storage automatically logging scan timestamps, URL text, verdicts, confidence percentages, and feature maps."
    ]
    create_card(slide8, Inches(6.833), Inches(1.7), Inches(5.7), Inches(4.9), "Machine Learning & Database Layers", arch_col2)

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 9: Fraud Detection Analysis (Fraud_Detection_Analysis.ipynb)
    # ══════════════════════════════════════════════════════════════════════════
    slide9 = prs.slides.add_slide(blank_layout)
    add_header(slide9, "Fraud Detection Analysis (Jupyter Notebook)", "Interactive Model Exploration & Evaluation")
    add_footer(slide9, 9)

    nb_col1 = [
        "• Role of the Notebook: An interactive data science workspace running in Docker on port 8888 for project demonstration, model evaluation, and viva testing.",
        "• Step 1: Automated Environment Setup: Runs pip install to dynamically install required analytical tools (tldextract, scikit-learn, joblib).",
        "• Step 2: Model Performance Verification: Loads model/rf_model.joblib and metadata to display test accuracy (97.2%), ROC-AUC (0.99), and 5-fold CV scores.",
        "• Step 3: Top-15 Feature Importance Plot: Generates a horizontal Seaborn bar chart highlighting the most influential fraud indicators (entropy, length, hyphens, digits)."
    ]
    create_card(slide9, Inches(0.8), Inches(1.7), Inches(5.7), Inches(4.9), "Model Evaluation & Visualizations", nb_col1)

    nb_col2 = [
        "• Step 4: Confusion Matrix Heatmap: Visualizes classification accuracy with an annotated 2x2 matrix (True Legitimate, False Phishing, False Legitimate, True Phishing).",
        "• Step 5: Side-by-Side Feature Comparison: Compares all 37 features side-by-side between a legitimate URL (paypal.com) and a fraudulent link (paypal-verify.xyz).",
        "• Step 6: Live URL Testing Widget: An interactive Python function test_url() where examiners and students can enter any URL and see real-time classification.",
        "• Seamless Integration: Mounted directly to the project directory (/home/jovyan/work) allowing live changes without restarting containers."
    ]
    create_card(slide9, Inches(6.833), Inches(1.7), Inches(5.7), Inches(4.9), "Comparative Analysis & Live Testing", nb_col2)

    # Save presentation
    output_path = Path("Online_Fraud_Detection_Presentation.pptx")
    prs.save(output_path)
    print(f"[OK] Presentation successfully generated: {output_path.resolve()}")

if __name__ == "__main__":
    build_presentation()
