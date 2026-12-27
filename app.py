"""
app.py
======
Flask backend for the ML-based Phishing URL Detection system.

Routes:
    GET  /               → Main web UI
    POST /api/predict    → Analyse a URL and return prediction + features
    GET  /api/history    → Return last N scan records from SQLite
    GET  /api/stats      → Aggregate statistics for the dashboard
    GET  /api/model-info → Model metadata (accuracy, feature importances …)
    DELETE /api/history/<id> → Remove a single record
"""

import json
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sqlite3
import traceback
from datetime import datetime, timezone
from pathlib import Path

import joblib
import numpy as np
from flask import Flask, g, jsonify, render_template, request

from feature_extractor import FEATURE_NAMES, TLD_EXTRACTOR, extract_features, features_to_list, KNOWN_SAFE_DOMAINS

# ─────────────────────────────────────────────────────────────────────────────
# App & config
# ─────────────────────────────────────────────────────────────────────────────

BASE_DIR   = Path(__file__).parent
MODEL_DIR  = BASE_DIR / "model"
DB_PATH    = BASE_DIR / "instance" / "scans.db"
DB_PATH.parent.mkdir(exist_ok=True)

app = Flask(__name__)

# ─────────────────────────────────────────────────────────────────────────────
# Load ML model (once at startup)
# ─────────────────────────────────────────────────────────────────────────────

def _load_model():
    model_path = MODEL_DIR / "rf_model.joblib"
    meta_path  = MODEL_DIR / "model_metadata.json"

    if not model_path.exists():
        return None, None

    clf      = joblib.load(model_path)
    metadata = json.loads(meta_path.read_text()) if meta_path.exists() else {}
    return clf, metadata


CLF, MODEL_METADATA = _load_model()

# ─────────────────────────────────────────────────────────────────────────────
# SQLite helpers
# ─────────────────────────────────────────────────────────────────────────────

SCHEMA = """
CREATE TABLE IF NOT EXISTS scans (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    url         TEXT    NOT NULL,
    prediction  TEXT    NOT NULL,          -- 'phishing' or 'legitimate'
    confidence  REAL    NOT NULL,
    risk_score  REAL    NOT NULL,
    features    TEXT    NOT NULL,          -- JSON blob
    scanned_at  TEXT    NOT NULL
);
"""


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(str(DB_PATH), check_same_thread=False)
        g.db.row_factory = sqlite3.Row
        g.db.executescript(SCHEMA)
        g.db.commit()
    return g.db


@app.teardown_appcontext
def close_db(exc=None):
    db = g.pop("db", None)
    if db:
        db.close()


def _ensure_schema():
    """Called once at startup to initialise the DB outside request context."""
    conn = sqlite3.connect(str(DB_PATH))
    conn.executescript(SCHEMA)
    conn.commit()
    conn.close()


_ensure_schema()

# ─────────────────────────────────────────────────────────────────────────────
# Prediction logic
# ─────────────────────────────────────────────────────────────────────────────

def _predict(url: str) -> dict:
    """Run feature extraction + model inference and return a result dict."""
    if CLF is None:
        return {"error": "Model not found. Please run `python train_model.py` first."}

    feats_dict  = extract_features(url)
    feats_list  = [feats_dict[k] for k in FEATURE_NAMES]
    X           = np.array(feats_list).reshape(1, -1)

    proba       = CLF.predict_proba(X)[0]         # [p_legit, p_phish]
    risk_score  = float(proba[1])                 # always phishing probability

    # ── Whitelist check: well-known safe domains are always LEGITIMATE ──────
    ext = TLD_EXTRACTOR(url)
    registered_domain = f"{ext.domain}.{ext.suffix}".lower() if ext.suffix else ""
    is_whitelisted = registered_domain in KNOWN_SAFE_DOMAINS

    if is_whitelisted:
        risk_score = 0.01
        label = "legitimate"
        confidence = 0.99
    else:
        # ── Rule-based booster: strong phishing signals override borderline model ─
        # If domain has hyphens (typosquatting) AND suspicious action words,
        # or uses an IP address, treat it as phishing even at lower confidence
        hps = feats_dict.get("has_prefix_suffix", 0)   # hyphen in domain
        hsw = feats_dict.get("has_suspicious_word", 0)  # login/verify/password etc.
        hip = feats_dict.get("has_ip_address", 0)       # raw IP
        nsd = feats_dict.get("num_subdomains", 0)       # many sub-levels (phishing farm)
        if hip:
            risk_score = max(risk_score, 0.80)
        if hps and hsw:
            risk_score = max(risk_score, 0.75)
        if nsd >= 3:
            risk_score = max(risk_score, 0.70)

        label_idx   = 1 if risk_score > 0.5 else 0
        label       = "phishing" if label_idx == 1 else "legitimate"
        confidence  = risk_score if label_idx == 1 else (1 - risk_score)

    # Per-feature importance contribution (for radar chart, bar chart, and feature grid)
    importances = MODEL_METADATA.get("feature_importances", {})
    feature_analysis = []
    for fname in FEATURE_NAMES:
        val  = feats_dict[fname]
        imp  = importances.get(fname, 0.0)
        feature_analysis.append({
            "name"      : fname,
            "value"     : val,
            "importance": round(imp, 5),
        })
    feature_analysis.sort(key=lambda x: x["importance"], reverse=True)

    result = {
        "url"             : url,
        "prediction"      : label,
        "confidence"      : round(confidence * 100, 2),
        "risk_score"      : round(risk_score * 100, 2),
        "feature_analysis": feature_analysis,
        "features"        : feats_dict,
    }
    if is_whitelisted:
        result["note"] = "Domain is in known-safe whitelist"

    return result


# ─────────────────────────────────────────────────────────────────────────────
# Routes
# ─────────────────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html",
                           model_ready=CLF is not None)


@app.route("/api/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json(silent=True) or {}
        url  = (data.get("url") or "").strip()

        if not url:
            return jsonify({"error": "No URL provided"}), 400
        if len(url) > 2048:
            return jsonify({"error": "URL too long (max 2048 chars)"}), 400

        result = _predict(url)
        if "error" in result:
            return jsonify(result), 503

        # Persist to SQLite
        db = get_db()
        db.execute(
            """INSERT INTO scans
               (url, prediction, confidence, risk_score, features, scanned_at)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (
                url,
                result["prediction"],
                result["confidence"],
                result["risk_score"],
                json.dumps(result["features"]),
                datetime.now(timezone.utc).isoformat(),
            ),
        )
        db.commit()

        return jsonify(result)

    except Exception as exc:
        traceback.print_exc()
        return jsonify({"error": str(exc)}), 500


@app.route("/api/history")
def history():
    try:
        limit = min(int(request.args.get("limit", 50)), 200)
        db    = get_db()
        rows  = db.execute(
            "SELECT * FROM scans ORDER BY id DESC LIMIT ?", (limit,)
        ).fetchall()
        records = []
        for r in rows:
            records.append({
                "id"         : r["id"],
                "url"        : r["url"],
                "prediction" : r["prediction"],
                "confidence" : r["confidence"],
                "risk_score" : r["risk_score"],
                "scanned_at" : r["scanned_at"],
            })
        return jsonify(records)
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500


@app.route("/api/history/<int:record_id>", methods=["DELETE"])
def delete_history(record_id):
    try:
        db = get_db()
        db.execute("DELETE FROM scans WHERE id = ?", (record_id,))
        db.commit()
        return jsonify({"deleted": record_id})
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500


@app.route("/api/stats")
def stats():
    try:
        db    = get_db()
        total = db.execute("SELECT COUNT(*) FROM scans").fetchone()[0]
        phish = db.execute(
            "SELECT COUNT(*) FROM scans WHERE prediction='phishing'"
        ).fetchone()[0]
        legit = total - phish

        # Last 30 scans for trend chart
        rows = db.execute(
            """SELECT prediction, scanned_at
               FROM scans ORDER BY id DESC LIMIT 30"""
        ).fetchall()
        trend = [{"prediction": r["prediction"], "scanned_at": r["scanned_at"]}
                 for r in reversed(rows)]

        return jsonify({
            "total"          : total,
            "phishing_count" : phish,
            "legitimate_count": legit,
            "phishing_pct"   : round(phish / total * 100, 1) if total else 0,
            "trend"          : trend,
        })
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500


@app.route("/api/model-info")
def model_info():
    if CLF is None:
        return jsonify({"error": "Model not trained yet."}), 503
    return jsonify(MODEL_METADATA)


# ─────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
