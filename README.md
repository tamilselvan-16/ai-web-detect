# PhishGuard AI — ML-Based Phishing URL Detector

A full-stack Machine Learning web application that detects phishing URLs in real-time using a **Random Forest classifier** trained on 37 hand-crafted URL features.

---

## 🏗️ Project Architecture

```
User → Web Interface → URL Feature Extraction → Random Forest → Prediction
                                                                      ↓
                                                              SQLite History
```

## 🛠️ Tech Stack

| Layer        | Technology                     |
|--------------|-------------------------------|
| Language     | Python 3.10+                  |
| ML Algorithm | Random Forest (Scikit-learn)  |
| Data         | Pandas + NumPy                |
| Backend      | Flask 3.x                     |
| Database     | SQLite (via Flask + sqlite3)  |
| Frontend     | HTML5 + CSS3 + JavaScript     |
| Charts       | Chart.js 4                    |
| Model saving | Joblib                        |
| URL parsing  | tldextract                    |

---

## 🚀 Quick Start

### 1. Install dependencies
```bash
python -m pip install -r requirements.txt
```

### 2. Train the model  *(~30 seconds)*
```bash
python train_model.py
```
This generates `model/rf_model.joblib` and `model/model_metadata.json`.

### 3. Start the Flask server
```bash
python app.py
```

### 4. Open browser
Visit **http://localhost:5000**

---

## 📁 File Structure

```
project/
├── app.py                 # Flask backend + REST API
├── feature_extractor.py   # URL → 37-feature vector
├── train_model.py         # Dataset generation + RF training
├── requirements.txt
├── README.md
├── model/
│   ├── rf_model.joblib        # Trained classifier
│   ├── scaler.joblib          # StandardScaler
│   ├── feature_names.json     # Ordered feature list
│   └── model_metadata.json    # Accuracy, AUC, importances
├── instance/
│   └── scans.db               # SQLite scan history
└── templates/
    └── index.html             # Single-page frontend
```

---

## 🔍 The 37 Extracted Features

| Category      | Features                                                                 |
|---------------|--------------------------------------------------------------------------|
| **Length**    | url_length, hostname_length, path_length, query_length                  |
| **Counts**    | num_dots, num_hyphens, num_slashes, num_at_signs, num_digits, num_subdomains, … |
| **Boolean**   | has_https, has_ip_address, is_shortened, has_port, has_suspicious_word, has_punycode, … |
| **Ratio/Entropy** | digit_ratio_url, entropy_url, entropy_hostname, vowel_ratio_hostname |
| **Structural**| path_depth, longest_token_length, avg_token_length                      |

---

## 🌐 REST API

| Method | Endpoint              | Description                        |
|--------|-----------------------|------------------------------------|
| POST   | `/api/predict`        | Analyse a URL → prediction + features |
| GET    | `/api/history`        | Last N scan records                |
| DELETE | `/api/history/<id>`   | Remove a scan record               |
| GET    | `/api/stats`          | Aggregate dashboard statistics     |
| GET    | `/api/model-info`     | Model accuracy, AUC, feature importances |

### POST /api/predict — Example
```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{"url": "http://secure-paypal-login.phish.com/verify"}'
```

Response:
```json
{
  "prediction": "phishing",
  "confidence": 94.3,
  "risk_score": 94.3,
  "feature_analysis": [...],
  "features": {...}
}
```

---

## 🧠 How It Works

1. **User pastes a URL** into the web interface.
2. `feature_extractor.py` parses the URL and computes 37 numeric features.
3. The trained **Random Forest** (200 trees) votes on the prediction.
4. A **confidence score** and **risk score** (phishing probability) are returned.
5. Charts (radar + bar), feature analysis grid, and history are updated.
6. The scan is stored in **SQLite** for history/dashboard tracking.

---

## 📊 Model Performance

After training on 10,000 synthetic URLs (5000 phishing + 5000 legitimate):

- **Accuracy**: ~95–98% on test split
- **ROC-AUC**: ~0.99
- **5-Fold CV**: ~96%

> For real-world deployment, replace the synthetic dataset with the
> [Kaggle Phishing URL dataset](https://www.kaggle.com/datasets/taruntiwarihp/phishing-site-urls)
> or the [UCI Phishing Websites dataset](https://archive.ics.uci.edu/dataset/327/phishing+websites).

---

## 📦 Using a Real Dataset (Optional Upgrade)

1. Download `phishing_site_urls.csv` from Kaggle.
2. In `train_model.py`, replace the `generate_dataset()` call with:
```python
df = pd.read_csv("phishing_site_urls.csv")
df["label"] = df["Label"].map({"bad": 1, "good": 0})
df[FEATURE_NAMES] = df["URL"].apply(lambda u: pd.Series(features_to_list(u), index=FEATURE_NAMES))
```
3. Re-run `python train_model.py`.
