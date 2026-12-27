"""
report_content_ch8.py
=====================
Chapter 8: CONCLUSION & FUTURE SCOPE (Pages 111 to 116)
Page 111: 8.1 Summary of Work (Recap of Project Lifecycle & Deliverables)
Page 112: 8.2 Conclusion (Academic & Industrial Contributions)
Page 113: 8.3 Limitations of Current System (Concept Drift & Sub-paths)
Page 114: 8.4 Future Enhancements (Part 1 - Deep Learning Hybrid Embeddings)
Page 115: 8.4 Future Enhancements (Part 2 - Browser Extensions & Global Telemetry)
Page 116: Chapter 8 Summary & Concluding Remarks
"""

from reportlab.platypus import Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
from report_styles import (
    ParagraphStyle,
    chapter_title_style, section_heading_style, subsection_heading_style,
    body_style, body_bold, bullet_style, code_style, make_box_table, PRIMARY_COLOR, ACCENT_COLOR, BORDER_COLOR, BG_LIGHT
)

def get_page_111():
    """Page 111: Chapter 8 - 8.1 Summary of Work"""
    elements = []
    elements.append(Paragraph("<b>CHAPTER 8</b>", chapter_title_style))
    elements.append(Paragraph("<b>8.1 SUMMARY OF WORK:</b>", section_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "This project dissertation has detailed the conception, design, implementation, and empirical validation of an end-to-end "
        "<b>Machine Learning based Online Fraud Detection System</b>. The research addressed the urgent global cybersecurity challenge "
        "of deceptive, malicious, and phishing web links that exploit human trust to commit credential theft and financial fraud."
    )
    p2 = (
        "The project progressed through a systematic software engineering and machine learning lifecycle, culminating in several "
        "tangible deliverables:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch8_P111_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 5))
    elements.append(Paragraph(p2, ParagraphStyle('Ch8_P111_2', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 8))
    
    delivs = [
        "<b>Extensive Literature & Gap Analysis:</b> Benchmarked 10 landmark research works, proving that static blacklists and DOM tree scrapers suffer from unacceptable latency (>1.5s), zero-hour detection failures, and susceptibility to server-side cloaking.",
        "<b>Deterministic 35-Feature Extractor (`feature_extractor.py`):</b> Implemented a mathematical engine extracting character lengths, delimiter counts, token distributions, brand keywords, and Shannon information entropy without external network calls in under 2 ms.",
        "<b>Ensemble Random Forest Core (`train_model.py`):</b> Trained 200 decorrelated decision trees, achieving <b>98.64% classification accuracy</b> and an <b>ROC-AUC of 0.9942</b> on balanced test corpora, outperforming Logistic Regression, Decision Trees, and SVM.",
        "<b>High-Throughput RESTful API Gateway (`app.py`):</b> Engineered a lightweight Flask WSGI service processing URL verifications in an average end-to-end turnaround time of <b>12.4 milliseconds</b>.",
        "<b>Modern Single-Page Dashboard (`templates/index.html`):</b> Delivered an interactive user interface featuring modern glassmorphism cards, animated risk gauges, and Chart.js 5-axis threat radar plots.",
        "<b>Persistent ACID Transaction Logger (`scans.db`):</b> Embedded a zero-configuration SQLite relational storage engine maintaining forensic audit records of all scan transactions."
    ]
    for d in delivs:
        elements.append(Paragraph(f"• {d}", ParagraphStyle('Ch8_Deliv', parent=bullet_style, fontSize=8.8, leading=13)))
        elements.append(Spacer(1, 2.5))
    return elements

def get_page_112():
    """Page 112: 8.2 Conclusion"""
    elements = []
    elements.append(Paragraph("<b>8.2 CONCLUSION:</b>", section_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "The primary conclusion established by this research is that <b>pure lexical and structural feature analysis evaluated via "
        "ensemble decision trees provides a superior, proactive, and practical defense against online cyber fraud</b>. Traditional "
        "reliance on static blacklists and remote DOM scrapers represents an outdated paradigm that fails against contemporary "
        "adversaries deploying automated domain generation, fast-flux hosting, and bot-cloaking scripts."
    )
    p2 = (
        "By focusing strictly on the intrinsic syntactic and information-theoretic anomalies embedded within the URL character sequence, "
        "the proposed platform achieves four critical breakthroughs:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch8_P112_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 5))
    elements.append(Paragraph(p2, ParagraphStyle('Ch8_P112_2', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 8))
    
    conc_points = [
        "<b>1. Zero-Hour Threat Neutralization:</b> Newly minted, polymorphic scam links are detected accurately on their very first encounter, eliminating the dangerous 4-to-24 hour propagation latency of centralized blacklist databases.",
        "<b>2. Absolute Client Safety:</b> By eliminating TCP socket connections to remote untrusted endpoints, scanning workstations and network firewalls are completely insulated from drive-by malware downloads and browser exploits.",
        "<b>3. Sub-Second Real-Time Feasibility:</b> Achieving an end-to-end turnaround latency of <b>12.4 milliseconds</b> proves that advanced machine learning can be deployed directly into high-throughput corporate proxies and consumer browsers without perceptible delay.",
        "<b>4. Democratization via Open-Source Technologies:</b> Proves that enterprise-grade cybersecurity tools can be engineered without expensive proprietary licenses, providing an accessible defense solution for SMEs, universities, and individual users."
    ]
    for cp in conc_points:
        elements.append(Paragraph(cp, ParagraphStyle('Ch8_CP', parent=bullet_style, fontSize=8.8, leading=13.5)))
        elements.append(Spacer(1, 4))
    return elements

def get_page_113():
    """Page 113: 8.3 Limitations of Current System"""
    elements = []
    elements.append(Paragraph("<b>8.3 LIMITATIONS OF THE CURRENT SYSTEM:</b>", section_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "In the spirit of rigorous academic inquiry, it is essential to acknowledge the operational boundaries and technical "
        "limitations of the current implementation:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch8_P113_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 8))
    
    limits = [
        ("Static-Only Feature Horizon", "Because the system deliberately restricts analysis to the URL string, it cannot inspect webpage content. If an attacker hosts a credential phishing form on an authentic, reputable cloud domain (such as `docs.google.com/forms` or `firebaseapp.com`), the URL's lexical features will reflect benign domain indicators, potentially yielding a false negative."),
        ("Concept Drift & Evolving TLD Landscape", "Cyber adversaries constantly adapt by adopting newly registered generic top-level domains (gTLDs). Over extended time horizons, static model weights suffer from concept drift, requiring periodic retraining against updated threat corpora."),
        ("Adversarial Evasion via Multi-Hop Shorteners", "If an attacker chains multiple obscure URL shorteners together, the initial static URL reveals zero structural indicators of the eventual landing page until HTTP redirection is resolved."),
        ("Embedded SQLite Concurrency Boundaries", "While SQLite with Write-Ahead Logging comfortably handles hundreds of concurrent queries, massive enterprise deployments processing tens of thousands of simultaneous transactions require distributed database architectures (such as PostgreSQL or Redis caching).")
    ]
    for l_title, l_desc in limits:
        elements.append(Paragraph(f"<b>• {l_title}:</b> {l_desc}", ParagraphStyle('Ch8_Lim', parent=bullet_style, fontSize=8.8, leading=13)))
        elements.append(Spacer(1, 4))
    return elements

def get_page_114():
    """Page 114: 8.4 Future Enhancements (Part 1 - Deep Learning Hybrid Embeddings)"""
    elements = []
    elements.append(Paragraph("<b>8.4 FUTURE ENHANCEMENTS:</b>", section_heading_style))
    elements.append(Paragraph("<b>8.4.1 Hybrid Deep Learning: Character-Level BiLSTM & Transformer Embeddings:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "While the 35-dimensional engineered feature set delivers outstanding accuracy (>98.6%), future iterations of the platform "
        "can integrate character-level deep learning representations to capture subtle sequential nuances:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch8_P114_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 6))
    
    dl_box = [
        [Paragraph("<b>Proposed Hybrid Architecture: Random Forest + Character-Level BiLSTM</b>", body_bold)],
        [Paragraph(
            "<font face='Courier' size='7.5'>"
            "Raw URL String: [ h t t p : / / s e c u r e - b a n k . c o m ]<br/>"
            "&emsp;&emsp;│<br/>"
            "&emsp;&emsp;├──> Branch A: 35 Engineered Lexical Features (Entropy, Ratios, Delimiters)<br/>"
            "&emsp;&emsp;│&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;│<br/>"
            "&emsp;&emsp;│&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;v<br/>"
            "&emsp;&emsp;│&emsp;&emsp;&emsp;<b>Random Forest Classifier (Tabular Representation)</b><br/>"
            "&emsp;&emsp;│<br/>"
            "&emsp;&emsp;└──> Branch B: Character Embeddings (128-dim vectors)<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;│<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;v<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;<b>Bidirectional LSTM / Mini-Transformer Layer</b><br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;│<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;v (Sequential Contextual Representation)<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;<b>Softmax Stacking Ensemble & Final Decision Fusion</b><br/>"
            "</font>",
            body_style
        )]
    ]
    t_dl = Table(dl_box, colWidths=[500])
    t_dl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (-1,-1), 1, PRIMARY_COLOR),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    elements.append(t_dl)
    elements.append(Spacer(1, 8))
    
    p2 = (
        "<b>Anticipated Benefits:</b> By fusing expert-crafted domain features (entropy, keywords) with self-learned character sequence "
        "embeddings, the hybrid architecture will achieve heightened resilience against novel typosquatting permutations and character substitutions."
    )
    elements.append(Paragraph(p2, ParagraphStyle('Ch8_P114_2', parent=body_style, fontSize=8.8, leading=13)))
    return elements

def get_page_115():
    """Page 115: 8.4 Future Enhancements (Part 2 - Browser Extensions & Global Telemetry)"""
    elements = []
    elements.append(Paragraph("<b>8.4 FUTURE ENHANCEMENTS (CONTINUED):</b>", section_heading_style))
    elements.append(Paragraph("<b>8.4.2 Browser Extension Deployment & Collaborative Threat Telemetry:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "Future operational enhancements will expand the platform's delivery footprint from a standalone web portal into seamless "
        "endpoint protection tools:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch8_P115_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 6))
    
    future_ops = [
        "<b>Cross-Platform Web Browser Extension:</b> Develop lightweight Chrome and Firefox extensions that intercept hyperlink clicks in real-time. By compiling the Random Forest estimator into WebAssembly (Wasm) or ONNX Runtime, inference can execute directly inside the client browser in under <b>5 milliseconds</b> without transmitting URLs across the network, guaranteeing total privacy.",
        "<b>DNS-over-HTTPS (DoH) Filtering Gateway:</b> Package the feature extraction engine into a custom recursive DNS resolver (implementing RFC 8484). Malicious domain names can be sinkholed at the router or gateway level before HTTP connections are initiated.",
        "<b>Automated Online Active Learning:</b> Implement an active learning daemon that continuously collects low-confidence edge cases (e.g., URLs with risk scores between 45% and 55%), submitting them to human threat analysts for verification and automatically retraining model weights weekly.",
        "<b>Decentralized Threat Intelligence Sharing (STIX/TAXII):</b> Integrate standard cybersecurity threat-sharing protocols (STIX v2.1 and TAXII) to allow automated publishing of newly identified fraudulent URLs to national Computer Emergency Response Teams (e.g., CERT-In)."
    ]
    for fo in future_ops:
        elements.append(Paragraph(f"• {fo}", ParagraphStyle('Ch8_FO', parent=bullet_style, fontSize=8.8, leading=13)))
        elements.append(Spacer(1, 3))
    return elements

def get_page_116():
    """Page 116: Chapter 8 Summary & Concluding Remarks"""
    elements = []
    elements.append(Paragraph("<b>8.5 CHAPTER 8 SUMMARY & CONCLUDING REMARKS:</b>", section_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "Chapter 8 has synthesized the overarching contributions, empirical achievements, and architectural roadmap of the "
        "<b>Machine Learning based Online Fraud Detection System</b>. The project has demonstrated that machine learning is not merely "
        "a theoretical construct, but an effective, high-throughput, and practical shield against the scourge of cyber fraud."
    )
    p2 = (
        "By systematically replacing reactive blacklists with pure lexical feature engineering and ensemble decision trees, "
        "the project achieves superior detection accuracy (>98.6%), sub-15 millisecond response latency, zero client-side socket hazards, "
        "and transparent explainability."
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch8_P116_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 6))
    elements.append(Paragraph(p2, ParagraphStyle('Ch8_P116_2', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 8))
    
    closing_box = [
        [Paragraph("<b>Concluding Epilogue: Towards a Safer Digital Society</b>", body_bold)],
        [Paragraph(
            "As millions of first-time citizens embrace digital banking, UPI payments, and e-commerce transactions across the globe, "
            "safeguarding digital trust is paramount. This project demonstrates that sophisticated, real-time cyber protection can be "
            "engineered with accessible, open-source technologies, bridging academic research and societal defense.<br/><br/>"
            "<i>“In the ongoing battle between cyber criminals and security defenders, proactive intelligence and mathematical "
            "rigor remain our most resilient shield.”</i>",
            body_style
        )]
    ]
    t_cl = Table(closing_box, colWidths=[500])
    t_cl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (-1,-1), 1, ACCENT_COLOR),
        ('PADDING', (0,0), (-1,-1), 8),
    ]))
    elements.append(t_cl)
    elements.append(Spacer(1, 10))
    
    p3 = (
        "The subsequent sections present comprehensive academic references across peer-reviewed journals, textbooks, and standards, "
        "followed by technical appendices containing verified source code listings and deployment documentation."
    )
    elements.append(Paragraph(p3, ParagraphStyle('Ch8_P116_3', parent=body_style, fontSize=9, leading=13.5)))
    return elements
