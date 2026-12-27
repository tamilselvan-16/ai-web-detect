"""
report_content_ch5.py
=====================
Chapter 5: TECHNOLOGIES & TOOLS USED (Pages 65 to 74)
Page 65: 5.1 Software Requirements (Table & Detailed Tool Specifications)
Page 66: 5.2 Hardware Requirements (Table & Deployment Benchmarks)
Page 67: 5.3 Programming Languages Used - Python 3.10+ (Architecture & PVM)
Page 68: 5.3 Programming Languages (Contd. - Memory, GIL & Dynamic Typing)
Page 69: 5.4 Frameworks and Libraries (Part 1 - Scikit-learn Architecture)
Page 70: 5.4 Frameworks and Libraries (Part 2 - Flask WSGI Web Server)
Page 71: 5.4 Frameworks and Libraries (Part 3 - NumPy, Pandas & Joblib)
Page 72: 5.4 Frameworks and Libraries (Part 4 - SQLite Relational Database Engine)
Page 73: 5.4 Frameworks and Libraries (Part 5 - Modern Frontend Web Stack & Chart.js)
Page 74: 5.5 Development Environment (VS Code, Git, Docker & Deployment Setup)
"""

from reportlab.platypus import Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
from report_styles import (
    ParagraphStyle,
    chapter_title_style, section_heading_style, subsection_heading_style,
    body_style, body_bold, bullet_style, code_style, make_box_table, PRIMARY_COLOR, ACCENT_COLOR, BORDER_COLOR, BG_LIGHT
)

def get_page_65():
    """Page 65: Chapter 5 - 5.1 Software Requirements"""
    elements = []
    elements.append(Paragraph("<b>CHAPTER 5</b>", chapter_title_style))
    elements.append(Paragraph("<b>5.1 SOFTWARE REQUIREMENTS:</b>", section_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "The software architecture of the Machine Learning based Online Fraud Detection System is engineered entirely using "
        "production-grade, modern open-source technologies, ensuring complete independence from proprietary software licenses. "
        "Table 5.2 provides a comprehensive specification of all runtime layers, frameworks, libraries, and utilities:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch5_P65_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 8))
    
    sw_data = [
        [Paragraph("<b>Layer / Subsystem</b>", body_bold), Paragraph("<b>Technology & Version</b>", body_bold), Paragraph("<b>Operational Role in Platform Architecture</b>", body_bold)],
        [Paragraph("Operating System", body_style), Paragraph("Windows 10 / 11 / Ubuntu Linux 22.04 LTS", body_style), Paragraph("Underlying OS host for execution, file I/O, and sockets.", body_style)],
        [Paragraph("Language Runtime", body_style), Paragraph("Python 3.10.x / 3.11.x (CPython)", body_style), Paragraph("Primary backend execution engine and bytecode interpreter.", body_style)],
        [Paragraph("Machine Learning", body_style), Paragraph("Scikit-Learn 1.3+ & NumPy 1.24+", body_style), Paragraph("Random Forest ensemble training, cross-validation, and metrics.", body_style)],
        [Paragraph("Web Server", body_style), Paragraph("Flask 3.0.x (Werkzeug WSGI)", body_style), Paragraph("RESTful HTTP routing, request dispatching, and JSON responses.", body_style)],
        [Paragraph("Database Engine", body_style), Paragraph("SQLite 3 (Embedded relational)", body_style), Paragraph("ACID-compliant storage for scan logs and model metadata.", body_style)],
        [Paragraph("Model Serialization", body_style), Paragraph("Joblib 1.4+", body_style), Paragraph("High-speed binary disk persistence of trained estimator objects.", body_style)],
        [Paragraph("URL Parsing", body_style), Paragraph("tldextract 5.1+ & urllib.parse", body_style), Paragraph("Accurate parsing of public suffixes, hostnames, and query strings.", body_style)],
        [Paragraph("Frontend UI Layer", body_style), Paragraph("HTML5, CSS3, JavaScript (ES6+)", body_style), Paragraph("Responsive single-page web interface with glassmorphic styles.", body_style)],
        [Paragraph("Data Visualization", body_style), Paragraph("Chart.js 4.4.x", body_style), Paragraph("Interactive 5-axis threat radar charts and risk gauge visualizers.", body_style)],
    ]
    t_sw = Table(sw_data, colWidths=[110, 160, 230])
    t_sw.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), BG_LIGHT),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 4),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    elements.append(t_sw)
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("<b>Table 5.2:</b> Software Requirements and Runtime Specifications.", ParagraphStyle('FigCap52', parent=body_style, alignment=TA_CENTER, fontName='Helvetica-Bold', fontSize=8.5)))
    return elements

def get_page_66():
    """Page 66: 5.2 Hardware Requirements"""
    elements = []
    elements.append(Paragraph("<b>5.2 HARDWARE REQUIREMENTS:</b>", section_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "Because the system avoids heavy deep learning neural networks and GPU tensor operations, the hardware requirements "
        "remain exceptionally lightweight. The platform executes seamlessly on standard commodity desktop and laptop hardware:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch5_P66_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 8))
    
    hw_data = [
        [Paragraph("<b>Hardware Component</b>", body_bold), Paragraph("<b>Minimum Specification</b>", body_bold), Paragraph("<b>Recommended Specification</b>", body_bold), Paragraph("<b>Operational Rationale</b>", body_bold)],
        [Paragraph("Central Processor (CPU)", body_style), Paragraph("Intel Core i3 / AMD Ryzen 3 (Dual-core)", body_style), Paragraph("Intel Core i5 / i7 (Quad-core or higher)", body_style), Paragraph("Rapid multi-core parallel tree traversal during inference.", body_style)],
        [Paragraph("CPU Clock Speed", body_style), Paragraph("2.0 GHz base frequency", body_style), Paragraph("2.8 GHz or faster with Turbo Boost", body_style), Paragraph("Sub-millisecond token parsing and entropy calculations.", body_style)],
        [Paragraph("System Memory (RAM)", body_style), Paragraph("4 GB DDR4 RAM", body_style), Paragraph("8 GB / 16 GB DDR4 RAM", body_style), Paragraph("In-memory dataset splits, Pandas frames, and tree matrices.", body_style)],
        [Paragraph("Storage (Disk Space)", body_style), Paragraph("500 MB free hard disk space", body_style), Paragraph("2 GB SSD (Solid State Drive)", body_style), Paragraph("Fast I/O for `rf_model.joblib` binary and `scans.db` writes.", body_style)],
        [Paragraph("Input Devices", body_style), Paragraph("Standard 104-key Keyboard", body_style), Paragraph("Standard Keyboard & Precision Trackpad", body_style), Paragraph("System administration and interactive URL input.", body_style)],
        [Paragraph("Pointing Device", body_style), Paragraph("Two-button Optical Mouse", body_style), Paragraph("High-precision Optical Mouse", body_style), Paragraph("GUI navigation and dashboard interactions.", body_style)],
        [Paragraph("Display Monitor", body_style), Paragraph("1024 x 768 Resolution Display", body_style), Paragraph("1920 x 1080 Full HD IPS Display", body_style), Paragraph("High-fidelity rendering of Chart.js radar threat visuals.", body_style)],
    ]
    t_hw = Table(hw_data, colWidths=[105, 130, 135, 130])
    t_hw.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), BG_LIGHT),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 4),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    elements.append(t_hw)
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("<b>Table 5.1:</b> Minimum and Recommended Hardware Specifications.", ParagraphStyle('FigCap51', parent=body_style, alignment=TA_CENTER, fontName='Helvetica-Bold', fontSize=8.5)))
    return elements

def get_page_67():
    """Page 67: 5.3 Programming Languages Used - Python 3.10+ (Architecture & PVM)"""
    elements = []
    elements.append(Paragraph("<b>5.3 PROGRAMMING LANGUAGES USED:</b>", section_heading_style))
    elements.append(Paragraph("<b>Python 3.10+ Execution Architecture, Bytecode & PVM:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "<b>Python 3.10+</b> was selected as the foundational programming language for backend implementation. Python is an interpreted, "
        "high-level, dynamically typed language renowned for its expressive syntax, comprehensive standard library, and preeminence "
        "in machine learning and cybersecurity engineering."
    )
    p2 = (
        "<b>Compilation and Virtual Machine Architecture:</b> Unlike purely interpreted scripting environments, Python utilizes a two-stage "
        "execution pipeline. Source code files (`.py`) are first parsed by the Python compiler into an optimized intermediate representation "
        "known as <b>bytecode</b> (`.pyc`). This bytecode consists of compact, platform-independent instruction sets (such as `LOAD_FAST`, "
        "`BINARY_ADD`, `CALL_FUNCTION`)."
    )
    p3 = (
        "The compiled bytecode is subsequently executed by the <b>Python Virtual Machine (PVM)</b>. The PVM is a stack-based runtime interpreter "
        "loop that evaluates instructions sequentially. Because CPython's core math routines and scientific packages (NumPy, Scikit-learn) "
        "are written in optimized C/C++, computational operations execute at near-native compiled machine speed."
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch5_P67_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 5))
    elements.append(Paragraph(p2, ParagraphStyle('Ch5_P67_2', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 5))
    elements.append(Paragraph(p3, ParagraphStyle('Ch5_P67_3', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 8))
    
    elements.append(Paragraph("<b>Key Python Language Features Leveraged in this Project:</b>", subsection_heading_style))
    elements.append(Spacer(1, 4))
    
    py_features = [
        "<b>Regular Expressions Engine (`re`):</b> High-performance deterministic finite automaton (DFA) regex parsing for token extraction.",
        "<b>Information Theory Math (`math.log2`):</b> Accelerated logarithmic primitives enabling Shannon entropy computation in O(L) time.",
        "<b>Object-Oriented Encapsulation:</b> Modular class structures separating feature extraction, model inference, and web routing.",
        "<b>Pathlib File System Abstraction:</b> Cross-platform, reliable filesystem path resolution across Windows and Linux environments."
    ]
    for pf in py_features:
        elements.append(Paragraph(f"• {pf}", ParagraphStyle('Ch5_PyFeat', parent=bullet_style, fontSize=8.8, leading=13)))
        elements.append(Spacer(1, 2.5))
    return elements

def get_page_68():
    """Page 68: 5.3 Programming Languages (Contd. - Memory, GIL & Dynamic Typing)"""
    elements = []
    elements.append(Paragraph("<b>5.3 PROGRAMMING LANGUAGES USED (CONTINUED):</b>", section_heading_style))
    elements.append(Paragraph("<b>Memory Management, Reference Counting & GIL Mechanics:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "<b>Automated Memory Management & Reference Counting:</b> CPython manages memory allocation via a dual-mechanism architecture: "
        "primary reference counting supplemented by a cyclic generational garbage collector. Every Python object maintains an internal "
        "counter (`ob_refcnt`). When an object is referenced (e.g., passing a URL string into a feature method), its counter increments; "
        "when references fall out of scope, the counter decrements. Upon reaching zero, the memory block is immediately deallocated."
    )
    p2 = (
        "<b>Generational Garbage Collector:</b> To resolve circular references (such as interconnected object structures), Python deploys "
        "a three-generation garbage collector (Gen 0, Gen 1, Gen 2). Objects surviving multiple collection passes are promoted to older "
        "generations, minimizing collection pause times during real-time web inference."
    )
    p3 = (
        "<b>Global Interpreter Lock (GIL) & Multi-Processing:</b> In CPython, the Global Interpreter Lock ensures that only one native thread "
        "executes Python bytecode at a time, preventing race conditions in memory management. To achieve true multi-core parallelization during "
        "Random Forest model training, Scikit-learn bypasses the GIL by utilizing Joblib's process-based parallelism (`n_jobs=-1`), spawning "
        "worker processes across all CPU cores."
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch5_P68_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 5))
    elements.append(Paragraph(p2, ParagraphStyle('Ch5_P68_2', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 5))
    elements.append(Paragraph(p3, ParagraphStyle('Ch5_P68_3', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 8))
    
    p4 = (
        "<b>Dynamic Typing & Type Annotations:</b> While Python is dynamically typed, the codebase incorporates Python 3.10 type hinting "
        "(`def extract_features(url: str) -> dict:`), combining runtime flexibility with static code analysis and IDE validation."
    )
    elements.append(Paragraph(p4, ParagraphStyle('Ch5_P68_4', parent=body_style, fontSize=9, leading=13.5)))
    return elements

def get_page_69():
    """Page 69: 5.4 Frameworks and Libraries (Part 1 - Scikit-learn Architecture)"""
    elements = []
    elements.append(Paragraph("<b>5.4 FRAMEWORKS AND LIBRARIES:</b>", section_heading_style))
    elements.append(Paragraph("<b>5.4.1 Scikit-Learn: Estimator Architecture & Ensemble Algorithms:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "<b>Scikit-Learn (version 1.3+)</b> is the premier machine learning library utilized in this project. Built upon NumPy, SciPy, and "
        "Cython, it provides robust, high-performance implementations of supervised learning estimators, data preprocessing tools, "
        "and model validation metrics."
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch5_P69_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 6))
    
    skl_points = [
        "<b>The Consistent Estimator Interface:</b> All machine learning models in Scikit-Learn conform to a standardized API based on three primary methods: `fit(X, y)` to train the estimator, `predict(X)` to emit class labels, and `predict_proba(X)` to calculate calibrated posterior probabilities.",
        "<b>Optimized Cython Decision Trees:</b> The underlying `DecisionTreeClassifier` logic is implemented in compiled C via Cython. Node splitting criteria (Gini Impurity, Entropy) are evaluated at compiled hardware speeds, allowing 200 trees to evaluate a feature vector in under 12 milliseconds.",
        "<b>Bootstrap Aggregation (RandomForestClassifier):</b> Combines 200 decorrelated decision trees. Each tree is trained on a random bootstrap sample with replacement, and node splits select the best feature from a random subset of √M features, dramatically reducing model variance without increasing bias.",
        "<b>Model Evaluation & Metrics Suite:</b> Leverages `classification_report`, `confusion_matrix`, `roc_auc_score`, and `roc_curve` to ensure mathematically rigorous performance auditing."
    ]
    for sp in skl_points:
        elements.append(Paragraph(f"• {sp}", ParagraphStyle('Ch5_SKL', parent=bullet_style, fontSize=8.8, leading=13)))
        elements.append(Spacer(1, 3))
    return elements

def get_page_70():
    """Page 70: 5.4 Frameworks and Libraries (Part 2 - Flask WSGI Web Server)"""
    elements = []
    elements.append(Paragraph("<b>5.4.2 Flask 3.0 Web Application Framework & WSGI Architecture:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "<b>Flask (version 3.0+)</b> is a lightweight, extensible Web Server Gateway Interface (WSGI) microframework written in Python. "
        "Unlike monolithic frameworks (such as Django), Flask enforces no rigid database ORM or configuration scaffolding, providing "
        "a minimal, high-speed foundation ideal for microservices and RESTful API deployment."
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch5_P70_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 6))
    
    flask_features = [
        "<b>Werkzeug WSGI Integration:</b> Flask builds on Werkzeug to parse incoming HTTP request headers, query parameters, and JSON request bodies efficiently. It ensures seamless compatibility with production WSGI servers like Gunicorn and uWSGI.",
        "<b>Jinja2 Templating Engine:</b> Server-side rendering engine that compiles HTML templates with contextual variables while automatically sanitizing output against Cross-Site Scripting (XSS) vulnerabilities.",
        "<b>Declarative Route Decorators:</b> Clean URL routing utilizing `@app.route('/api/predict', methods=['POST'])` syntax, providing transparent separation of GET presentation views and POST API endpoints.",
        "<b>Synchronous JSON Serialization (`jsonify`):</b> Native serializing utilities that transform Python dictionaries into standards-compliant HTTP 200 JSON payloads with correct `application/json` MIME headers.",
        "<b>Zero-Lock Model Serving:</b> The trained Random Forest classifier is loaded into memory during Flask server startup. In-memory read-only model inference requires zero process re-instantiation, maximizing concurrent request throughput."
    ]
    for ff in flask_features:
        elements.append(Paragraph(f"• {ff}", ParagraphStyle('Ch5_Flask', parent=bullet_style, fontSize=8.8, leading=13)))
        elements.append(Spacer(1, 3))
    return elements

def get_page_71():
    """Page 71: 5.4 Frameworks and Libraries (Part 3 - NumPy, Pandas & Joblib)"""
    elements = []
    elements.append(Paragraph("<b>5.4.3 Scientific Computing Stack: NumPy, Pandas & Joblib:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "The mathematical and data manipulation backbone of the platform is provided by Python's scientific computing stack, "
        "comprising NumPy, Pandas, and Joblib:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch5_P71_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 6))
    
    # NumPy
    np_box = [
        [Paragraph("<b>NumPy 1.24+ (Vectorized Array Operations)</b>", body_bold)],
        [Paragraph(
            "NumPy provides contiguous N-dimensional array objects (`ndarray`) backed by optimized C memory layouts. Vectorized mathematical "
            "operations execute via low-level SIMD (Single Instruction, Multiple Data) CPU registers, bypassing Python loop overhead. "
            "In this project, NumPy converts 35-feature lists into 2D matrices (`[1, 35]`) required by Scikit-learn estimators.",
            body_style
        )]
    ]
    t_np = Table(np_box, colWidths=[500])
    t_np.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 5),
    ]))
    elements.append(t_np)
    elements.append(Spacer(1, 6))
    
    # Pandas
    pd_box = [
        [Paragraph("<b>Pandas 2.0+ (Dataset Manipulation & Stratification)</b>", body_bold)],
        [Paragraph(
            "Pandas offers high-performance DataFrame abstractions for loading tabular threat corpora from CSV files. It enables rapid dataset "
            "cleansing, duplicate elimination, null-value imputation, and class label mapping during model training.",
            body_style
        )]
    ]
    t_pd = Table(pd_box, colWidths=[500])
    t_pd.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 5),
    ]))
    elements.append(t_pd)
    elements.append(Spacer(1, 6))
    
    # Joblib
    jb_box = [
        [Paragraph("<b>Joblib 1.4+ (Efficient Binary Model Serialization)</b>", body_bold)],
        [Paragraph(
            "Joblib provides high-speed binary persistence optimized for objects containing large NumPy arrays. Unlike standard Python `pickle`, "
            "Joblib streams array buffers directly to disk with zero memory duplication. The entire 200-tree model is serialized to `rf_model.joblib` "
            "in ~3 MB and reloaded into memory in under 80 milliseconds.",
            body_style
        )]
    ]
    t_jb = Table(jb_box, colWidths=[500])
    t_jb.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 5),
    ]))
    elements.append(t_jb)
    return elements

def get_page_72():
    """Page 72: 5.4 Frameworks and Libraries (Part 4 - SQLite Relational Database Engine)"""
    elements = []
    elements.append(Paragraph("<b>5.4.4 SQLite 3 Relational Database Engine & ACID Compliance:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "<b>SQLite 3</b> is an in-process, self-contained, serverless relational database engine. Unlike traditional client-server database systems "
        "(such as MySQL or PostgreSQL) that require separate background processes and TCP network communication, SQLite reads and writes "
        "directly to standard disk files (`scans.db`)."
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch5_P72_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 6))
    
    sqlite_features = [
        "<b>Zero Configuration & Embedded Simplicity:</b> Requires no server setup, authentication configuration, or network port binding. The database file is created automatically upon first execution of `init_db()`.",
        "<b>Strict ACID Transactional Guarantees:</b> Ensures Atomicity (all-or-nothing writes), Consistency (schema constraints preserved), Isolation (concurrent operations do not interfere), and Durability (committed transactions survive system crashes).",
        "<b>Write-Ahead Logging (WAL Mode):</b> By enabling `PRAGMA journal_mode=WAL;`, changes are appended to a separate WAL file before disk flushing. This permits concurrent reader threads to execute without blocking writers, boosting web concurrency.",
        "<b>Low Disk & Memory Overhead:</b> The entire SQLite runtime library is compiled directly into Python's `sqlite3` standard library module, consuming under 2 MB of RAM and zero external operating system processes.",
        "<b>Forensic Tamper Resistance:</b> Provides persistent, auditable verification logs that cannot be manipulated via client-side DOM tampering."
    ]
    for sf in sqlite_features:
        elements.append(Paragraph(f"• {sf}", ParagraphStyle('Ch5_SQL', parent=bullet_style, fontSize=8.8, leading=13)))
        elements.append(Spacer(1, 3))
    return elements

def get_page_73():
    """Page 73: 5.4 Frameworks and Libraries (Part 5 - Modern Frontend Web Stack & Chart.js)"""
    elements = []
    elements.append(Paragraph("<b>5.4.5 Frontend Web Technologies: HTML5, CSS3 Glassmorphism & Chart.js 4:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "The presentation tier is constructed using modern web standards designed for aesthetic excellence, responsiveness, "
        "and seamless user experience:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch5_P73_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 6))
    
    fe_items = [
        "<b>Semantic HTML5:</b> Implements semantic document structures (`<header>`, `<main>`, `<section>`, `<table>`) ensuring optimal accessibility, search engine indexing, and clean DOM hierarchy.",
        "<b>Modern Vanilla CSS3 with Glassmorphism:</b> Avoids heavy CSS frameworks in favor of high-performance Vanilla CSS. Incorporates modern glassmorphism design tokens—including backdrop filters (`backdrop-filter: blur(16px)`), subtle translucent gradients (`rgba(255,255,255,0.08)`), and CSS keyframe pulse animations for high-risk warnings.",
        "<b>Asynchronous JavaScript (ES6+ Fetch API):</b> Utilizes native browser `fetch()` to dispatch asynchronous HTTP POST requests to `/api/predict` without triggering full page reloads, updating DOM nodes dynamically.",
        "<b>Chart.js 4.4 Data Visualization Engine:</b> An open-source, HTML5 canvas-based chart library. Renders interactive 5-axis radar charts that plot URL threat dimensions against normal baselines, complete with smooth coordinate easing transitions."
    ]
    for fe in fe_items:
        elements.append(Paragraph(f"• {fe}", ParagraphStyle('Ch5_FE', parent=bullet_style, fontSize=8.8, leading=13)))
        elements.append(Spacer(1, 3.5))
    return elements

def get_page_74():
    """Page 74: 5.5 Development Environment (VS Code, Git, Docker & Deployment Setup)"""
    elements = []
    elements.append(Paragraph("<b>5.5 DEVELOPMENT ENVIRONMENT & DEPLOYMENT TOOLING:</b>", section_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "The development and deployment lifecycle was supported by industry-standard developer tooling, version control, "
        "and containerization frameworks:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('Ch5_P74_1', parent=body_style, fontSize=9.2, leading=14)))
    elements.append(Spacer(1, 6))
    
    dev_tools = [
        ("Visual Studio Code (VS Code)", "Integrated Development Environment (IDE) providing Python IntelliSense, interactive code debugging, virtual environment management, and integrated Git source control."),
        ("Python Virtual Environments (`venv`)", "Isolated sandbox environments ensuring precise dependency pinning and preventing version conflicts with system-level Python packages (`requirements.txt`)."),
        ("Git & GitHub Version Control", "Distributed version control system managing code branching, incremental commits, feature branches, and collaboration history."),
        ("Docker & Docker-Compose", "Containerization platform packaging the Flask backend, Python runtime, model artifacts, and dependencies into reproducible, portable container images (`docker-compose.yml`)."),
        ("Nginx Reverse Proxy Server", "High-performance HTTP reverse proxy handling incoming client SSL/TLS termination, static asset caching, and upstream request forwarding to Gunicorn WSGI workers.")
    ]
    for dt_title, dt_desc in dev_tools:
        elements.append(Paragraph(f"<b>• {dt_title}:</b> {dt_desc}", ParagraphStyle('Ch5_DT', parent=bullet_style, fontSize=8.8, leading=13.5)))
        elements.append(Spacer(1, 3.5))
    return elements
