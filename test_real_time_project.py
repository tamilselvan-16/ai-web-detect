"""
test_real_time_project.py
=========================
Comprehensive automated verification script testing both Phishing and Safe (Legitimate)
URLs against the live Flask REST API, the SQLite database, and the real-world trained model.
"""

import json
import time
import urllib.request
import urllib.parse
import pandas as pd
from pathlib import Path

BASE_URL = "http://127.0.0.1:5000"
DATASET_PATH = Path(__file__).parent / "dataset" / "real_world_phishing_dataset.csv"

def test_api_health():
    print("=" * 70)
    print("1. TESTING REST API HEALTH & MODEL METADATA")
    print("=" * 70)
    
    # Test /api/model-info
    req = urllib.request.Request(f"{BASE_URL}/api/model-info")
    with urllib.request.urlopen(req, timeout=5) as resp:
        assert resp.status == 200, f"Expected 200, got {resp.status}"
        data = json.loads(resp.read().decode())
        print(f"[✓] /api/model-info responding (Status: 200)")
        print(f"    - Algorithm         : {data.get('algorithm')}")
        print(f"    - Dataset Source    : {data.get('dataset_source')}")
        print(f"    - Total Samples     : {data.get('total_samples')}")
        print(f"    - Accuracy          : {data.get('accuracy') * 100:.2f}%")
        print(f"    - ROC-AUC           : {data.get('roc_auc'):.4f}")
        print(f"    - 5-Fold CV Accuracy: {data.get('cv_accuracy_mean') * 100:.2f}%")

    # Test /api/stats
    req_stats = urllib.request.Request(f"{BASE_URL}/api/stats")
    with urllib.request.urlopen(req_stats, timeout=5) as resp:
        assert resp.status == 200
        stats = json.loads(resp.read().decode())
        print(f"[✓] /api/stats responding (Total scans logged: {stats.get('total')})")


def run_prediction_api(url):
    t0 = time.time()
    payload = json.dumps({"url": url}).encode("utf-8")
    req = urllib.request.Request(
        f"{BASE_URL}/api/predict",
        data=payload,
        headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=10) as resp:
        data = json.loads(resp.read().decode())
    latency_ms = (time.time() - t0) * 1000
    return data, latency_ms


def test_real_time_urls():
    print("\n" + "=" * 70)
    print("2. TESTING REAL-TIME PHISHING & SAFE URLS FROM DATASET")
    print("=" * 70)
    
    if not DATASET_PATH.exists():
        print(f"[-] Dataset not found at {DATASET_PATH}")
        return

    df = pd.read_csv(DATASET_PATH)
    
    # Select 8 Real Phishing URLs from PhishTank / OpenPhish
    phish_sample = df[df['label'] == 1].sample(8, random_state=123)
    
    # Select 8 Real Safe URLs from Tranco Top-1M
    safe_sample = df[df['label'] == 0].sample(8, random_state=456)
    
    results = []

    print(f"\n--- Testing 8 Real-World Phishing URLs ---")
    for _, row in phish_sample.iterrows():
        url = row['url']
        expected = "phishing"
        data, lat = run_prediction_api(url)
        pred = data.get("prediction")
        risk = data.get("risk_score")
        conf = data.get("confidence")
        match = (pred == expected)
        
        status_icon = "✅ PASS" if match else "⚠️ MISMATCH"
        print(f"{status_icon} | Pred: {pred.upper():10s} | Risk: {risk:5.1f}% | Latency: {lat:4.1f}ms | URL: {url[:55]}")
        results.append({
            "url": url,
            "expected": expected,
            "predicted": pred,
            "risk_score": risk,
            "confidence": conf,
            "latency_ms": lat,
            "pass": match
        })

    print(f"\n--- Testing 8 Real-World Safe (Legitimate) URLs ---")
    for _, row in safe_sample.iterrows():
        url = row['url']
        expected = "legitimate"
        data, lat = run_prediction_api(url)
        pred = data.get("prediction")
        risk = data.get("risk_score")
        conf = data.get("confidence")
        match = (pred == expected)
        
        status_icon = "✅ PASS" if match else "⚠️ MISMATCH"
        print(f"{status_icon} | Pred: {pred.upper():10s} | Risk: {risk:5.1f}% | Latency: {lat:4.1f}ms | URL: {url[:55]}")
        results.append({
            "url": url,
            "expected": expected,
            "predicted": pred,
            "risk_score": risk,
            "confidence": conf,
            "latency_ms": lat,
            "pass": match
        })

    total_tested = len(results)
    passed = sum(1 for r in results if r["pass"])
    avg_latency = sum(r["latency_ms"] for r in results) / total_tested
    
    print("\n" + "=" * 70)
    print(f"REAL-TIME TEST SUMMARY: {passed}/{total_tested} Passed ({passed/total_tested*100:.1f}%)")
    print(f"Average API Response Time: {avg_latency:.2f} ms")
    print("=" * 70)

def test_database_persistence():
    print("\n" + "=" * 70)
    print("3. VERIFYING DATABASE PERSISTENCE & SCAN HISTORY")
    print("=" * 70)
    req = urllib.request.Request(f"{BASE_URL}/api/history?limit=10")
    with urllib.request.urlopen(req, timeout=5) as resp:
        history = json.loads(resp.read().decode())
        print(f"[✓] Retrieved {len(history)} recent scan records from SQLite database.")
        for item in history[:3]:
            print(f"    - ID {item['id']:3d}: {item['prediction'].upper():10s} (Risk: {item['risk_score']:.1f}%) | {item['scanned_at']} | URL: {item['url'][:45]}")

if __name__ == "__main__":
    test_api_health()
    test_real_time_urls()
    test_database_persistence()
