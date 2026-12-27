"""
train_model.py
==============
Trains the Random Forest phishing URL classifier using REAL-WORLD cyber threat data
from PhishTank, OpenPhish, and the Tranco Academic Top 1M list.

Run:
    python train_model.py

Outputs:
    model/rf_model.joblib        – trained Random Forest classifier
    model/scaler.joblib          – StandardScaler
    model/feature_names.json     – feature names list
    model/model_metadata.json    – accuracy, ROC-AUC, CV metrics, feature importances
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import json
import random
import string
import time
import warnings
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    roc_auc_score,
    precision_score,
    recall_score,
    f1_score
)
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.preprocessing import StandardScaler

from feature_extractor import FEATURE_NAMES, features_to_list

warnings.filterwarnings("ignore")

BASE_DIR = Path(__file__).parent
MODEL_DIR = BASE_DIR / "model"
MODEL_DIR.mkdir(exist_ok=True)
DATASET_PATH = BASE_DIR / "dataset" / "real_world_phishing_dataset.csv"

# ─────────────────────────────────────────────────────────────────────────────
# 1. Dataset Loading (Real-World Telemetry)
# ─────────────────────────────────────────────────────────────────────────────

def load_real_world_dataset() -> pd.DataFrame:
    """Loads the real-world PhishTank + Tranco dataset."""
    if not DATASET_PATH.exists():
        print("[!] Real-world dataset CSV not found. Running download_real_world_dataset.py...")
        from download_real_world_dataset import build_dataset
        build_dataset(target_samples_per_class=10000)

    print(f"[*] Loading real-world dataset from: {DATASET_PATH}")
    df = pd.read_csv(DATASET_PATH)
    print(f"    Total records: {len(df)}")
    print(f"    Phishing count: {sum(df['label'] == 1)} | Legitimate count: {sum(df['label'] == 0)}")
    return df


def extract_features_from_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Extracts 37 features for each URL in the dataset."""
    print(f"[*] Extracting 37 lexical features for {len(df)} URLs...")
    t0 = time.time()
    
    feature_rows = []
    total = len(df)
    for idx, row in enumerate(df.itertuples(index=False)):
        url = str(row.url)
        feats = features_to_list(url)
        feature_rows.append(feats)
        if (idx + 1) % 5000 == 0 or (idx + 1) == total:
            print(f"    Processed {idx + 1}/{total} URLs ({(idx + 1)/total*100:.1f}%)")

    dt = time.time() - t0
    print(f"[✓] Feature extraction completed in {dt:.2f}s ({len(df)/dt:.0f} URLs/sec)")
    
    feature_df = pd.DataFrame(feature_rows, columns=FEATURE_NAMES)
    feature_df["label"] = df["label"].values
    return feature_df


# ─────────────────────────────────────────────────────────────────────────────
# 2. Model Training & Evaluation
# ─────────────────────────────────────────────────────────────────────────────

def train(df: pd.DataFrame, dataset_type="Real-World (PhishTank + Tranco Top-1M)"):
    X = df[FEATURE_NAMES].values
    y = df["label"].values

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    scaler = StandardScaler()
    scaler.fit(X_train)

    print("\n[*] Training Random Forest Classifier on Real-World Data (200 trees)...")
    t0 = time.time()
    clf = RandomForestClassifier(
        n_estimators=200,
        max_depth=None,
        min_samples_split=2,
        min_samples_leaf=1,
        max_features="sqrt",
        n_jobs=-1,
        random_state=42,
        class_weight="balanced",
    )
    clf.fit(X_train, y_train)
    train_time = time.time() - t0
    print(f"[✓] Random Forest training completed in {train_time:.2f}s")

    # ── Evaluation ────────────────────────────────────────────────────────
    y_pred = clf.predict(X_test)
    y_prob = clf.predict_proba(X_test)[:, 1]

    acc    = accuracy_score(y_test, y_pred)
    auc    = roc_auc_score(y_test, y_prob)
    prec   = precision_score(y_test, y_pred)
    rec    = recall_score(y_test, y_pred)
    f1     = f1_score(y_test, y_pred)
    cm     = confusion_matrix(y_test, y_pred)
    report = classification_report(y_test, y_pred,
                                   target_names=["Legitimate", "Phishing"])

    print(f"\n{'='*60}")
    print(f"  MODEL PERFORMANCE EVALUATION (REAL-WORLD TEST SET)")
    print(f"{'='*60}")
    print(f"  Accuracy  : {acc*100:.2f}%")
    print(f"  ROC-AUC   : {auc:.4f}")
    print(f"  Precision : {prec*100:.2f}%")
    print(f"  Recall    : {rec*100:.2f}%")
    print(f"  F1-Score  : {f1*100:.2f}%")
    print(f"\n{report}")
    print(f"  Confusion Matrix:\n{cm}")
    print(f"{'='*60}\n")

    # ── Feature importance ────────────────────────────────────────────────
    importances = dict(zip(FEATURE_NAMES, clf.feature_importances_.tolist()))
    top_features = sorted(importances.items(), key=lambda x: x[1], reverse=True)[:10]
    print("  Top-10 Features by Importance:")
    for name, imp in top_features:
        bar = "#" * int(imp * 200)
        print(f"    {name:35s} {imp:.4f}  {bar}")

    # ── 5-Fold Cross-Validation ───────────────────────────────────────────
    print("\n[*] Running 5-fold cross-validation on full dataset...")
    cv_scores = cross_val_score(clf, X, y, cv=5, scoring="accuracy", n_jobs=-1)
    print(f"    5-Fold CV Accuracy: {cv_scores.mean()*100:.2f}% ± {cv_scores.std()*100:.2f}%")

    # ── Save Artifacts ────────────────────────────────────────────────────
    joblib.dump(clf,    MODEL_DIR / "rf_model.joblib")
    joblib.dump(scaler, MODEL_DIR / "scaler.joblib")

    with open(MODEL_DIR / "feature_names.json", "w") as f:
        json.dump(FEATURE_NAMES, f, indent=2)

    metadata = {
        "algorithm"        : "RandomForestClassifier",
        "n_estimators"     : 200,
        "dataset_type"     : dataset_type,
        "dataset_source"   : "PhishTank Verified Feed (2026) + Tranco Academic Top 1M",
        "total_samples"    : len(df),
        "train_samples"    : len(X_train),
        "test_samples"     : len(X_test),
        "accuracy"         : round(acc, 4),
        "roc_auc"          : round(auc, 4),
        "precision"        : round(prec, 4),
        "recall"           : round(rec, 4),
        "f1_score"         : round(f1, 4),
        "cv_accuracy_mean" : round(cv_scores.mean(), 4),
        "cv_accuracy_std"  : round(cv_scores.std(), 4),
        "num_features"     : len(FEATURE_NAMES),
        "feature_importances": importances,
        "confusion_matrix" : cm.tolist(),
        "trained_at"       : time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime())
    }
    
    with open(MODEL_DIR / "model_metadata.json", "w") as f:
        json.dump(metadata, f, indent=2)

    print(f"\n[OK] Real-World Model saved -> {MODEL_DIR / 'rf_model.joblib'}")
    print(f"[OK] Scaler saved      -> {MODEL_DIR / 'scaler.joblib'}")
    print(f"[OK] Metadata saved    -> {MODEL_DIR / 'model_metadata.json'}")
    return clf, scaler, metadata


# ─────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    random.seed(42)
    np.random.seed(42)
    
    # 1. Load real-world dataset
    raw_df = load_real_world_dataset()
    
    # 2. Extract 37 lexical features
    featured_df = extract_features_from_dataframe(raw_df)
    
    # 3. Train model on real-world data
    train(featured_df, dataset_type="Real-World (PhishTank + Tranco Academic Top-1M)")
    
    print("\n[OK] Model successfully trained on Real-World Data!")
