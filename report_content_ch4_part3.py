"""
report_content_ch4_part3.py
===========================
Pages 45 to 53:
Chapter 4: Language Specifications (Part 3)
Page 45: WSGI Specification and Werkzeug Request/Response Pipeline
Page 46: Flask Routing, HTTP Request Lifecycle, and View Handlers
Page 47: RESTful API Design: Endpoints, JSON Serialization, and Status Codes
Page 48: SQLite Database Engine: Architecture and In-Process Relational Storage
Page 49: SQLite B-Tree Indexing, Page Cache, and ACID Transaction Management
Page 50: Frontend Architecture: Semantic HTML5 and Responsive UI Layout
Page 51: Vanilla CSS3: Styling, Color Variables, Flexbox, and CSS Grid
Page 52: Modern JavaScript (ES6+): Asynchronous Fetch API and DOM Manipulation
Page 53: Chart.js 4 Data Visualization: Canvas API, Radar Charts, and Metrics
"""

from reportlab.platypus import Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from report_styles import (
    ParagraphStyle,
    chapter_title_style, section_heading_style, subsection_heading_style,
    body_style, body_bold, bullet_style, code_style, PRIMARY_COLOR, ACCENT_COLOR, BORDER_COLOR, BG_LIGHT
)

def get_page_45():
    """Page 45: WSGI Specification and Werkzeug Pipeline"""
    elements = []
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("<b>The WSGI Specification and Werkzeug Request Pipeline:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "The <b>Web Server Gateway Interface (WSGI)</b> is Python's standard specification (PEP 3333) governing communication between "
        "traditional web servers (such as Apache, Nginx, or IIS) and Python-based web applications. Prior to the adoption of WSGI, Python "
        "web scripts were coupled to proprietary web server modules (like mod_python) or slow CGI execution models. WSGI defines a clean, "
        "standardized interface where the server invokes a callable application object passing an environment dictionary (`environ`) and a callback function."
    )
    p2 = (
        "Flask relies on <b>Werkzeug</b> as its underlying WSGI utility library. Werkzeug encapsulates low-level socket streams, parses HTTP headers, "
        "handles URL routing rules, and translates raw request environments into high-level Python request objects. When an HTTP POST arrives at `/api/predict`, "
        "Werkzeug decodes the body, validates the content type, and dispatches execution to the corresponding Flask controller function."
    )
    elements.append(Paragraph(p1, ParagraphStyle('WSGI1', parent=body_style, fontSize=9.5, leading=15)))
    elements.append(Spacer(1, 6))
    elements.append(Paragraph(p2, ParagraphStyle('WSGI2', parent=body_style, fontSize=9.5, leading=15)))
    elements.append(Spacer(1, 10))
    
    pipeline_data = [
        [Paragraph("<b>[ Client Browser ]</b> ──( HTTP Request )──> <b>[ Web Server / Nginx ]</b> ──( WSGI Callable )──> <b>[ Werkzeug Pipeline ]</b> ──( Dispatch )──> <b>[ Flask Controller ]</b>", ParagraphStyle('PipeDia', parent=code_style, fontSize=8))]
    ]
    t = Table(pipeline_data, colWidths=[500])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
        ('BOX', (0,0), (-1,-1), 1, ACCENT_COLOR),
        ('PADDING', (0,0), (-1,-1), 8),
    ]))
    elements.append(t)
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("This architecture guarantees high modularity, allowing our fraud detection service to run standalone during development and scale horizontally behind production gateways.", body_style))
    return elements

def get_page_46():
    """Page 46: Flask Routing, HTTP Request Lifecycle, and View Handlers"""
    elements = []
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("<b>Flask Routing, Context Lifecycles, and View Handlers:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "In Flask, incoming web requests are mapped to Python functions via declarative decorators: `@app.route(rule, methods)`. "
        "The framework maintains two thread-isolated context stacks throughout the request processing lifecycle:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('Route1', parent=body_style, fontSize=9.5, leading=15)))
    elements.append(Spacer(1, 8))
    
    contexts = [
        "<b>Application Context (`flask.g` & `current_app`):</b> Encapsulates application-level configuration, initialized extensions, and database connection instances tied to the lifetime of the active request thread. In our system, `get_db()` utilizes `flask.g.db` to ensure that a single SQLite connection is created per request and safely committed.",
        "<b>Request Context (`flask.request`):</b> Exposes all HTTP metadata pertaining to the incoming transaction—including request headers, query arguments (`request.args`), parsed JSON bodies (`request.get_json()`), and client remote IP addresses.",
        "<b>Teardown Handlers (`@app.teardown_appcontext`):</b> Registered cleanup routines that execute automatically when a request completes, even if an unexpected exception occurs. This guarantees that SQLite database handles are reliably closed (`close_db()`), preventing connection leaks and file-lock contention."
    ]
    for c in contexts:
        elements.append(Paragraph(f"• {c}", ParagraphStyle('CtxP', parent=bullet_style, fontSize=9, leading=14)))
        elements.append(Spacer(1, 4))
        
    p2 = (
        "View handlers encapsulate business logic, orchestrating feature extraction, model inference, and database persistence before serializing results."
    )
    elements.append(Spacer(1, 6))
    elements.append(Paragraph(p2, ParagraphStyle('Route2', parent=body_style, fontSize=9.5, leading=15)))
    return elements

def get_page_47():
    """Page 47: RESTful API Principles & JSON Communication"""
    elements = []
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("<b>RESTful API Architecture and JSON Communication:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "Representational State Transfer (REST) is a software architectural style that defines a set of constraints for creating stateless, "
        "interoperable web services. In this project, the Flask application exposes a clean RESTful interface that communicates exclusively "
        "using JavaScript Object Notation (JSON) payloads, adhering to core REST principles:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('REST1', parent=body_style, fontSize=9.5, leading=15)))
    elements.append(Spacer(1, 8))
    
    api_table = [
        [Paragraph("<b>HTTP Verb</b>", body_bold), Paragraph("<b>Endpoint Route</b>", body_bold), Paragraph("<b>Purpose & Security Functionality</b>", body_bold), Paragraph("<b>Status Code</b>", body_bold)],
        [Paragraph("`POST`", code_style), Paragraph("`/api/predict`", code_style), Paragraph("Receives target URL in JSON body; executes feature extraction and model inference; commits record to DB.", body_style), Paragraph("200 OK / 400 Bad", body_style)],
        [Paragraph("`GET`", code_style), Paragraph("`/api/history`", code_style), Paragraph("Retrieves latest $N$ verification scan logs ordered by timestamp descending for user dashboard.", body_style), Paragraph("200 OK", body_style)],
        [Paragraph("`GET`", code_style), Paragraph("`/api/stats`", code_style), Paragraph("Computes aggregate statistics: total scans, confirmed phishing count, legitimate traffic percentages.", body_style), Paragraph("200 OK", body_style)],
        [Paragraph("`GET`", code_style), Paragraph("`/api/model-info`", code_style), Paragraph("Exposes model metadata: accuracy, ROC-AUC score, cross-validation metrics, and feature importances.", body_style), Paragraph("200 OK", body_style)],
        [Paragraph("`DELETE`", code_style), Paragraph("`/api/history/<id>`", code_style), Paragraph("Removes an individual scan record from SQLite database by unique ID (admin role).", body_style), Paragraph("200 OK / 404", body_style)],
    ]
    t = Table(api_table, colWidths=[65, 125, 220, 95])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), BG_LIGHT),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('PADDING', (0,0), (-1,-1), 5),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    elements.append(t)
    return elements

def get_page_48():
    """Page 48: SQLite Database Engine Architecture"""
    elements = []
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("<b>The SQLite Database Engine Architecture:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "Unlike enterprise relational database management systems (such as Oracle, Microsoft SQL Server, or MySQL) that operate as standalone, "
        "multi-process server daemons communicating via TCP/IP sockets, <b>SQLite</b> is an in-process, serverless library that implements a self-contained, "
        "zero-configuration SQL database engine. The entire database—including table schemas, indices, and data rows—resides inside a single, cross-platform disk file (`scans.db`)."
    )
    p2 = (
        "The architecture of SQLite consists of several modular internal subsystems that execute within the application's address space:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('SQL1', parent=body_style, fontSize=9.5, leading=15)))
    elements.append(Spacer(1, 6))
    elements.append(Paragraph(p2, ParagraphStyle('SQL2', parent=body_style, fontSize=9.5, leading=15)))
    elements.append(Spacer(1, 8))
    
    subsystems = [
        "<b>SQL Compiler:</b> Parses SQL text statements into an Abstract Syntax Tree (AST), performs semantic code analysis, and compiles statements into internal Virtual Database Engine (VDBE) opcodes.",
        "<b>Virtual Database Engine (VDBE):</b> A register-based virtual machine that executes compiled SQL opcodes. It carries out record filtering, sorting, aggregations, and data retrieval.",
        "<b>B-Tree Subsystem:</b> Organizes database tables and indices into balanced B-Trees and B*-Trees, enabling $O(\\log N)$ record search and insertion times.",
        "<b>Page Cache & OS Interface:</b> Caches fixed-size disk pages in memory and manages atomic file I/O operations across operating systems."
    ]
    for s in subsystems:
        elements.append(Paragraph(f"• {s}", ParagraphStyle('SQLSub', parent=bullet_style, fontSize=9, leading=14)))
        elements.append(Spacer(1, 4))
    return elements

def get_page_49():
    """Page 49: SQLite B-Tree Indexing and ACID Transaction Management"""
    elements = []
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("<b>B-Tree Organization and ACID Transaction Integrity:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "Data persistence in cyber-fraud detection requires absolute reliability. Incomplete writes or corrupted logs could compromise audit "
        "integrity. SQLite ensures data reliability by strictly adhering to the <b>ACID</b> transaction principles:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('ACID1', parent=body_style, fontSize=9.5, leading=15)))
    elements.append(Spacer(1, 8))
    
    acid_points = [
        "<b>Atomicity:</b> Guaranteed via rollback journals or Write-Ahead Logging (WAL). A scan insertion transaction is entirely written and committed, or completely rolled back if an unexpected error or power disruption occurs. Partial records never corrupt the database.",
        "<b>Consistency:</b> The database schema enforces table constraints (`PRIMARY KEY AUTOINCREMENT`, `NOT NULL`). Transactions transition the database from one valid relational state to another.",
        "<b>Isolation:</b> SQLite manages file locks to provide serialized and read-committed isolation levels, allowing concurrent web threads to read scan logs while write operations occur safely.",
        "<b>Durability:</b> Once a commit transaction completes, changes are flushed to non-volatile disk storage, ensuring scan history remains intact across system restarts."
    ]
    for ap in acid_points:
        elements.append(Paragraph(f"▪ {ap}", ParagraphStyle('ACIDPt', parent=bullet_style, fontSize=9, leading=14)))
        elements.append(Spacer(1, 5))
        
    p2 = (
        "In our application, table `scans` stores the unique integer ID, verified URL, binary prediction, confidence percentage, risk score, "
        "extracted features JSON string, and UTC timestamp, creating a persistent, searchable audit repository."
    )
    elements.append(Spacer(1, 6))
    elements.append(Paragraph(p2, ParagraphStyle('ACID2', parent=body_style, fontSize=9.5, leading=15)))
    return elements

def get_page_50():
    """Page 50: Frontend Architecture: Semantic HTML5 and Responsive UI"""
    elements = []
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("<b>Frontend Architecture: Semantic HTML5 and User Experience:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "The presentation tier represents the direct point of contact between human users and the machine learning detection engine. "
        "The interface is implemented as a modern Single-Page Application (SPA) leveraging standard, semantic <b>HTML5</b> markup. "
        "Semantic structure enhances accessibility, maintainability, and client rendering efficiency:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('HTML1', parent=body_style, fontSize=9.5, leading=15)))
    elements.append(Spacer(1, 8))
    
    elements_list = [
        "<b>`<header>` & Navigation Bar:</b> Houses the brand logo, platform identity ('PhishGuard AI'), and quick-navigation links that smoothly scroll users to the live scanner, model evaluation metrics, and verification audit history.",
        "<b>`<main>` Section & Interactive Form:</b> Features a centered, responsive input container containing an accessible text input field (`<input type='text'>`), a dynamic clear button, and an action button (`<button id='scan-btn'>`) configured with clear ARIA labels.",
        "<b>Sample URL Quick-Chips:</b> Provides one-click example chips (e.g., 'PayPal Phish', 'Google Safe', 'Apple ID Smish') that populate the input field instantly, allowing users to test model behaviors without manual typing.",
        "<b>Results Container (`<div id='result-card'>`):</b> An initially hidden presentation card that dynamically unhides upon receiving API responses, structuring the classification banner, risk score meter, and diagnostic badges."
    ]
    for el in elements_list:
        elements.append(Paragraph(f"• {el}", ParagraphStyle('HTMLEl', parent=bullet_style, fontSize=9, leading=14)))
        elements.append(Spacer(1, 4))
    return elements

def get_page_51():
    """Page 51: Vanilla CSS3: Styling, Color Variables, Flexbox, and CSS Grid"""
    elements = []
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("<b>Vanilla CSS3 Design System & Responsive Layout Engineering:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "To achieve a visually polished, professional user experience without the bloat of third-party CSS frameworks, the application "
        "employs a tailored <b>Vanilla CSS3</b> design system. The styling leverages modern CSS specifications:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('CSS1', parent=body_style, fontSize=9.5, leading=15)))
    elements.append(Spacer(1, 8))
    
    features = [
        "<b>CSS Custom Properties (Variables):</b> Defines a centralized color palette (`--primary: #0f172a`, `--accent: #3b82f6`, `--danger: #ef4444`, `--success: #10b981`, `--bg: #0b0f19`) enabling consistent theme application and dark-mode styling.",
        "<b>CSS Flexbox & CSS Grid:</b> Coordinates responsive multi-column layouts across desktop, tablet, and mobile viewport widths. The dashboard automatically reorganizes from a two-column side-by-side layout on desktop into a stacked single-column flow on mobile screens.",
        "<b>Glassmorphism & Micro-Interactions:</b> Employs subtle backdrop filters (`backdrop-filter: blur(12px)`), semi-transparent border strokes, and smooth cubic-bezier transitions (`transition: all 0.25s ease`) on buttons and cards to deliver a modern, interactive aesthetic.",
        "<b>Color-Coded Status Tokens:</b> Fraudulent links trigger vibrant danger tokens with glowing crimson accents, whereas legitimate URLs present calm emerald indicators, providing immediate cognitive clarity to users."
    ]
    for f in features:
        elements.append(Paragraph(f"▪ {f}", ParagraphStyle('CSSF', parent=bullet_style, fontSize=9, leading=14)))
        elements.append(Spacer(1, 4))
    return elements

def get_page_52():
    """Page 52: Modern JavaScript (ES6+): Asynchronous Fetch API & DOM"""
    elements = []
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("<b>Modern JavaScript (ES6+) and Asynchronous Event Handling:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "The client-side interactivity is powered by Vanilla <b>JavaScript (ECMAScript 2020+)</b>. Rather than relying on legacy synchronous "
        "form submissions that trigger disruptive full-page browser reloads, the interface executes asynchronous, non-blocking network calls "
        "via the native `fetch()` API:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('JS1', parent=body_style, fontSize=9.5, leading=15)))
    elements.append(Spacer(1, 8))
    
    js_points = [
        "<b>Event-Driven Form Submission:</b> An event listener attached to the submission form intercepts submit events (`e.preventDefault()`), validates the URL string syntax, activates loading animations, and dispatches an asynchronous HTTP POST request with a JSON payload.",
        "<b>`async / await` Syntax & Error Handling:</b> Network requests are structured with modern `async/await` syntax wrapped in robust `try...catch` blocks to gracefully catch and handle HTTP 400 errors, network timeouts, or server offline states.",
        "<b>Dynamic DOM Mutation:</b> Upon receiving the classification payload, JavaScript dynamically modifies DOM elements: injecting verdict text, applying contextual CSS classes (`.phishing-badge` or `.safe-badge`), setting the risk meter width, and generating interactive badge pills for each flagged feature.",
        "<b>Asynchronous History Refresh:</b> Dispatches background GET requests to `/api/history` and `/api/stats` to update audit tables and dashboard metric counters without interrupting user interaction."
    ]
    for pt in js_points:
        elements.append(Paragraph(f"• {pt}", ParagraphStyle('JSPt', parent=bullet_style, fontSize=9, leading=14)))
        elements.append(Spacer(1, 4))
    return elements

def get_page_53():
    """Page 53: Chart.js 4 Data Visualization Engine"""
    elements = []
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("<b>Chart.js 4 Data Visualization Engine:</b>", subsection_heading_style))
    elements.append(Spacer(1, 6))
    
    p1 = (
        "<b>Chart.js 4</b> is a high-performance open-source JavaScript library that renders responsive, hardware-accelerated charts "
        "utilizing the HTML5 `<canvas>` element. In our fraud detection dashboard, Chart.js bridges the gap between raw statistical feature arrays "
        "and human visual cognition:"
    )
    elements.append(Paragraph(p1, ParagraphStyle('Chart1', parent=body_style, fontSize=9.5, leading=15)))
    elements.append(Spacer(1, 8))
    
    chart_points = [
        "<b>Multidimensional Radar Threat Visualization:</b> Renders an interactive 6-axis radar polygon comparing the suspect URL's metrics against a standardized baseline of legitimate web links across: (1) Overall Length, (2) Hostname Entropy, (3) Delimiter Density, (4) Subdomain Depth, (5) Token Complexity, and (6) Brand Mimicry Risk.",
        "<b>Dynamic Dataset Updating:</b> When a new URL is evaluated, JavaScript updates the chart's `data.datasets[0].data` array and invokes `chart.update()`. Chart.js smoothly animates the polygon transitions, visually highlighting anomalous dimensional spikes.",
        "<b>Hardware-Accelerated Rendering:</b> Utilizing HTML5 Canvas rasterization rather than SVG DOM nodes ensures that animations render at a steady 60 frames per second with minimal CPU and memory consumption.",
        "<b>Model Feature Importance Bar Graph:</b> Renders a horizontal bar chart visualizing the relative Gini importance weights of the top predictive features, allowing security auditors to inspect the decision factors driving model predictions."
    ]
    for cp in chart_points:
        elements.append(Paragraph(f"▪ {cp}", ParagraphStyle('ChartP', parent=bullet_style, fontSize=9, leading=14)))
        elements.append(Spacer(1, 4))
    return elements
