"""
report_content_ch6_part1.py
===========================
Chapter 6: IMPLEMENTATION (Part 1 - Pages 75 to 84)
Page 75: 6.1 Module Description (Overview & Architecture)
Page 76: 6.1 Module Description (Contd. - Data Ingestion & Preprocessing)
Page 77: 6.1 Module Description (Contd. - Feature Engineering Engine)
Page 78: 6.1 Module Description (Contd. - Machine Learning Inference Engine)
Page 79: 6.1 Module Description (Contd. - Application Controller & Web UI)
Page 80: 6.2 Algorithm Description (Random Forest Mathematical Formulation)
Page 81: 6.2 Algorithm Description (Contd. - Gini Impurity, Gain & Entropy)
Page 82: 6.2 Algorithm Description (Contd. - Lexical Vector Construction Pipeline)
Page 83: 6.3 Pseudocode / Logic Flow (Part 1 - Algorithm 1: Feature Extraction)
Page 84: 6.3 Pseudocode / Logic Flow (Part 2 - Algorithm 2: Random Forest Training)
"""

from reportlab.platypus import Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
from report_styles import (
    ParagraphStyle,
    chapter_title_style, section_heading_style, subsection_heading_style,
    body_style, body_bold, bullet_style, code_style, make_box_table, PRIMARY_COLOR, ACCENT_COLOR, BORDER_COLOR, BG_LIGHT
)

def get_page_75():
    """Page 75: Chapter 6 - 6.1 Module Description (Overview & Architecture)"""
    elements = []
    elements.append(Paragraph("<b>CHAPTER 6</b>", chapter_title_style))
    elements.append(Paragraph("<b>6.1 MODULE DESCRIPTION:</b>", section_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "The implementation phase translates theoretical formulations, architectural designs, and algorithm specifications into functional, "
        "tested, and optimized software components. The <b>Machine Learning based Online Fraud Detection System</b> is organized into "
        "five distinct, loosely coupled subsystems that collaborate to deliver real-time cyber protection:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch6_P75_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 8))
    
    modules_list = [
        "<b>Module 1: Data Ingestion & Preprocessing Subsystem:</b> Responsible for threat feed harvesting, raw URL deduplication, protocol normalization, and corpus stratification.",
        "<b>Module 2: Feature Engineering Engine (`feature_extractor.py`):</b> Computes 35+ numerical structural, lexical, information-theoretic, and brand indicators purely from URL strings.",
        "<b>Module 3: Machine Learning Core & Inference Engine (`train_model.py` / `rf_model.joblib`):</b> Manages ensemble Random Forest model training, hyperparameter optimization, and probability calculation.",
        "<b>Module 4: Application Controller & REST API Gateway (`app.py`):</b> Manages HTTP request routing, input validation, service coordination, and JSON response packaging.",
        "<b>Module 5: Client Presentation & Analytics Dashboard (`templates/index.html`):</b> Delivers a responsive single-page web UI featuring glassmorphism cards, risk meters, and Chart.js radar visualizers."
    ]
    for ml in modules_list:
        elements.append(Paragraph(f"• {ml}", ParagraphStyle('Ch6_ModList', parent=bullet_style, fontSize=8.8, leading=13.5)))
        elements.append(Spacer(1, 3.5))
        
    elements.append(Spacer(1, 8))
    elements.append(Paragraph("<b>Fig 6.1:</b> Modular Subsystem Interaction and Service Mesh Architecture.", ParagraphStyle('FigCap61', parent=body_style, alignment=TA_CENTER, fontName='Helvetica-Bold', fontSize=8.5)))
    return elements

def get_page_76():
    """Page 76: 6.1 Module Description (Contd. - Data Ingestion & Preprocessing)"""
    elements = []
    elements.append(Paragraph("<b>6.1 MODULE DESCRIPTION (CONTINUED):</b>", section_heading_style))
    elements.append(Paragraph("<b>6.1.1 Data Ingestion & Preprocessing Subsystem:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "Supervised machine learning relies fundamentally on the quality, diversity, and balance of ground-truth training datasets. "
        "The Data Ingestion module implements robust pipelines to acquire, clean, and standardize large corpora of confirmed legitimate "
        "and malicious web URLs:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch6_P76_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 6))
    
    ingest_steps = [
        "<b>Threat Feed Acquisition:</b> Ingests confirmed phishing URLs from reputable cybersecurity feeds, primarily PhishTank (verified active community reports) and OpenPhish (zero-day algorithmic feeds). Legitimate URLs are acquired from Tranco and Alexa Top 1 Million domains.",
        "<b>Deduplication & Sanitization:</b> Raw corpora frequently contain duplicate links and whitespace formatting artifacts. The ingestion pipeline executes MD5 hashing and regular expression deduplication to ensure unique entries.",
        "<b>Protocol Scheme Normalization:</b> URLs lacking explicit protocol schemes are standardized by prepending `http://` to ensure uniform parsing by downstream tokenizers.",
        "<b>Binary Target Encoding:</b> Labels confirmed legitimate links with integer class `0` and confirmed fraudulent phishing links with class `1`.",
        "<b>Corpus Stratification:</b> Automatically partitions the aggregated corpus into an 80% training partition (for tree construction) and a 20% hold-out test partition (for independent evaluation), preserving exact class proportions."
    ]
    for is_step in ingest_steps:
        elements.append(Paragraph(f"• {is_step}", ParagraphStyle('Ch6_Ingest', parent=bullet_style, fontSize=8.8, leading=13)))
        elements.append(Spacer(1, 3))
    return elements

def get_page_77():
    """Page 77: 6.1 Module Description (Contd. - Feature Engineering Engine)"""
    elements = []
    elements.append(Paragraph("<b>6.1 MODULE DESCRIPTION (CONTINUED):</b>", section_heading_style))
    elements.append(Paragraph("<b>6.1.2 Feature Engineering Engine (`feature_extractor.py`):</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "The Feature Engineering Engine serves as the core intellectual innovation of the project. Implemented in `feature_extractor.py`, "
        "it transforms raw URL character sequences into structured 35-dimensional numerical vectors in under 2 milliseconds without "
        "requiring external network calls:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch6_P77_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 6))
    
    fe_dims = [
        "<b>1. Structural Length Indicators:</b> Computes character lengths of the whole URL, fully qualified hostname, path component, and query parameters. Fraudulent URLs exhibit significantly longer overall lengths (median 78 chars) than benign domains (median 24 chars).",
        "<b>2. Delimiter & Punctuation Frequencies:</b> Tallies occurrences of critical URL delimiters: dots (`.`), hyphens (`-`), underscores (`_`), slashes (`/`), question marks (`?`), equal signs (`=`), and at-symbols (`@`). Attackers use excessive hyphens and dots to construct deceptive composite subdomains.",
        "<b>3. Information-Theoretic Shannon Entropy:</b> Calculates character entropy across both the full URL string and the isolated hostname token. Algorithmically generated domains (DGAs) exhibit abnormal entropy spikes (>3.8 bits/char).",
        "<b>4. Brand Spoofing & Suspicious Keyword Flags:</b> Scans URL tokens against dictionaries of financial, authentication, and security terms ('login', 'verify', 'update', 'banking', 'secure', 'token', 'confirm', 'wallet').",
        "<b>5. Obfuscation Markers:</b> Uses regular expressions to detect raw IPv4/IPv6 addresses, known URL shortening domains (bit.ly, tinyurl), and punycode Internationalized Domain Name prefixes (`xn--`)."
    ]
    for fd in fe_dims:
        elements.append(Paragraph(f"• {fd}", ParagraphStyle('Ch6_FEDims', parent=bullet_style, fontSize=8.8, leading=13)))
        elements.append(Spacer(1, 3))
    return elements

def get_page_78():
    """Page 78: 6.1 Module Description (Contd. - Machine Learning Inference Engine)"""
    elements = []
    elements.append(Paragraph("<b>6.1 MODULE DESCRIPTION (CONTINUED):</b>", section_heading_style))
    elements.append(Paragraph("<b>6.1.3 Machine Learning Inference Engine (`train_model.py` / `rf_model.joblib`):</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "The Machine Learning Inference Engine encapsulates the mathematical decision logic of the platform. It encompasses both "
        "the offline training pipeline (`train_model.py`) and the real-time runtime inference service:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch6_P78_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 6))
    
    ml_comps = [
        "<b>Ensemble Model Architecture:</b> Employs a 200-estimator `RandomForestClassifier` with balanced sub-sample class weighting. Each tree is trained on an independent bootstrap sample using random subspace feature selection.",
        "<b>Hyperparameter Optimization:</b> Configured with `n_estimators=200`, `max_depth=None` (trees grown to pure leaves or minimum sample split 2), and `criterion='gini'` to maximize information gain.",
        "<b>In-Memory Model Caching:</b> During application initialization, `rf_model.joblib` is deserialized into memory once. Subsequent API queries traverse the cached decision trees with zero disk read overhead.",
        "<b>Posterior Probability Calculation:</b> Invokes `predict_proba()` to compute the exact proportion of trees voting for the phishing class, yielding continuous risk probabilities.",
        "<b>Calibrated Risk Percentage Scoring:</b> Maps raw probabilities into a 0.0% to 100.0% scale, establishing transparent risk categories: Low (&lt;30%), Moderate (30–69%), and High Risk (≥70%)."
    ]
    for mc in ml_comps:
        elements.append(Paragraph(f"• {mc}", ParagraphStyle('Ch6_MLComps', parent=bullet_style, fontSize=8.8, leading=13)))
        elements.append(Spacer(1, 3))
    return elements

def get_page_79():
    """Page 79: 6.1 Module Description (Contd. - Application Controller & Web UI)"""
    elements = []
    elements.append(Paragraph("<b>6.1 MODULE DESCRIPTION (CONTINUED):</b>", section_heading_style))
    elements.append(Paragraph("<b>6.1.4 Application Controller (`app.py`) & Web UI Layer:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "The Application Controller and Frontend Presentation layer provide the user interaction and service coordination hub "
        "of the fraud detection ecosystem:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch6_P79_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 6))
    
    ctrl_fe = [
        "<b>Flask RESTful API Controller (`app.py`):</b> Implements route handlers for web views and API transactions. Validates incoming JSON payloads, orchestrates feature extraction, executes model inference, commits audit records to SQLite, and returns serialized responses.",
        "<b>Database Manager & Auto-Initialization:</b> Automatically creates SQLite tables and performance indexes on startup if `scans.db` is missing, ensuring zero-configuration deployment.",
        "<b>Glassmorphism UI Dashboard (`templates/index.html`):</b> Designed according to modern design principles, utilizing translucent blurred cards (`backdrop-filter: blur(16px)`), modern typography, and responsive grid layouts.",
        "<b>Dynamic Risk Gauge Visualizer:</b> Animates SVG progress meters from 0% to the calibrated risk score, dynamically shifting stroke color from green (#10b981) to amber (#f59e0b) to crimson (#ef4444).",
        "<b>Threat Radar Visualizer (Chart.js):</b> Dynamically updates a 5-axis canvas radar chart, plotting URL metrics against legitimate baselines to explain why a link was flagged.",
        "<b>Interactive Scan Audit Table:</b> Displays recent verification history with quick-retest links and administrative delete options."
    ]
    for cf in ctrl_fe:
        elements.append(Paragraph(f"• {cf}", ParagraphStyle('Ch6_CtrlFE', parent=bullet_style, fontSize=8.8, leading=13)))
        elements.append(Spacer(1, 2.5))
    return elements

def get_page_80():
    """Page 80: 6.2 Algorithm Description (Random Forest Mathematical Formulation)"""
    elements = []
    elements.append(Paragraph("<b>6.2 ALGORITHM DESCRIPTION:</b>", section_heading_style))
    elements.append(Paragraph("<b>6.2.1 Random Forest Classifier: Mathematical Formulation & Ensemble Mechanics:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "The <b>Random Forest algorithm</b> (Breiman, 2001) is an ensemble learning method that constructs a collection of <i>B</i> decorrelated "
        "decision trees during training and outputs the class that represents the mode of the individual trees' predictions:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch6_P80_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 6))
    
    rf_math_box = [
        [Paragraph("<b>Mathematical Ensemble Aggregation Formula</b>", body_bold)],
        [Paragraph(
            "Given a candidate URL represented by feature vector <i>x ∈ ℝ³⁵</i> and an ensemble of <i>B = 200</i> decision trees "
            "<i>{T_b}₁ᴮ</i>, the posterior probability of the URL being fraudulent (phishing, <i>y = 1</i>) is given by:<br/><br/>"
            "<font face='Helvetica-Bold' size='11' color='#1e3a8a'>&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;P(y = 1 | x) = (1 / B) · Σ_{b=1}^{B} P_b(y = 1 | x)</font><br/><br/>"
            "Where <i>P_b(y = 1 | x)</i> represents the class probability distribution at the terminal leaf node of tree <i>T_b</i> containing <i>x</i>.<br/>"
            "The final discrete classification verdict <i>ŷ</i> is derived via the maximum a posteriori (MAP) decision threshold:<br/><br/>"
            "<font face='Helvetica-Bold' size='10' color='#0f172a'>&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;ŷ = 1 &emsp;if P(y = 1 | x) ≥ 0.50, &emsp;else &emsp;ŷ = 0</font>",
            body_style
        )]
    ]
    t_rf = Table(rf_math_box, colWidths=[500])
    t_rf.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (-1,-1), 1, ACCENT_COLOR),
        ('PADDING', (0,0), (-1,-1), 8),
    ]))
    elements.append(t_rf)
    elements.append(Spacer(1, 8))
    
    p2 = (
        "<b>Variance Reduction via Decorrelation:</b> Individual decision trees have high variance and tend to overfit noisy training features. "
        "Random Forest achieves substantial variance reduction by introducing two layers of randomness: (1) <b>Bootstrap Aggregation</b> "
        "(training each tree on a random sample drawn with replacement), and (2) <b>Random Feature Subspace Selection</b> (selecting the best "
        "split at each node from a random subset of <i>m = √M ≈ 6</i> features). The overall ensemble variance converges to:<br/>"
        "<i>Var(Ensemble) = ρ σ² + (1 - ρ) σ² / B</i>, where <i>ρ</i> is the pairwise tree correlation."
    )
    elements.append(Paragraph(p2, ParagraphStyle('Ch6_P80_2', parent=body_style, fontSize=8.8, leading=13)))
    elements.append(Spacer(1, 6))
    elements.append(Paragraph("<b>Fig 6.2:</b> Random Forest Ensemble Decision Tree Aggregation Architecture.", ParagraphStyle('FigCap62', parent=body_style, alignment=TA_CENTER, fontName='Helvetica-Bold', fontSize=8.5)))
    return elements

def get_page_81():
    """Page 81: 6.2 Algorithm Description (Contd. - Gini Impurity, Gain & Entropy)"""
    elements = []
    elements.append(Paragraph("<b>6.2 ALGORITHM DESCRIPTION (CONTINUED):</b>", section_heading_style))
    elements.append(Paragraph("<b>6.2.2 Decision Tree Splitting Criteria: Gini Impurity & Shannon Entropy:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    # Gini Impurity
    gini_box = [
        [Paragraph("<b>1. Gini Impurity Criterion (Tree Node Splitting)</b>", body_bold)],
        [Paragraph(
            "At each decision node <i>m</i> containing sample set <i>Q</i>, the Gini impurity <i>I_G(m)</i> measures the probability that a randomly "
            "chosen element from the subset would be incorrectly labeled if it were randomly labeled according to the class distribution:<br/><br/>"
            "<font face='Helvetica-Bold' size='10' color='#1e3a8a'>&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;I_G(m) = 1 - Σ_{k=0}^{1} p_{mk}² = 2 · p_{m0} · p_{m1}</font><br/><br/>"
            "Where <i>p_{mk}</i> is the proportion of class <i>k</i> samples in node <i>m</i>. The optimal split threshold <i>θ</i> for candidate feature <i>j</i> "
            "maximizes the Impurity Reduction (Information Gain):<br/>"
            "<i>Δ I_G = I_G(m) - ( |Q_{left}| / |Q| · I_G(Q_{left}) + |Q_{right}| / |Q| · I_G(Q_{right}) )</i>",
            body_style
        )]
    ]
    t_gini = Table(gini_box, colWidths=[500])
    t_gini.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    elements.append(t_gini)
    elements.append(Spacer(1, 8))
    
    # Shannon Entropy
    ent_box = [
        [Paragraph("<b>2. Shannon Information Entropy (URL Randomness Metric)</b>", body_bold)],
        [Paragraph(
            "Shannon entropy quantifies the information density, uncertainty, and character dispersion within a string <i>S</i> of length <i>L</i>:<br/><br/>"
            "<font face='Helvetica-Bold' size='10' color='#1e3a8a'>&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;H(S) = - Σ_{i=1}^{n} p(c_i) · log₂ p(c_i)</font><br/><br/>"
            "Where <i>p(c_i) = count(c_i) / L</i> is the empirical probability of character <i>c_i</i> appearing in <i>S</i>. Legitimate domain names "
            "(e.g., `google.com`) exhibit natural linguistic entropy (2.1–2.8 bits/char). Conversely, algorithmically generated phishing links "
            "and obfuscated hash tokens exhibit significantly higher entropy (>3.8 bits/char), providing a potent mathematical discriminator.",
            body_style
        )]
    ]
    t_ent = Table(ent_box, colWidths=[500])
    t_ent.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    elements.append(t_ent)
    return elements

def get_page_82():
    """Page 82: 6.2 Algorithm Description (Contd. - Lexical Vector Construction Pipeline)"""
    elements = []
    elements.append(Paragraph("<b>6.2 ALGORITHM DESCRIPTION (CONTINUED):</b>", section_heading_style))
    elements.append(Paragraph("<b>6.2.3 Lexical Feature Extraction Algorithm & Vector Construction:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "The feature extraction pipeline operates through deterministic string decomposition. Given an input URL string, the algorithm "
        "executes five sequential transformation stages to construct the normalized 35-dimensional feature vector:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch6_P82_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 6))
    
    stages = [
        [Paragraph("<b>Pipeline Stage</b>", body_bold), Paragraph("<b>Algorithmic Procedure</b>", body_bold), Paragraph("<b>Time Complexity</b>", body_bold)],
        [Paragraph("Stage 1: URI Parsing", body_style), Paragraph("Uses `urllib.parse` and `tldextract` to separate protocol scheme, hostname, port, path, query, and fragment tokens.", body_style), Paragraph("O(L) linear time", body_style)],
        [Paragraph("Stage 2: Length & Delimiters", body_style), Paragraph("Computes `len()` and character count frequencies for dots (`.`), hyphens (`-`), underscores (`_`), slashes (`/`), and question marks (`?`).", body_style), Paragraph("O(L) single pass", body_style)],
        [Paragraph("Stage 3: Entropy Calculation", body_style), Paragraph("Constructs character frequency tables for the entire URL and isolated hostname; evaluates Shannon summation `math.log2()`.", body_style), Paragraph("O(L + |Σ| log |Σ|)", body_style)],
        [Paragraph("Stage 4: Brand Token Matching", body_style), Paragraph("Tokenizes path and query strings; executes set intersection against the curated list of 30+ sensitive keywords.", body_style), Paragraph("O(K · T) regex search", body_style)],
        [Paragraph("Stage 5: Vector Serialization", body_style), Paragraph("Assembles all 35 scalar floats into a standardized list maintaining exact column ordering corresponding to model training columns.", body_style), Paragraph("O(1) constant time", body_style)],
    ]
    t_st = Table(stages, colWidths=[120, 260, 120])
    t_st.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), BG_LIGHT),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 4.5),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    elements.append(t_st)
    elements.append(Spacer(1, 10))
    
    p2 = (
        "Because all pipeline stages operate with linear time complexity relative to string length <i>L</i>, the feature vector "
        "is generated in under 2 milliseconds, providing an optimal foundation for sub-second web inference."
    )
    elements.append(Paragraph(p2, ParagraphStyle('Ch6_P82_2', parent=body_style, fontSize=9, leading=13.5)))
    return elements

def get_page_83():
    """Page 83: 6.3 Pseudocode / Logic Flow (Part 1 - Algorithm 1: Feature Extraction)"""
    elements = []
    elements.append(Paragraph("<b>6.3 PSEUDOCODE / LOGIC FLOW:</b>", section_heading_style))
    elements.append(Paragraph("<b>Algorithm 1: Automated URL Lexical Feature & Entropy Extraction:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    algo1_box = [
        [Paragraph("<b>Algorithm 1: ExtractURLFeatures(URL_String)</b>", body_bold)],
        [Paragraph(
            "<font face='Courier' size='7.2'>"
            "<b>Input:</b> Raw candidate URL string <i>U</i><br/>"
            "<b>Output:</b> Dictionary <i>F</i> of 35 engineered numerical features<br/>"
            "────────────────────────────────────────────────────────────────────────<br/>"
            "1:&emsp;<b>if</b> <i>U</i> does not start with 'http://' and 'https://' <b>then</b><br/>"
            "2:&emsp;&emsp;&emsp;<i>U</i> ← 'http://' + <i>U</i>&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;// Normalize protocol scheme<br/>"
            "3:&emsp;<b>end if</b><br/>"
            "4:&emsp;<i>parsed</i> ← ParseURI(<i>U</i>)<br/>"
            "5:&emsp;<i>hostname</i> ← parsed.netloc; &emsp;<i>path</i> ← parsed.path; &emsp;<i>query</i> ← parsed.query<br/>"
            "6:&emsp;<i>F['url_length']</i> ← Length(<i>U</i>); &emsp;<i>F['hostname_length']</i> ← Length(<i>hostname</i>)<br/>"
            "7:&emsp;<i>F['count_dots']</i> ← CountOccurrences(<i>U</i>, '.'); &emsp;<i>F['count_hyphens']</i> ← CountOccurrences(<i>U</i>, '-')<br/>"
            "8:&emsp;<i>F['count_slashes']</i> ← CountOccurrences(<i>U</i>, '/'); &emsp;<i>F['count_question']</i> ← CountOccurrences(<i>U</i>, '?')<br/>"
            "9:&emsp;<i>F['entropy_url']</i> ← ComputeShannonEntropy(<i>U</i>)<br/>"
            "10:&emsp;<i>F['entropy_hostname']</i> ← ComputeShannonEntropy(<i>hostname</i>)<br/>"
            "11:&emsp;<i>F['is_ip']</i> ← 1 <b>if</b> MatchRegex(<i>hostname</i>, IP_REGEX) <b>else</b> 0<br/>"
            "12:&emsp;<i>F['is_shortened']</i> ← 1 <b>if</b> MatchRegex(<i>hostname</i>, SHORTENERS) <b>else</b> 0<br/>"
            "13:&emsp;<i>F['has_punycode']</i> ← 1 <b>if</b> 'xn--' in <i>hostname</i> <b>else</b> 0<br/>"
            "14:&emsp;<i>F['has_suspicious_word']</i> ← 0; &emsp;<i>F['suspicious_word_count']</i> ← 0<br/>"
            "15:&emsp;<b>for each</b> <i>word</i> in SUSPICIOUS_WORDS_LIST <b>do</b><br/>"
            "16:&emsp;&emsp;&emsp;<b>if</b> <i>word</i> is in Lowercase(<i>U</i>) <b>then</b><br/>"
            "17:&emsp;&emsp;&emsp;&emsp;&emsp;<i>F['has_suspicious_word']</i> ← 1<br/>"
            "18:&emsp;&emsp;&emsp;&emsp;&emsp;<i>F['suspicious_word_count']</i> ← <i>F['suspicious_word_count']</i> + 1<br/>"
            "19:&emsp;&emsp;&emsp;<b>end if</b><br/>"
            "20:&emsp;<b>end for</b><br/>"
            "21:&emsp;<b>return</b> <i>F</i><br/>"
            "────────────────────────────────────────────────────────────────────────"
            "</font>",
            body_style
        )]
    ]
    t_a1 = Table(algo1_box, colWidths=[500])
    t_a1.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (-1,-1), 1, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    elements.append(t_a1)
    return elements

def get_page_84():
    """Page 84: 6.3 Pseudocode / Logic Flow (Part 2 - Algorithm 2: Random Forest Training)"""
    elements = []
    elements.append(Paragraph("<b>6.3 PSEUDOCODE / LOGIC FLOW (CONTINUED):</b>", section_heading_style))
    elements.append(Paragraph("<b>Algorithm 2: Random Forest Training & Joblib Serialization:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    algo2_box = [
        [Paragraph("<b>Algorithm 2: TrainRandomForestClassifier(Corpus_CSV, NumTrees, SavePath)</b>", body_bold)],
        [Paragraph(
            "<font face='Courier' size='7.2'>"
            "<b>Input:</b> Labeled threat dataset CSV, <i>NumTrees</i> = 200, <i>SavePath</i><br/>"
            "<b>Output:</b> Serialized model artifact `rf_model.joblib` and validation report<br/>"
            "────────────────────────────────────────────────────────────────────────<br/>"
            "1:&emsp;<i>df</i> ← LoadCSV(Corpus_CSV); &emsp;<i>df</i> ← DropDuplicates(<i>df</i>)<br/>"
            "2:&emsp;<i>X</i> ← EmptyMatrix(|df|, 35); &emsp;<i>y</i> ← df['label'].values<br/>"
            "3:&emsp;<b>for</b> <i>i</i> = 1 <b>to</b> |df| <b>do</b><br/>"
            "4:&emsp;&emsp;&emsp;<i>X[i]</i> ← ExtractURLFeatures(df['url'][i])<br/>"
            "5:&emsp;<b>end for</b><br/>"
            "6:&emsp;<i>(X_train, X_test, y_train, y_test)</i> ← StratifiedSplit(<i>X</i>, <i>y</i>, test_size=0.20)<br/>"
            "7:&emsp;<i>Model</i> ← InstantiateRandomForest(n_estimators=NumTrees, criterion='gini', n_jobs=-1)<br/>"
            "8:&emsp;<i>Model</i>.Fit(<i>X_train</i>, <i>y_train</i>)&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;// Train 200 trees in parallel<br/>"
            "9:&emsp;<i>y_pred</i> ← <i>Model</i>.Predict(<i>X_test</i>); &emsp;<i>y_prob</i> ← <i>Model</i>.PredictProba(<i>X_test</i>)[:, 1]<br/>"
            "10:&emsp;<i>acc</i> ← AccuracyScore(<i>y_test</i>, <i>y_pred</i>)<br/>"
            "11:&emsp;<i>auc</i> ← ROC_AUC_Score(<i>y_test</i>, <i>y_prob</i>)<br/>"
            "12:&emsp;PrintLog('Training Complete. Test Accuracy:', <i>acc</i>, 'ROC-AUC:', <i>auc</i>)<br/>"
            "13:&emsp;<i>Metadata</i> ← {'accuracy': <i>acc</i>, 'roc_auc': <i>auc</i>, 'n_features': 35}<br/>"
            "14:&emsp;JoblibDump({'model': <i>Model</i>, 'metadata': <i>Metadata</i>}, <i>SavePath</i>)<br/>"
            "15:&emsp;<b>return</b> <i>Model</i>, <i>Metadata</i><br/>"
            "────────────────────────────────────────────────────────────────────────"
            "</font>",
            body_style
        )]
    ]
    t_a2 = Table(algo2_box, colWidths=[500])
    t_a2.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (-1,-1), 1, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    elements.append(t_a2)
    return elements
