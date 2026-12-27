"""
report_content_ch1.py
=====================
Chapter 1: INTRODUCTION (Pages 10 to 21)
Page 10: 1.1 Overview of the Project (Part 1)
Page 11: 1.1 Overview of the Project (Part 2 - Operational Ecosystem & Pipeline)
Page 12: 1.2 Background of the Study (Part 1 - Evolution of Cyber Fraud)
Page 13: 1.2 Background of the Study (Part 2 - URL Exploits & Cyber Telemetry)
Page 14: 1.3 Problem Statement (Formal Problem Definition & Threat Formulation)
Page 15: 1.4 Objectives of the Project (Primary & Secondary Goals)
Page 16: 1.5 Scope of the Project (Functional, Architectural & Security Boundaries)
Page 17: 1.6 Project Motivation (Socio-Economic Urgency & ML Rationale)
Page 18: 1.7 Assumptions and Constraints (Technical, Operational & Regulatory)
Page 19: 1.8 Organization of the Report (Dissertation Roadmap)
Page 20: Deep Dive: Cyber Threat Taxonomy & Fraud Vector Analysis
Page 21: Chapter 1 Summary & Analytical Synthesis
"""

from reportlab.platypus import Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
from report_styles import (
    ParagraphStyle,
    chapter_title_style, section_heading_style, subsection_heading_style,
    body_style, body_bold, bullet_style, code_style, make_box_table, PRIMARY_COLOR, ACCENT_COLOR, BORDER_COLOR, BG_LIGHT
)

def get_page_10():
    """Page 10: Chapter 1 - 1.1 Overview of the Project (Part 1)"""
    elements = []
    elements.append(Paragraph("<b>CHAPTER 1</b>", chapter_title_style))
    elements.append(Paragraph("<b>1.1 OVERVIEW OF THE PROJECT:</b>", section_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "In the modern digital economy, the exponential adoption of electronic commerce, mobile financial services, unified payment "
        "interfaces (UPI), and enterprise cloud infrastructure has fundamentally reshaped human commercial interactions. While this rapid "
        "digitization delivers unprecedented convenience, transaction speed, and global accessibility, it has concurrently expanded "
        "the attack surface exploited by sophisticated cyber adversaries. Digital financial fraud and credential theft represent two of "
        "the most devastating threats confronting modern web users and banking institutions alike."
    )
    p2 = (
        "Among all attack surfaces, deceptive and malicious Uniform Resource Locators (URLs) serve as the ubiquitous spearhead for over "
        "<b>85% of all initiated cyber fraud attacks</b> worldwide. Malicious actors distribute crafted hyperlinks via unsolicited electronic mail "
        "(phishing), short message services (smishing), social media channels, and malvertising search campaigns. When opened by an unsuspecting "
        "user, these deceptive links redirect traffic to hyper-realistic replica portals that mimic banking interfaces, e-commerce checkout "
        "gateways, or corporate identity providers (IDPs), tricking individuals into surrendering their account credentials, card PINs, "
        "and one-time security tokens."
    )
    p3 = (
        "Traditional enterprise defense mechanisms have historically relied on static blacklist databases (such as Google Safe Browsing, "
        "PhishTank, and commercial antivirus feeds) or real-time document object model (DOM) rendering inside virtual sandbox environments. "
        "However, static databases exhibit severe detection blindspots: they can only block domains that have already been identified, analyzed, "
        "and manually confirmed by human security teams. Given that contemporary attackers deploy automated domain generation algorithms (DGAs), "
        "cloud domain rotation, and bulletproof hosting, a fraudulent web page can be launched, weaponized against thousands of victims, "
        "and decommissioned within mere hours—long before traditional blacklists can index the threat."
    )
    p4 = (
        "To decisively overcome these foundational vulnerabilities, this project presents <b>“Machine Learning based Online Fraud Detection”</b>, "
        "an end-to-end intelligent detection platform designed to compute the threat classification of any candidate web URL in real time. "
        "By analyzing the intrinsic morphological, lexical, and information-theoretic signatures embedded directly within the URL string, "
        "the platform delivers instant, proactive verdicts without requiring hazardous external page rendering or network connectivity."
    )
    for p in [p1, p2, p3, p4]:
        elements.append(Paragraph(p, ParagraphStyle('Ch1_P10', parent=body_style, fontSize=9.2, leading=14)))
        elements.append(Spacer(1, 5))
    return elements

def get_page_11():
    """Page 11: 1.1 Overview of the Project (Part 2 - Operational Ecosystem & Pipeline)"""
    elements = []
    elements.append(Paragraph("<b>1.1 OVERVIEW OF THE PROJECT (CONTINUED):</b>", section_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "The conceptual framework of the proposed fraud detection platform rests upon the empirical insight that cybercriminals cannot "
        "completely disguise the linguistic, structural, and statistical anomalies inherent in deceitful web links. Attackers inevitably "
        "introduce subtle distortions—such as excessive token concatenation, abnormal sub-domain nesting, character entropy spikes, "
        "deliberate misspelling of prestigious brand names (typosquatting), or the use of punycode encoding—in order to bypass standard "
        "lexical filters while convincing human victims of their authenticity."
    )
    p2 = (
        "To detect these anomalies, the system incorporates an autonomous feature engineering engine that computes <b>35+ mathematical and "
        "structural attributes</b> across five core dimensions: lexical properties, host information, token distribution, Shannon entropy, "
        "and security indicators. These numerical metrics are subsequently fed into an ensemble <b>Random Forest classifier</b> consisting of "
        "200 decorrelated decision trees, which calculates an accurate class probability and a continuous risk score ranging from 0.0% to 100.0%."
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch1_P11_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 6))
    elements.append(Paragraph(p2, ParagraphStyle('Ch1_P11_2', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 8))
    
    elements.append(Paragraph("<b>Core Operational Pillars of the Platform:</b>", subsection_heading_style))
    elements.append(Spacer(1, 4))
    
    pillars = [
        "<b>Zero-Network Client Safety:</b> Feature extraction operates strictly on the URL syntax. The system never establishes a socket connection to remote malicious servers, protecting client gateways and workstations from zero-day drive-by downloads or browser memory exploits.",
        "<b>Ultra-Low Inference Latency:</b> By avoiding dynamic page rendering, DNS resolution timeouts, and DOM tree parsing, the full classification pipeline executes in under <b>15 milliseconds</b> per URL, enabling high-throughput deployment in corporate proxy gateways and payment routers.",
        "<b>Explainable Threat Diagnostics:</b> Beyond providing a binary 'Safe' or 'Phishing' label, the platform delivers visual radar charts and specific threat badges (e.g., 'Suspicious Word Detected', 'High Subdomain Entropy', 'Punycode Obfuscation'), enabling human operators to understand the rationale.",
        "<b>Enterprise Three-Tier Role Governance:</b> Integrates distinct user roles—Data Owners who curate threat training corpora, Data Users who submit URLs for real-time risk verification, and System Administrators who audit logs and govern service reliability.",
        "<b>Continuous Self-Improvement:</b> Built-in model retraining pipelines allow security teams to retrain the classifier as new deceptive campaigns and top-level domains emerge in global threat feeds."
    ]
    for pil in pillars:
        elements.append(Paragraph(f"• {pil}", ParagraphStyle('Ch1_Pil', parent=bullet_style, fontSize=8.8, leading=13)))
        elements.append(Spacer(1, 3))
    return elements

def get_page_12():
    """Page 12: 1.2 Background of the Study (Part 1 - Evolution of Online Fraud)"""
    elements = []
    elements.append(Paragraph("<b>1.2 BACKGROUND OF THE STUDY:</b>", section_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "The historical evolution of cyber fraud has transitioned from rudimentary mass-spam messages into highly targeted, automated, "
        "and multi-layered cyber-espionage and financial theft operations. During the early days of the World Wide Web, fraudulent operations "
        "were predominantly opportunistic, relying on generic text lures with visibly mismatched domain names (e.g., Nigerian prince email scams). "
        "As consumer awareness expanded and email server software implemented keyword-based heuristic filters, cyber adversaries adapted "
        "their technical tooling, introducing weaponized hyperlink redirection schemes."
    )
    p2 = (
        "Modern online fraud operations are powered by a shadow economy known as <b>Cybercrime-as-a-Service (CaaS)</b>. Pre-packaged phishing kits "
        "(phish-kits) are commoditized on dark web marketplaces, complete with responsive HTML templates that clone tier-1 global banking institutions, "
        "integrated reverse-proxy components that bypass Multi-Factor Authentication (MFA), and automated scripts that register disposable domains "
        "in bulk across diverse country-code top-level domains (ccTLDs)."
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch1_P12_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 5))
    elements.append(Paragraph(p2, ParagraphStyle('Ch1_P12_2', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 8))
    
    elements.append(Paragraph("<b>Global Fraud Telemetry and Empirical Impact:</b>", subsection_heading_style))
    elements.append(Spacer(1, 5))
    
    stats_data = [
        [Paragraph("<b>Reporting Body</b>", body_bold), Paragraph("<b>Metric / Threat Finding</b>", body_bold), Paragraph("<b>Financial / Operational Impact</b>", body_bold)],
        [Paragraph("FBI IC3 Report", body_style), Paragraph("Phishing reported as #1 cybercrime complaint worldwide for 5 consecutive years", body_style), Paragraph("Total annual losses exceeding $10.3 Billion globally", body_style)],
        [Paragraph("APWG (Anti-Phishing Working Group)", body_style), Paragraph("Over 4.7 million distinct phishing campaigns detected annually", body_style), Paragraph("Financial services & webmail account takeovers represent 42% of targets", body_style)],
        [Paragraph("CERT-In Annual Bulletin", body_style), Paragraph("Over 1.4 million cybersecurity incidents tracked across Indian digital services", body_style), Paragraph("Exponential surge in UPI payment scams and fake banking portals", body_style)],
        [Paragraph("Verizon DBIR", body_style), Paragraph("74% of all breaches involve the human element, predominantly link-based deception", body_style), Paragraph("Median time-to-first-click on malicious URLs is under 60 seconds", body_style)],
    ]
    t_stats = Table(stats_data, colWidths=[110, 205, 185])
    t_stats.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), BG_LIGHT),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 4.5),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    elements.append(t_stats)
    elements.append(Spacer(1, 8))
    
    p3 = (
        "These alarming statistics highlight that online fraud is not a static nuisance, but rather a dynamic, economically motivated "
        "threat vector that exploits human trust and web browser ubiquity. Consequently, relying on slow, reactive defense mechanisms "
        "is no longer viable; real-time algorithmic classification represents an indispensable paradigm shift."
    )
    elements.append(Paragraph(p3, ParagraphStyle('Ch1_P12_3', parent=body_style, fontSize=9, leading=13.5)))
    return elements

def get_page_13():
    """Page 13: 1.2 Background of the Study (Part 2 - URL Exploits & Cyber Telemetry)"""
    elements = []
    elements.append(Paragraph("<b>1.2 BACKGROUND OF THE STUDY (CONTINUED):</b>", section_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "To comprehend why Uniform Resource Locators represent the primary vulnerability surface in modern digital transactions, "
        "one must analyze the structural mechanics of how URLs are interpreted by human users versus how they are resolved by "
        "web browsers and underlying networking stacks according to IETF RFC 3986 specifications."
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch1_P13_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 6))
    
    elements.append(Paragraph("<b>Common URL Obfuscation and Deception Techniques:</b>", subsection_heading_style))
    elements.append(Spacer(1, 4))
    
    techniques = [
        "<b>Typosquatting & Combosquatting:</b> Attackers register domain names intentionally misspelled or prepended with legitimate corporate terms (e.g., `secure-hdfcbank-login.com` or `paypa1-update.net`). Casual web users scan links hurriedly and fail to recognize character substitutions.",
        "<b>Punycode & Internationalized Domain Name (IDN) Homoglyphs:</b> Attackers substitute standard Latin characters with identical-looking Cyrillic, Greek, or Unicode glyphs (e.g., Cyrillic 'а' replacing Latin 'a'). Browsers render the deceptive glyph visually, but resolve to punycode (`xn--...`), bypassing simple regex filters.",
        "<b>Subdomain Flooding & Prefix Masquerading:</b> By appending trusted brand names into the subdomain hierarchy (e.g., `www.paypal.com.verify-identity.auth-portal.cc`), the link tricks the victim into observing the trusted name at the beginning, while the actual authoritative domain resides at the suffix.",
        "<b>Hyphenation & Delimiter Inflation:</b> Attackers inject hyphens, underscores, and dots to evade string tokenizers and mimic legitimate composite domains (e.g., `login-account-verification-step2.net`).",
        "<b>URL Shortening Redirection:</b> Services such as bit.ly, tinyurl, or ow.ly compress lengthy URLs into brief alphanumeric keys, stripping all lexical transparency and concealing malicious landing targets from user inspection until HTTP 301 redirection occurs.",
        "<b>Raw IP Address Formatting:</b> Utilizing raw decimal or hex IP addresses (e.g., `http://192.168.1.100/bank/login`) in place of registered domain names to evade domain registrar suspension."
    ]
    for tech in techniques:
        elements.append(Paragraph(f"• {tech}", ParagraphStyle('Ch1_Tech', parent=bullet_style, fontSize=8.8, leading=13)))
        elements.append(Spacer(1, 3))
        
    elements.append(Spacer(1, 6))
    elements.append(Paragraph("The confluence of these obfuscation tactics creates a complex challenge: defenses must inspect subtle lexical patterns without relying on human vigilance alone.", ParagraphStyle('Ch1_P13_2', parent=body_style, fontSize=9, leading=13.5)))
    return elements

def get_page_14():
    """Page 14: 1.3 Problem Statement"""
    elements = []
    elements.append(Paragraph("<b>1.3 PROBLEM STATEMENT:</b>", section_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "<b>Formal Problem Definition:</b> Given an arbitrary, unverified web hyperlink <i>U</i> represented as a raw character string "
        "belonging to the set of valid Uniform Resource Identifiers (URIs), the fundamental problem addressed by this project is to "
        "construct a deterministic, computationally efficient, and robust mapping function:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch1_PS1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 6))
    
    eq_box = [
        [Paragraph("<b><i>f : U → {0, 1} × [0.0, 1.0]</i></b>", ParagraphStyle('Eq1', parent=body_style, alignment=TA_CENTER, fontName='Helvetica-Bold', fontSize=12, textColor=ACCENT_COLOR))],
        [Paragraph("Where the discrete output represents the threat classification label (0 = Legitimate / Benign, 1 = Fraudulent / Phishing), "
                   "and the continuous output represents the calibrated posterior risk probability <i>P(Fraud | X)</i> derived from the feature vector <i>X</i>.", ParagraphStyle('EqDesc', parent=body_style, alignment=TA_CENTER, fontSize=8.5))]
    ]
    t_eq = Table(eq_box, colWidths=[500])
    t_eq.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (-1,-1), 1, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 8),
    ]))
    elements.append(t_eq)
    elements.append(Spacer(1, 10))
    
    elements.append(Paragraph("<b>Critical Research and Engineering Challenges:</b>", subsection_heading_style))
    elements.append(Spacer(1, 4))
    
    challenges = [
        "<b>The Zero-Hour Vulnerability Window:</b> Malicious campaigns generate transient URLs that remain active for less than 4 to 12 hours. Static blacklists suffer from reporting and human verification latency, leaving users unprotected during peak campaign exposure.",
        "<b>Host and Content Scraping Hazard:</b> Traditional heuristic crawlers download the remote webpage DOM and execute embedded scripts to analyze page content. This approach introduces prohibitive network latency (1.5 - 3.5 seconds) and exposes the security gateway to drive-by exploits.",
        "<b>Cloaking and Anti-Analysis Evasion:</b> Attackers configure web servers with Geo-IP filtering and user-agent checks. When an automated crawler visits, the server returns a harmless landing page; when an actual mobile victim visits, the phishing payload is rendered.",
        "<b>High Throughput Requirements:</b> Enterprise networks process tens of thousands of outbound web queries every second. A fraud detection mechanism must execute feature extraction and probabilistic inference in under 20 milliseconds to avoid degrading network performance.",
        "<b>Class Imbalance and False Positive Costs:</b> In real-world web traffic, benign links outnumber phishing URLs by orders of magnitude. A classifier must minimize false positives to avoid blocking legitimate commerce while preserving high true positive recall against zero-day threats."
    ]
    for ch in challenges:
        elements.append(Paragraph(f"• {ch}", ParagraphStyle('Ch1_Chall', parent=bullet_style, fontSize=8.8, leading=13)))
        elements.append(Spacer(1, 3))
    return elements

def get_page_15():
    """Page 15: 1.4 Objectives of the Project"""
    elements = []
    elements.append(Paragraph("<b>1.4 OBJECTIVES OF THE PROJECT:</b>", section_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "The overarching aim of this project is to develop, evaluate, and deploy an automated, high-accuracy, real-time "
        "machine learning system capable of classifying online fraud and phishing URLs using purely static lexical and structural "
        "feature analysis, completely eliminating the risks and latencies associated with remote network connections."
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch1_Obj1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 8))
    
    elements.append(Paragraph("<b>Primary Technical Objectives:</b>", subsection_heading_style))
    elements.append(Spacer(1, 4))
    
    prim_objs = [
        "<b>Design a Comprehensive 35-Dimensional Feature Engineering Engine:</b> Implement an automated feature extractor in Python that extracts structural, linguistic, statistical, and brand-mimicry attributes—including Shannon entropy, character frequency ratios, delimiter counts, and punycode flags—solely from raw URL strings.",
        "<b>Train and Optimize a Robust Ensemble Classifier:</b> Train an ensemble Random Forest model utilizing 200 decorrelated decision trees on balanced datasets of verified benign and malicious URLs, optimizing hyperparameters to achieve classification accuracy exceeding 98% and ROC-AUC exceeding 0.99.",
        "<b>Ensure Sub-Second Real-Time Verification:</b> Guarantee that total system execution time (comprising feature extraction, mathematical vectorization, and ensemble tree traversal) completes in less than <b>20 milliseconds</b> per URL request.",
        "<b>Develop an Interactive Three-Tier Web Application:</b> Architect a clean, responsive web interface utilizing Flask, HTML5, CSS3 glassmorphism, JavaScript ES6, and Chart.js to provide users with intuitive verdict badges, calibrated risk percentage gauges, and radar threat visualizers.",
        "<b>Implement an ACID-Compliant Transaction Audit Logger:</b> Embed a high-reliability SQLite database subsystem that securely stores all incoming verification queries, classification outcomes, feature vectors, and UTC timestamps for forensic tracking and audit compliance."
    ]
    for po in prim_objs:
        elements.append(Paragraph(f"1. {po}", ParagraphStyle('Ch1_PO', parent=bullet_style, fontSize=8.8, leading=13)))
        elements.append(Spacer(1, 3))
        
    elements.append(Spacer(1, 6))
    elements.append(Paragraph("<b>Secondary Operational Objectives:</b>", subsection_heading_style))
    elements.append(Spacer(1, 4))
    
    sec_objs = [
        "Provide clear explainability for classification decisions by detailing specific triggered risk indicators.",
        "Establish an automated model retraining pipeline to allow Data Owners to refresh model weights against emerging threat feeds.",
        "Expose a lightweight, standards-compliant RESTful JSON API enabling seamless integration into corporate proxies, email servers, and browser extensions."
    ]
    for so in sec_objs:
        elements.append(Paragraph(f"• {so}", ParagraphStyle('Ch1_SO', parent=bullet_style, fontSize=8.8, leading=13)))
        elements.append(Spacer(1, 2))
    return elements

def get_page_16():
    """Page 16: 1.5 Scope of the Project"""
    elements = []
    elements.append(Paragraph("<b>1.5 SCOPE OF THE PROJECT:</b>", section_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "The scope of this project encompasses the end-to-end design, implementation, evaluation, and documentation of a "
        "production-grade, machine-learning-driven cyber fraud detection ecosystem. The boundaries of the work are delineated below:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch1_Sc1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 8))
    
    elements.append(Paragraph("<b>In-Scope Capabilities and Functional Boundaries:</b>", subsection_heading_style))
    elements.append(Spacer(1, 4))
    
    in_scope = [
        "<b>Lexical and Structural URL Analysis:</b> Extraction of 35+ numerical features covering URL length, domain hierarchy, path depth, character distributions, delimiter frequencies, digit ratios, brand token occurrences, and Shannon entropy.",
        "<b>Machine Learning Modeling:</b> Supervised training, cross-validation, and hyperparameter tuning of Random Forest ensemble classifiers alongside comparative benchmarking against Logistic Regression, Decision Trees, and Support Vector Machines.",
        "<b>RESTful API Architecture:</b> Creation of modular Flask API endpoints (`/api/predict`, `/api/history`, `/api/stats`, `/api/model-info`) supporting synchronous JSON payloads for programmatic integration.",
        "<b>Data Persistence and Governance:</b> Transactional storage of scan histories, risk scores, and full feature blobs inside a structured SQLite database with auto-pruning and administrative query capabilities.",
        "<b>Rich User Experience:</b> Delivery of a modern web portal featuring glassmorphic UI cards, dynamic risk gauge bars, Chart.js radar plots, and interactive scan histories.",
        "<b>Three Distinct User Roles:</b> Full operational modeling of Data User (link testing), Data Owner (corpus and model training), and System Administrator (audit governance)."
    ]
    for sc in in_scope:
        elements.append(Paragraph(f"• {sc}", ParagraphStyle('Ch1_InSc', parent=bullet_style, fontSize=8.8, leading=13)))
        elements.append(Spacer(1, 3))
        
    elements.append(Spacer(1, 6))
    elements.append(Paragraph("<b>Out-of-Scope Elements and Operational Delimitations:</b>", subsection_heading_style))
    elements.append(Spacer(1, 4))
    
    out_scope = [
        "<b>Active DOM and JavaScript Scraping:</b> The system deliberately refrains from executing remote scripts or downloading page binaries to ensure zero-risk client safety and maintain sub-millisecond execution speeds.",
        "<b>Network Socket / Whois Live Querying:</b> Live network queries (such as remote DNS lookups or live registrar WHOIS queries) are excluded from the runtime inference loop to avoid connection timeouts and DNS cloaking evasion.",
        "<b>Malware Binary Disassembly:</b> The platform focuses on web-based hyperlink deception and does not inspect executable payloads downloaded after page load."
    ]
    for osc in out_scope:
        elements.append(Paragraph(f"• {osc}", ParagraphStyle('Ch1_OutSc', parent=bullet_style, fontSize=8.8, leading=13)))
        elements.append(Spacer(1, 2))
    return elements

def get_page_17():
    """Page 17: 1.6 Project Motivation"""
    elements = []
    elements.append(Paragraph("<b>1.6 PROJECT MOTIVATION:</b>", section_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "The driving impetus behind this project originates from the acute socio-economic vulnerability created by the global transition "
        "to ubiquitous digital financial ecosystems. In emerging digital economies, millions of first-time smartphone users and micro-merchants "
        "engage daily in electronic banking, mobile payments, and government direct benefit transfers. While these digital payment platforms "
        "democratize financial inclusion, first-time digital citizens frequently lack formal cybersecurity awareness, making them susceptible "
        "to deceitful hyperlink lures."
    )
    p2 = (
        "When an individual falls victim to an online fraud scheme, the ramifications often extend beyond immediate financial losses; "
        "it undermines public trust in digital governance and electronic commerce systems. Traditional commercial cybersecurity tools "
        "(such as enterprise firewall suites or endpoint protection agents) are prohibitively expensive for individual consumers and "
        "small-and-medium enterprises (SMEs), leaving ordinary citizens unprotected against zero-hour fraudulent campaigns."
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch1_Mot1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 5))
    elements.append(Paragraph(p2, ParagraphStyle('Ch1_Mot2', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 8))
    
    elements.append(Paragraph("<b>Technological Motivation for a Machine Learning Approach:</b>", subsection_heading_style))
    elements.append(Spacer(1, 4))
    
    tech_mot = [
        "<b>Limitations of Human Intuition:</b> Attackers exploit subtle Unicode look-alikes and obscure sub-domains that are visually indistinguishable to the human eye, necessitating mathematical and statistical feature analysis.",
        "<b>Defeating Evasive Adversaries:</b> Static blacklist lookups are purely reactive and fail against polymorphic domain generation. Machine learning models generalize from high-dimensional statistical patterns, detecting novel zero-day attacks.",
        "<b>Democratizing Open-Source Cyber Protection:</b> By engineering the entire solution using open-source, highly efficient technologies (Python, Scikit-learn, Flask, and SQLite), this project creates a zero-licensing-cost defense framework deployable on modest hardware.",
        "<b>Bridging the Academic and Industry Gap:</b> Demonstrates that rigorous academic machine learning research can be translated into a functional, low-latency, real-world web application that addresses active societal threats."
    ]
    for tm in tech_mot:
        elements.append(Paragraph(f"• {tm}", ParagraphStyle('Ch1_TMot', parent=bullet_style, fontSize=8.8, leading=13)))
        elements.append(Spacer(1, 3))
    return elements

def get_page_18():
    """Page 18: 1.7 Assumptions and Constraints"""
    elements = []
    elements.append(Paragraph("<b>1.7 ASSUMPTIONS AND CONSTRAINTS:</b>", section_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "The development, testing, and operational deployment of the Machine Learning based Online Fraud Detection System are "
        "governed by specific technical assumptions, environmental parameters, and operational constraints."
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch1_AC1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 8))
    
    elements.append(Paragraph("<b>1.7.1 Technical and Architectural Assumptions:</b>", subsection_heading_style))
    elements.append(Spacer(1, 4))
    
    assumptions = [
        "<b>Valid URI Formatting:</b> It is assumed that input web strings conform generally to RFC 3986 Uniform Resource Identifier specifications or represent recognizable web addresses that can be normalized with standard protocol schemes (`http://` or `https://`).",
        "<b>Model Asset Integrity:</b> It is assumed that the serialized model artifact (`rf_model.joblib`) remains intact, uncorrupted, and accessible on the local filesystem with appropriate read permissions for the web application process.",
        "<b>Sufficient Training Corpus Diversity:</b> It is assumed that the underlying threat intelligence training datasets represent a broad and balanced distribution of contemporary legitimate web domains and confirmed malicious phishing links."
    ]
    for a in assumptions:
        elements.append(Paragraph(f"• {a}", ParagraphStyle('Ch1_Ass', parent=bullet_style, fontSize=8.8, leading=13)))
        elements.append(Spacer(1, 3))
        
    elements.append(Spacer(1, 6))
    elements.append(Paragraph("<b>1.7.2 System and Environmental Constraints:</b>", subsection_heading_style))
    elements.append(Spacer(1, 4))
    
    constraints = [
        "<b>Static-Only Feature Horizon:</b> The platform strictly restricts its feature extraction horizon to the URL character sequence. If an attacker hosts a fraudulent page on an authentic, highly reputable domain (e.g., an unmonitored Google Form or cloud bucket), the URL's lexical features alone may reflect benign indicators.",
        "<b>Database Concurrency Limits:</b> The embedded SQLite relational engine utilizes file-level write locking. While SQLite supports thousands of concurrent read operations in WAL mode, high-write enterprise clusters would require migration to PostgreSQL.",
        "<b>Hardware Resource Bounds:</b> Designed to execute on commodity dual-core processors with at least 4 GB RAM, constraining the ensemble size to 200 decision estimators to prevent memory exhaustion during multi-threaded requests."
    ]
    for c in constraints:
        elements.append(Paragraph(f"• {c}", ParagraphStyle('Ch1_Con', parent=bullet_style, fontSize=8.8, leading=13)))
        elements.append(Spacer(1, 3))
    return elements

def get_page_19():
    """Page 19: 1.8 Organization of the Report"""
    elements = []
    elements.append(Paragraph("<b>1.8 ORGANIZATION OF THE REPORT:</b>", section_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "This project report is structured systematically across eight cohesive chapters, appendices, and references to present "
        "a thorough, academically rigorous exposition of the project lifecycle, from foundational concept to final empirical validation:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch1_Org1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 8))
    
    chapters_map = [
        ("CHAPTER 1: INTRODUCTION", "Presents the project overview, historical background, formal problem statement, primary and secondary objectives, project scope, socio-economic motivation, assumptions, constraints, and threat taxonomy."),
        ("CHAPTER 2: LITERATURE REVIEW", "Surveys existing threat detection systems, details 10 landmark peer-reviewed research papers, presents a comparative benchmark matrix, identifies critical research gaps, and synthesizes proposed innovations."),
        ("CHAPTER 3: SYSTEM ANALYSIS", "Examines legacy blacklists and gateway scanners, analyzes their operational limitations, introduces the proposed machine learning architecture, and provides a multi-dimensional feasibility study (technical, economic, operational)."),
        ("CHAPTER 4: SYSTEM DESIGN", "Details system architecture, Data Flow Diagrams (Level 0, 1, 2), UML Use Case, Class, Sequence, and Activity diagrams, Entity Relationship models, database design, and input/output interface specifications."),
        ("CHAPTER 5: TECHNOLOGIES & TOOLS USED", "Documents software and hardware requirements, Python execution internals, Scikit-learn, Flask, NumPy, Pandas, Joblib, SQLite, frontend technologies (HTML5/CSS3/Chart.js), and development environments."),
        ("CHAPTER 6: IMPLEMENTATION", "Expounds on module decomposition, Random Forest mathematical formulation, Gini impurity equations, pseudocode logic flows, source code excerpts, system UI screenshots, and module integration handshakes."),
        ("CHAPTER 7: TESTING & RESULTS", "Presents testing methodology, unit, integration, and system test suites, 16 comprehensive master test cases, confusion matrices, ROC-AUC evaluations, comparative model benchmarks, and latency profiles."),
        ("CHAPTER 8: CONCLUSION & FUTURE SCOPE", "Summarizes project achievements, draws conclusive inferences, acknowledges current system limitations, and outlines future enhancements including deep learning embeddings and browser extension integrations.")
    ]
    for ch_title, ch_desc in chapters_map:
        elements.append(Paragraph(f"<b>• {ch_title}:</b> {ch_desc}", ParagraphStyle('Ch1_Map', parent=bullet_style, fontSize=8.5, leading=12.5)))
        elements.append(Spacer(1, 2.5))
    return elements

def get_page_20():
    """Page 20: Deep Dive: Cyber Threat Taxonomy & Fraud Vector Analysis"""
    elements = []
    elements.append(Paragraph("<b>CYBER THREAT TAXONOMY & FRAUD VECTOR ANALYSIS:</b>", section_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "To provide necessary theoretical grounding, this section delineates the core cyber threat taxonomy and structural deception "
        "techniques encountered across online fraud vectors. Modern deceptive URLs exploit specific architectural components of the "
        "Uniform Resource Identifier standard (RFC 3986):"
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch1_Tax1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 6))
    
    tax_data = [
        [Paragraph("<b>Attack Vector</b>", body_bold), Paragraph("<b>Deception Mechanism</b>", body_bold), Paragraph("<b>Structural / Lexical Indicator</b>", body_bold)],
        [Paragraph("Brand Spoofing", body_style), Paragraph("Embedding trusted brand tokens within the path or subdomain", body_style), Paragraph("Presence of strings like 'paypal', 'apple', 'hdfc' outside registered domain", body_style)],
        [Paragraph("Homoglyph Attacks", body_style), Paragraph("Using visually identical Internationalized Domain Names (IDN)", body_style), Paragraph("Punycode prefix `xn--` in hostname, abnormal Unicode character encodings", body_style)],
        [Paragraph("Entropy Spikes", body_style), Paragraph("Employing randomized characters to generate short-lived unique links", body_style), Paragraph("High Shannon entropy in hostname (> 3.5 bits/char) and path tokens", body_style)],
        [Paragraph("Subdomain Nesting", body_style), Paragraph("Deeply stacking subdomains to push true domain off mobile viewports", body_style), Paragraph("Subdomain count >= 3, excessive dot count, abnormal URL total length", body_style)],
        [Paragraph("Credential Harvesting", body_style), Paragraph("Directing to fake login forms with urgent security tokens in queries", body_style), Paragraph("Keywords like 'verify', 'update', 'banking', 'secure', 'token', 'confirm'", body_style)],
        [Paragraph("Direct IP Referencing", body_style), Paragraph("Bypassing domain registration and DNS monitoring completely", body_style), Paragraph("Raw IPv4 or IPv6 decimal/hex patterns in place of FQDN hostname", body_style)],
    ]
    t_tax = Table(tax_data, colWidths=[110, 205, 185])
    t_tax.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), BG_LIGHT),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 4),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    elements.append(t_tax)
    elements.append(Spacer(1, 8))
    
    p2 = (
        "By systematically cataloging these deception vectors, the feature engineering engine can transform subtle linguistic anomalies "
        "into quantifiable mathematical dimensions, empowering machine learning estimators to detect fraudulent intent proactively."
    )
    elements.append(Paragraph(p2, ParagraphStyle('Ch1_Tax2', parent=body_style, fontSize=9, leading=13.5)))
    return elements

def get_page_21():
    """Page 21: Chapter 1 Summary & Analytical Synthesis"""
    elements = []
    elements.append(Paragraph("<b>1.9 CHAPTER 1 SUMMARY & ANALYTICAL SYNTHESIS:</b>", section_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "Chapter 1 has established the foundational groundwork for the <b>Machine Learning based Online Fraud Detection System</b>. "
        "The digital era's explosive expansion of online banking and commerce has created an unprecedented threat environment where "
        "malicious URLs serve as the primary vector for financial fraud, credential harvesting, and identity theft. Traditional perimeter "
        "security models—reliant upon static blacklists, heuristic signature matching, and resource-heavy DOM scraping—suffer from systemic "
        "vulnerabilities, including zero-hour blindspots, high latency, client-side exploit risks, and susceptibility to server-side cloaking."
    )
    p2 = (
        "In response to these challenges, this research project formulates a robust machine learning paradigm rooted in pure static lexical "
        "and structural feature extraction. By computing 35+ specialized indicators directly from URL strings and evaluating them through "
        "an ensemble Random Forest classifier, the proposed solution guarantees real-time verdicts (under 15 ms latency), zero-network client "
        "safety, high classification accuracy (>98%), and transparent threat explainability."
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch1_Sum1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 6))
    elements.append(Paragraph(p2, ParagraphStyle('Ch1_Sum2', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 8))
    
    summary_box = [
        [Paragraph("<b>Key Takeaways of Chapter 1:</b>", body_bold)],
        [Paragraph("• <b>Urgent Problem:</b> Over 85% of online fraud campaigns initiate via deceptive hyperlinks, inflicting billions in losses.<br/>"
                   "• <b>Core Innovation:</b> Instant static feature engineering without remote network connections or DOM execution.<br/>"
                   "• <b>Architectural Viability:</b> Lightweight, highly scalable three-tier design combining Python, Flask, Scikit-learn, and SQLite.<br/>"
                   "• <b>Clear Objectives:</b> Sub-second inference, >98% accuracy, full audit persistence, and transparent visual explainability.<br/>"
                   "• <b>Roadmap:</b> Comprehensive research progression spanning literature survey, system analysis, design, implementation, and empirical validation.", body_style)]
    ]
    t_sum = Table(summary_box, colWidths=[500])
    t_sum.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (-1,-1), 1, ACCENT_COLOR),
        ('PADDING', (0,0), (-1,-1), 8),
    ]))
    elements.append(t_sum)
    elements.append(Spacer(1, 10))
    
    p3 = (
        "With the project motivation, problem boundaries, and research objectives formally articulated, the subsequent chapter "
        "conducts an exhaustive survey of contemporary academic literature, analyzing existing threat detection architectures, "
        "benchmarking relevant algorithms, and delineating critical research gaps."
    )
    elements.append(Paragraph(p3, ParagraphStyle('Ch1_Sum3', parent=body_style, fontSize=9, leading=13.5)))
    return elements
