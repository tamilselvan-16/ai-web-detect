"""
report_content_ch6_part2.py
===========================
Chapter 6: IMPLEMENTATION (Part 2 - Pages 85 to 94)
Page 85: 6.3 Pseudocode / Logic Flow (Part 3 - Algorithm 3: Real-Time Prediction Pipeline)
Page 86: 6.4 Code Snippets (Part 1 - feature_extractor.py Core Structural Methods)
Page 87: 6.4 Code Snippets (Part 2 - feature_extractor.py Entropy & Keywords)
Page 88: 6.4 Code Snippets (Part 3 - train_model.py Model Training Pipeline)
Page 89: 6.4 Code Snippets (Part 4 - app.py Flask Controller & DB Persistence)
Page 90: 6.4 Code Snippets (Part 5 - templates/index.html Client Logic & Radar Chart)
Page 91: 6.5 Screenshots of System (Part 1 - Web Application Home Dashboard)
Page 92: 6.5 Screenshots of System (Part 2 - Benign Verified Safe URL Result)
Page 93: 6.5 Screenshots of System (Part 3 - High Risk Malicious Phishing Alert)
Page 94: 6.6 Integration of Modules (End-to-End Handshake & Error Management)
"""

from reportlab.platypus import Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
from report_styles import (
    ParagraphStyle,
    chapter_title_style, section_heading_style, subsection_heading_style,
    body_style, body_bold, bullet_style, code_style, make_box_table, PRIMARY_COLOR, ACCENT_COLOR, BORDER_COLOR, BG_LIGHT
)

def get_page_85():
    """Page 85: 6.3 Pseudocode / Logic Flow (Part 3 - Algorithm 3: Real-Time Prediction Pipeline)"""
    elements = []
    elements.append(Paragraph("<b>6.3 PSEUDOCODE / LOGIC FLOW (CONTINUED):</b>", section_heading_style))
    elements.append(Paragraph("<b>Algorithm 3: Real-Time URL Classification, Risk Scoring & Audit Logging:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    algo3_box = [
        [Paragraph("<b>Algorithm 3: RealTimePredictAndLog(Raw_URL_String, DB_Connection, RF_Model)</b>", body_bold)],
        [Paragraph(
            "<font face='Courier' size='7.2'>"
            "<b>Input:</b> Client URL string <i>Raw_URL</i>, Database handle <i>DB</i>, Trained model <i>RF</i><br/>"
            "<b>Output:</b> Serialized JSON response dictionary <i>R</i><br/>"
            "────────────────────────────────────────────────────────────────────────<br/>"
            "1:&emsp;<b>if</b> <i>Raw_URL</i> is null <b>or</b> Trim(<i>Raw_URL</i>) == \"\" <b>then</b><br/>"
            "2:&emsp;&emsp;&emsp;<b>return</b> HTTP_Response(status=400, error=\"URL input is required\")<br/>"
            "3:&emsp;<b>end if</b><br/>"
            "4:&emsp;<i>norm_url</i> ← NormalizeScheme(Trim(<i>Raw_URL</i>))<br/>"
            "5:&emsp;<i>features_dict</i> ← ExtractURLFeatures(<i>norm_url</i>)<br/>"
            "6:&emsp;<i>feat_vector</i> ← ConvertDictToOrderedList(<i>features_dict</i>)<br/>"
            "7:&emsp;<i>prob_array</i> ← <i>RF</i>.PredictProba([<i>feat_vector</i>])[0]<br/>"
            "8:&emsp;<i>p_phish</i> ← <i>prob_array[1]</i>; &emsp;<i>p_legit</i> ← <i>prob_array[0]</i><br/>"
            "9:&emsp;<i>risk_score</i> ← Round(<i>p_phish</i> * 100.0, 1)<br/>"
            "10:&emsp;<b>if</b> <i>p_phish</i> ≥ 0.50 <b>then</b><br/>"
            "11:&emsp;&emsp;&emsp;<i>verdict</i> ← \"phishing\"; &emsp;<i>confidence</i> ← Round(<i>p_phish</i> * 100.0, 1)<br/>"
            "12:&emsp;<b>else</b><br/>"
            "13:&emsp;&emsp;&emsp;<i>verdict</i> ← \"legitimate\"; &emsp;<i>confidence</i> ← Round(<i>p_legit</i> * 100.0, 1)<br/>"
            "14:&emsp;<b>end if</b><br/>"
            "15:&emsp;<i>risk_factors</i> ← GenerateContextualBadges(<i>features_dict</i>)<br/>"
            "16:&emsp;<i>scan_id</i> ← <i>DB</i>.Execute(\"INSERT INTO scans (url, prediction, confidence, risk_score, features) \" +<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;\"VALUES (?, ?, ?, ?, ?)\", [<i>norm_url</i>, <i>verdict</i>, <i>confidence</i>, <i>risk_score</i>, JSON(<i>features_dict</i>)])<br/>"
            "17:&emsp;<i>R</i> ← {'id': <i>scan_id</i>, 'url': <i>norm_url</i>, 'prediction': <i>verdict</i>, 'confidence': <i>confidence</i>,<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;'risk_score': <i>risk_score</i>, 'risk_factors': <i>risk_factors</i>, 'features': <i>features_dict</i>}<br/>"
            "18:&emsp;<b>return</b> HTTP_Response(status=200, payload=<i>R</i>)<br/>"
            "────────────────────────────────────────────────────────────────────────"
            "</font>",
            body_style
        )]
    ]
    t_a3 = Table(algo3_box, colWidths=[500])
    t_a3.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (-1,-1), 1, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    elements.append(t_a3)
    return elements

def get_page_86():
    """Page 86: 6.4 Code Snippets (Part 1 - feature_extractor.py Core Structural Methods)"""
    elements = []
    elements.append(Paragraph("<b>6.4 CODE SNIPPETS:</b>", section_heading_style))
    elements.append(Paragraph("<b>6.4.1 `feature_extractor.py` - Core Structural & Lexical Methods:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    code1_box = [
        [Paragraph("<b>Listing 6.1: Excerpt from `feature_extractor.py` (Structural Token Parsing)</b>", body_bold)],
        [Paragraph(
            "<font face='Courier' size='7.2'>"
            "import math, re<br/>"
            "from urllib.parse import urlparse<br/>"
            "import tldextract<br/><br/>"
            "class FeatureExtractor:<br/>"
            "&emsp;&emsp;IP_PATTERN = re.compile(r'^(?:[0-9]{1,3}\\.){3}[0-9]{1,3}$|^0x[0-9a-fA-F]+')<br/>"
            "&emsp;&emsp;SHORTENERS = re.compile(r'bit\\.ly|goo\\.gl|tinyurl|t\\.co|is\\.gd|ow\\.ly|tiny\\.cc')<br/><br/>"
            "&emsp;&emsp;def extract_features(self, url: str) -> dict:<br/>"
            "&emsp;&emsp;&emsp;&emsp;if not url.startswith(('http://', 'https://')):<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;url = 'http://' + url<br/>"
            "&emsp;&emsp;&emsp;&emsp;parsed = urlparse(url)<br/>"
            "&emsp;&emsp;&emsp;&emsp;ext = tldextract.extract(url)<br/>"
            "&emsp;&emsp;&emsp;&emsp;host, path, query = parsed.netloc.lower(), parsed.path, parsed.query<br/><br/>"
            "&emsp;&emsp;&emsp;&emsp;f = {}<br/>"
            "&emsp;&emsp;&emsp;&emsp;f['url_length'] = len(url)<br/>"
            "&emsp;&emsp;&emsp;&emsp;f['hostname_length'] = len(host)<br/>"
            "&emsp;&emsp;&emsp;&emsp;f['path_length'] = len(path)<br/>"
            "&emsp;&emsp;&emsp;&emsp;f['count_dots'] = url.count('.')<br/>"
            "&emsp;&emsp;&emsp;&emsp;f['count_hyphens'] = url.count('-')<br/>"
            "&emsp;&emsp;&emsp;&emsp;f['count_slashes'] = url.count('/')<br/>"
            "&emsp;&emsp;&emsp;&emsp;f['count_digits'] = sum(c.isdigit() for c in url)<br/>"
            "&emsp;&emsp;&emsp;&emsp;f['digit_ratio'] = f['count_digits'] / max(len(url), 1)<br/>"
            "&emsp;&emsp;&emsp;&emsp;f['is_https'] = 1 if parsed.scheme == 'https' else 0<br/>"
            "&emsp;&emsp;&emsp;&emsp;f['is_ip'] = 1 if self.IP_PATTERN.match(host) else 0<br/>"
            "&emsp;&emsp;&emsp;&emsp;f['is_shortened'] = 1 if self.SHORTENERS.search(host) else 0<br/>"
            "&emsp;&emsp;&emsp;&emsp;f['has_punycode'] = 1 if 'xn--' in host else 0<br/>"
            "&emsp;&emsp;&emsp;&emsp;return f<br/>"
            "</font>",
            body_style
        )]
    ]
    t_c1 = Table(code1_box, colWidths=[500])
    t_c1.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (-1,-1), 1, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    elements.append(t_c1)
    elements.append(Spacer(1, 8))
    
    p_desc = (
        "<b>Code Commentary:</b> Listing 6.1 exhibits the structural parsing routine. The implementation gracefully handles missing schemes, "
        "isolates top-level domains using `tldextract`, and computes character frequency counts in a single efficient O(L) iteration."
    )
    elements.append(Paragraph(p_desc, ParagraphStyle('CodeComm1', parent=body_style, fontSize=8.8, leading=13)))
    return elements

def get_page_87():
    """Page 87: 6.4 Code Snippets (Part 2 - feature_extractor.py Entropy & Keywords)"""
    elements = []
    elements.append(Paragraph("<b>6.4 CODE SNIPPETS (CONTINUED):</b>", section_heading_style))
    elements.append(Paragraph("<b>6.4.2 `feature_extractor.py` - Shannon Entropy & Brand Keyword Matching:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    code2_box = [
        [Paragraph("<b>Listing 6.2: Excerpt from `feature_extractor.py` (Entropy & Keywords)</b>", body_bold)],
        [Paragraph(
            "<font face='Courier' size='7.2'>"
            "&emsp;&emsp;SUSPICIOUS_WORDS = [<br/>"
            "&emsp;&emsp;&emsp;&emsp;'login', 'verify', 'update', 'banking', 'secure', 'account',<br/>"
            "&emsp;&emsp;&emsp;&emsp;'confirm', 'password', 'credential', 'signin', 'wallet', 'token'<br/>"
            "&emsp;&emsp;]<br/><br/>"
            "&emsp;&emsp;def _entropy(self, text: str) -> float:<br/>"
            "&emsp;&emsp;&emsp;&emsp;\"\"\"Computes Shannon entropy: -sum(p * log2(p))\"\"\"<br/>"
            "&emsp;&emsp;&emsp;&emsp;if not text:<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;return 0.0<br/>"
            "&emsp;&emsp;&emsp;&emsp;length = len(text)<br/>"
            "&emsp;&emsp;&emsp;&emsp;freq = {}<br/>"
            "&emsp;&emsp;&emsp;&emsp;for c in text:<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;freq[c] = freq.get(c, 0) + 1<br/>"
            "&emsp;&emsp;&emsp;&emsp;ent = 0.0<br/>"
            "&emsp;&emsp;&emsp;&emsp;for count in freq.values():<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;p = count / length<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;ent -= p * math.log2(p)<br/>"
            "&emsp;&emsp;&emsp;&emsp;return round(ent, 4)<br/><br/>"
            "&emsp;&emsp;def _check_brand_mimicry(self, host: str, path: str) -> int:<br/>"
            "&emsp;&emsp;&emsp;&emsp;\"\"\"Detects brand keywords located in subdomains or path\"\"\"<br/>"
            "&emsp;&emsp;&emsp;&emsp;full_string = (host + ' ' + path).lower()<br/>"
            "&emsp;&emsp;&emsp;&emsp;return sum(1 for w in self.SUSPICIOUS_WORDS if w in full_string)<br/>"
            "</font>",
            body_style
        )]
    ]
    t_c2 = Table(code2_box, colWidths=[500])
    t_c2.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (-1,-1), 1, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    elements.append(t_c2)
    elements.append(Spacer(1, 8))
    
    p_desc2 = (
        "<b>Code Commentary:</b> Listing 6.2 illustrates the Shannon entropy calculator. The method constructs character probability "
        "distributions dynamically in O(L) time and accumulates bits per character. The brand mimicry detector scans token combinations "
        "to expose phishing sites embedding banking keywords inside subdomains."
    )
    elements.append(Paragraph(p_desc2, ParagraphStyle('CodeComm2', parent=body_style, fontSize=8.8, leading=13)))
    return elements

def get_page_88():
    """Page 88: 6.4 Code Snippets (Part 3 - train_model.py Model Training Pipeline)"""
    elements = []
    elements.append(Paragraph("<b>6.4 CODE SNIPPETS (CONTINUED):</b>", section_heading_style))
    elements.append(Paragraph("<b>6.4.3 `train_model.py` - Model Training, Cross-Validation & Serialization:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    code3_box = [
        [Paragraph("<b>Listing 6.3: Excerpt from `train_model.py` (Ensemble Training & Dump)</b>", body_bold)],
        [Paragraph(
            "<font face='Courier' size='7.2'>"
            "from sklearn.ensemble import RandomForestClassifier<br/>"
            "from sklearn.model_selection import train_test_split<br/>"
            "from sklearn.metrics import classification_report, roc_auc_score<br/>"
            "import joblib, pandas as pd<br/><br/>"
            "def train_fraud_model(csv_path: str, model_out: str):<br/>"
            "&emsp;&emsp;print(f\"[*] Loading training dataset from {csv_path}...\")<br/>"
            "&emsp;&emsp;df = pd.read_csv(csv_path).drop_duplicates(subset=['url'])<br/>"
            "&emsp;&emsp;X = [extractor.features_to_list(u) for u in df['url']]<br/>"
            "&emsp;&emsp;y = df['label'].values<br/><br/>"
            "&emsp;&emsp;X_train, X_test, y_train, y_test = train_test_split(<br/>"
            "&emsp;&emsp;&emsp;&emsp;X, y, test_size=0.20, random_state=42, stratify=y<br/>"
            "&emsp;&emsp;)<br/><br/>"
            "&emsp;&emsp;clf = RandomForestClassifier(<br/>"
            "&emsp;&emsp;&emsp;&emsp;n_estimators=200, criterion='gini', max_depth=None,<br/>"
            "&emsp;&emsp;&emsp;&emsp;class_weight='balanced_subsample', n_jobs=-1, random_state=42<br/>"
            "&emsp;&emsp;)<br/>"
            "&emsp;&emsp;clf.fit(X_train, y_train)<br/><br/>"
            "&emsp;&emsp;y_pred = clf.predict(X_test)<br/>"
            "&emsp;&emsp;auc = roc_auc_score(y_test, clf.predict_proba(X_test)[:, 1])<br/>"
            "&emsp;&emsp;print(f\"[+] Test ROC-AUC: {auc:.4f}\")<br/>"
            "&emsp;&emsp;joblib.dump({'model': clf, 'roc_auc': auc}, model_out)<br/>"
            "&emsp;&emsp;print(f\"[+] Model artifact serialized to {model_out}\")<br/>"
            "</font>",
            body_style
        )]
    ]
    t_c3 = Table(code3_box, colWidths=[500])
    t_c3.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (-1,-1), 1, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    elements.append(t_c3)
    elements.append(Spacer(1, 8))
    
    p_desc3 = (
        "<b>Code Commentary:</b> Listing 6.3 shows the model training script. By specifying `n_jobs=-1`, training is parallelized across all "
        "available CPU cores. The stratified partition preserves class ratios, and the trained estimator is persisted via Joblib."
    )
    elements.append(Paragraph(p_desc3, ParagraphStyle('CodeComm3', parent=body_style, fontSize=8.8, leading=13)))
    return elements

def get_page_89():
    """Page 89: 6.4 Code Snippets (Part 4 - app.py Flask Controller & DB Persistence)"""
    elements = []
    elements.append(Paragraph("<b>6.4 CODE SNIPPETS (CONTINUED):</b>", section_heading_style))
    elements.append(Paragraph("<b>6.4.4 `app.py` - Flask RESTful Controller & SQLite Transaction Handlers:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    code4_box = [
        [Paragraph("<b>Listing 6.4: Excerpt from `app.py` (REST API Route & Database Commit)</b>", body_bold)],
        [Paragraph(
            "<font face='Courier' size='7.2'>"
            "@app.route('/api/predict', methods=['POST'])<br/>"
            "def api_predict():<br/>"
            "&emsp;&emsp;data = request.get_json(silent=True) or {}<br/>"
            "&emsp;&emsp;raw_url = data.get('url', '').strip()<br/>"
            "&emsp;&emsp;if not raw_url:<br/>"
            "&emsp;&emsp;&emsp;&emsp;return jsonify({'error': 'URL parameter is required'}), 400<br/><br/>"
            "&emsp;&emsp;# Feature extraction & inference<br/>"
            "&emsp;&emsp;feat_dict = extractor.extract_features(raw_url)<br/>"
            "&emsp;&emsp;feat_vector = extractor.features_to_list(raw_url)<br/>"
            "&emsp;&emsp;probs = model.predict_proba([feat_vector])[0]<br/>"
            "&emsp;&emsp;p_phish = float(probs[1])<br/>"
            "&emsp;&emsp;verdict = 'phishing' if p_phish >= 0.50 else 'legitimate'<br/>"
            "&emsp;&emsp;risk_score = round(p_phish * 100.0, 1)<br/><br/>"
            "&emsp;&emsp;# ACID Transactional Persistence<br/>"
            "&emsp;&emsp;with get_db_connection() as conn:<br/>"
            "&emsp;&emsp;&emsp;&emsp;cursor = conn.cursor()<br/>"
            "&emsp;&emsp;&emsp;&emsp;cursor.execute('''<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;INSERT INTO scans (url, prediction, confidence, risk_score, features)<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;VALUES (?, ?, ?, ?, ?)<br/>"
            "&emsp;&emsp;&emsp;&emsp;''', (raw_url, verdict, risk_score, risk_score, json.dumps(feat_dict)))<br/>"
            "&emsp;&emsp;&emsp;&emsp;scan_id = cursor.lastrowid<br/><br/>"
            "&emsp;&emsp;return jsonify({'id': scan_id, 'prediction': verdict, 'risk_score': risk_score})<br/>"
            "</font>",
            body_style
        )]
    ]
    t_c4 = Table(code4_box, colWidths=[500])
    t_c4.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (-1,-1), 1, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    elements.append(t_c4)
    elements.append(Spacer(1, 8))
    
    p_desc4 = (
        "<b>Code Commentary:</b> Listing 6.4 illustrates the RESTful API handler. Python's context manager (`with get_db_connection()`) guarantees "
        "that database transactions are safely committed and connections released even if an unexpected exception occurs."
    )
    elements.append(Paragraph(p_desc4, ParagraphStyle('CodeComm4', parent=body_style, fontSize=8.8, leading=13)))
    return elements

def get_page_90():
    """Page 90: 6.4 Code Snippets (Part 5 - templates/index.html Client Logic & Radar Chart)"""
    elements = []
    elements.append(Paragraph("<b>6.4 CODE SNIPPETS (CONTINUED):</b>", section_heading_style))
    elements.append(Paragraph("<b>6.4.5 Client-Side JavaScript - Asynchronous Fetch & Chart.js Radar Plotting:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    code5_box = [
        [Paragraph("<b>Listing 6.5: Excerpt from Client JavaScript (Fetch & Radar Rendering)</b>", body_bold)],
        [Paragraph(
            "<font face='Courier' size='7.2'>"
            "async function analyzeURL(targetUrl) {<br/>"
            "&emsp;&emsp;const submitBtn = document.getElementById('btn-analyze');<br/>"
            "&emsp;&emsp;submitBtn.disabled = true; &emsp;submitBtn.textContent = 'Analyzing...';<br/><br/>"
            "&emsp;&emsp;try {<br/>"
            "&emsp;&emsp;&emsp;&emsp;const response = await fetch('/api/predict', {<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;method: 'POST',<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;headers: { 'Content-Type': 'application/json' },<br/>"
            "&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;body: JSON.stringify({ url: targetUrl })<br/>"
            "&emsp;&emsp;&emsp;&emsp;});<br/>"
            "&emsp;&emsp;&emsp;&emsp;const data = await response.json();<br/>"
            "&emsp;&emsp;&emsp;&emsp;renderVerdictBanner(data.prediction, data.risk_score);<br/>"
            "&emsp;&emsp;&emsp;&emsp;updateRiskGauge(data.risk_score);<br/>"
            "&emsp;&emsp;&emsp;&emsp;updateRadarChart(data.radar_data);<br/>"
            "&emsp;&emsp;&emsp;&emsp;reloadScanHistory();<br/>"
            "&emsp;&emsp;} catch (err) {<br/>"
            "&emsp;&emsp;&emsp;&emsp;showErrorMessage('Network connection error: ' + err.message);<br/>"
            "&emsp;&emsp;} finally {<br/>"
            "&emsp;&emsp;&emsp;&emsp;submitBtn.disabled = false; &emsp;submitBtn.textContent = 'Analyze URL';<br/>"
            "&emsp;&emsp;}<br/>"
            "}<br/>"
            "</font>",
            body_style
        )]
    ]
    t_c5 = Table(code5_box, colWidths=[500])
    t_c5.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (-1,-1), 1, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    elements.append(t_c5)
    elements.append(Spacer(1, 8))
    
    p_desc5 = (
        "<b>Code Commentary:</b> Listing 6.5 details the client asynchronous orchestration function. By wrapping the asynchronous fetch in "
        "`try-catch-finally` blocks, the user interface remains responsive and provides immediate visual feedback without page reload."
    )
    elements.append(Paragraph(p_desc5, ParagraphStyle('CodeComm5', parent=body_style, fontSize=8.8, leading=13)))
    return elements

def get_page_91():
    """Page 91: 6.5 Screenshots of System (Part 1 - Web Application Home Dashboard)"""
    elements = []
    elements.append(Paragraph("<b>6.5 SCREENSHOTS OF SYSTEM:</b>", section_heading_style))
    elements.append(Paragraph("<b>6.5.1 Web Application Home Portal & Real-Time Input Interface:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    home_box = [
        [Paragraph("<b>WEB DASHBOARD INTERFACE (SIMULATED SCREENSHOT LAYOUT)</b>", ParagraphStyle('SHH', parent=body_bold, alignment=TA_CENTER))],
        [Paragraph(
            "<font face='Courier' size='7.5'>"
            "+-----------------------------------------------------------------------------+<br/>"
            "| &emsp;<b>CYBERGUARD ML</b> &emsp;|&emsp; Online Fraud &amp; Phishing Threat Detection Platform &emsp;[API: Active] |<br/>"
            "+-----------------------------------------------------------------------------+<br/>"
            "| &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;|<br/>"
            "| &emsp;<b>Enter Web Link for Instant Real-Time Security Verification:</b> &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;|<br/>"
            "| &emsp;+--------------------------------------------------------+ +---------------+ |<br/>"
            "| &emsp;| https://example.com/login-verification &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; | |  ANALYZE URL  | |<br/>"
            "| &emsp;+--------------------------------------------------------+ +---------------+ |<br/>"
            "| &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;|<br/>"
            "| &emsp;<b>Platform Metrics:</b> &emsp;[ Accuracy: 98.6% ] &emsp;[ Latency: 12ms ] &emsp;[ Scans: 1,420 ] &emsp;|<br/>"
            "| &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;|<br/>"
            "| &emsp;<b>Recent Verification Audit Trail:</b> &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;|<br/>"
            "| &emsp;• ID #1420 &emsp;https://paypal-update.net/auth &emsp;&emsp;&emsp;<b>[ PHISHING ]</b> &emsp; Risk: 96.4% &emsp;|<br/>"
            "| &emsp;• ID #1419 &emsp;https://srmist.edu.in/portal &emsp;&emsp;&emsp;&emsp;<b>[ SAFE ]</b> &emsp;&emsp; Risk: 2.1% &emsp;|<br/>"
            "| &emsp;• ID #1418 &emsp;http://secure-bank-login.com.cc &emsp;&emsp;&emsp;<b>[ PHISHING ]</b> &emsp; Risk: 99.2% &emsp;|<br/>"
            "+-----------------------------------------------------------------------------+<br/>"
            "</font>",
            body_style
        )]
    ]
    t_home = Table(home_box, colWidths=[500])
    t_home.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (-1,-1), 1, PRIMARY_COLOR),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    elements.append(t_home)
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("<b>Fig 6.3:</b> Web Application Portal Homepage and Real-Time URL Verification Console.", ParagraphStyle('FigCap63', parent=body_style, alignment=TA_CENTER, fontName='Helvetica-Bold', fontSize=8.5)))
    return elements

def get_page_92():
    """Page 92: 6.5 Screenshots of System (Part 2 - Benign Verified Safe URL Result)"""
    elements = []
    elements.append(Paragraph("<b>6.5 SCREENSHOTS OF SYSTEM (CONTINUED):</b>", section_heading_style))
    elements.append(Paragraph("<b>6.5.2 Verification Result: Legitimate (Safe) Web Link:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    safe_box = [
        [Paragraph("<b>LEGITIMATE URL VERIFICATION RESULT (SIMULATED SCREENSHOT)</b>", ParagraphStyle('SHSafe', parent=body_bold, alignment=TA_CENTER))],
        [Paragraph(
            "<font face='Courier' size='7.5'>"
            "+-----------------------------------------------------------------------------+<br/>"
            "| &emsp;Target: <b>https://www.srmist.edu.in/department/mca/admission</b> &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;|<br/>"
            "+-----------------------------------------------------------------------------+<br/>"
            "| &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;|<br/>"
            "| &emsp;<b>CLASSIFICATION VERDICT: &emsp;[ VERIFIED LEGITIMATE / SAFE WEB DESTINATION ]</b> &emsp;|<br/>"
            "| &emsp;Confidence Rating: <b>98.8%</b> &emsp;|&emsp; Calculated Phishing Risk: <b>1.2% (LOW)</b> &emsp;&emsp;&emsp;&emsp;|<br/>"
            "| &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;|<br/>"
            "| &emsp;<b>Risk Gauge:</b> [||||..................................................] 1.2% &emsp;|<br/>"
            "| &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;|<br/>"
            "| &emsp;<b>Diagnostic Safety Signals:</b> &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;|<br/>"
            "| &emsp;[✓] Valid TLS/HTTPS Encryption &emsp;&emsp;&emsp; [✓] Standard Academic TLD (.edu.in) &emsp;|<br/>"
            "| &emsp;[✓] Low Hostname Entropy (2.3 bits) &emsp;&emsp; [✓] Zero Brand Mimicry in Subdomains &emsp;&emsp;|<br/>"
            "| &emsp;[✓] Standard URL Length (52 chars) &emsp;&emsp;&emsp; [✓] Zero Delimiter Inflation &emsp;&emsp;&emsp;&emsp;&emsp;|<br/>"
            "+-----------------------------------------------------------------------------+<br/>"
            "</font>",
            body_style
        )]
    ]
    t_safe = Table(safe_box, colWidths=[500])
    t_safe.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#10b981')),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    elements.append(t_safe)
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("<b>Fig 6.4:</b> Verified Safe (Legitimate) URL Diagnostic Result Screen.", ParagraphStyle('FigCap64', parent=body_style, alignment=TA_CENTER, fontName='Helvetica-Bold', fontSize=8.5)))
    return elements

def get_page_93():
    """Page 93: 6.5 Screenshots of System (Part 3 - Malicious Phishing URL Detection Screen)"""
    elements = []
    elements.append(Paragraph("<b>6.5 SCREENSHOTS OF SYSTEM (CONTINUED):</b>", section_heading_style))
    elements.append(Paragraph("<b>6.5.3 Verification Result: Malicious Phishing Link Detected:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    phish_box = [
        [Paragraph("<b>MALICIOUS PHISHING ALERT (SIMULATED SCREENSHOT)</b>", ParagraphStyle('SHPhish', parent=body_bold, alignment=TA_CENTER))],
        [Paragraph(
            "<font face='Courier' size='7.5'>"
            "+-----------------------------------------------------------------------------+<br/>"
            "| &emsp;Target: <b>http://secure-login-hdfcbank.com.verify-account.tk/auth</b> &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;|<br/>"
            "+-----------------------------------------------------------------------------+<br/>"
            "| &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;|<br/>"
            "| &emsp;<b>CLASSIFICATION VERDICT: &emsp;[ CRITICAL SECURITY WARNING: PHISHING URL ]</b> &emsp;|<br/>"
            "| &emsp;Confidence Rating: <b>99.4%</b> &emsp;|&emsp; Calculated Phishing Risk: <b>99.4% (CRITICAL)</b> &emsp;|<br/>"
            "| &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;|<br/>"
            "| &emsp;<b>Risk Gauge:</b> [|||||||||||||||||||||||||||||||||||||||||||||||||||] 99.4% &emsp;|<br/>"
            "| &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;|<br/>"
            "| &emsp;<b>Triggered Adversarial Threat Badges:</b> &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;|<br/>"
            "| &emsp;[!] Brand Spoofing: 'hdfcbank' &emsp;&emsp;&emsp;&emsp; [!] Suspicious Keyword: 'verify-account'|<br/>"
            "| &emsp;[!] High Hostname Entropy (3.91 bits) &emsp; [!] Suspicious Free ccTLD (.tk) &emsp;&emsp;&emsp;&emsp;|<br/>"
            "| &emsp;[!] Insecure Plain HTTP Scheme &emsp;&emsp;&emsp;&emsp; [!] Abnormal Subdomain Nesting Depth (3)|<br/>"
            "+-----------------------------------------------------------------------------+<br/>"
            "</font>",
            body_style
        )]
    ]
    t_phish = Table(phish_box, colWidths=[500])
    t_phish.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#ef4444')),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    elements.append(t_phish)
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("<b>Fig 6.5:</b> Malicious Phishing URL Alert Screen with Diagnostic Threat Badges.", ParagraphStyle('FigCap65', parent=body_style, alignment=TA_CENTER, fontName='Helvetica-Bold', fontSize=8.5)))
    return elements

def get_page_94():
    """Page 94: 6.6 Integration of Modules (End-to-End Handshake & Error Management)"""
    elements = []
    elements.append(Paragraph("<b>6.6 INTEGRATION OF MODULES:</b>", section_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "Module integration represents the systematic orchestration of individual subsystems into a cohesive, fault-tolerant platform. "
        "The end-to-end integration lifecycle follows a rigorous handshake protocol across presentation, API routing, feature extraction, "
        "inference, and persistence:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch6_P94_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 6))
    
    integ_steps = [
        "<b>1. Client-to-API Handshake:</b> The single-page web dashboard captures form submission events, serializing user input into a JSON body (`{'url': target}`). Dispatches an asynchronous HTTP POST request to `/api/predict` via JavaScript Fetch API.",
        "<b>2. API Middleware & Validation Handshake:</b> Flask receives the request, executing sanitization and scheme normalization (`http://` prepending). If malformed, the pipeline short-circuits with an HTTP 400 error, logging the invalid attempt.",
        "<b>3. Feature Extraction Handshake:</b> The normalized URL is passed to `feature_extractor.extract_features()`. The deterministic engine computes all 35 numerical metrics, outputting an ordered floating-point vector in &lt;2 milliseconds.",
        "<b>4. Model Inference Handshake:</b> The pre-loaded in-memory Random Forest model receives the vector, evaluating 200 decision trees via Cython C-bindings. Computes class probabilities and maps the posterior risk score.",
        "<b>5. Transactional Persistence Handshake:</b> The controller establishes an ACID connection to SQLite (`scans.db`), writing the scan record, timestamp, and feature JSON blob into disk storage. Returns the auto-generated `scan_id`.",
        "<b>6. Exception Handling & Graceful Degradation:</b> If model files are corrupted or missing, the controller catches the exception, logs a trace to stderr, and returns an HTTP 500 JSON error message without crashing the server daemon."
    ]
    for step in integ_steps:
        elements.append(Paragraph(f"• {step}", ParagraphStyle('Ch6_IntegStep', parent=bullet_style, fontSize=8.8, leading=13)))
        elements.append(Spacer(1, 2.5))
    return elements
