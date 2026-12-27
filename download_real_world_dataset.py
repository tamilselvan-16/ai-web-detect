"""
download_real_world_dataset.py
==============================
Fetches authoritative, real-world cyber threat telemetry and legitimate web domains:
1. PhishTank Community Verified Feed (Real-world verified phishing URLs)
2. OpenPhish Active Phishing Feed (Zero-day phishing URLs)
3. Tranco Academic Top 1M List (Top-ranked legitimate web domains)

Outputs:
  dataset/real_world_phishing_dataset.csv
"""

import csv
import io
import os
import random
import sys
import urllib.request
import zipfile
from pathlib import Path
import pandas as pd

DATASET_DIR = Path(__file__).parent / "dataset"
DATASET_DIR.mkdir(exist_ok=True)
OUTPUT_CSV = DATASET_DIR / "real_world_phishing_dataset.csv"

COMMON_PATHS = [
    "", "/", "/login", "/signin", "/index.html", "/account",
    "/about", "/contact", "/search", "/products", "/services",
    "/faq", "/privacy", "/terms", "/help", "/support",
    "/news", "/blog", "/explore", "/docs", "/app"
]

def fetch_phishtank_urls(limit=10000):
    print("[*] Downloading PhishTank verified phishing feed...")
    url = "http://data.phishtank.com/data/online-valid.csv"
    req = urllib.request.Request(url, headers={"User-Agent": "phishtank/mca_research_balamurugan"})
    with urllib.request.urlopen(req, timeout=45) as resp:
        content = resp.read().decode("utf-8", errors="ignore")
    
    reader = csv.DictReader(io.StringIO(content))
    verified_urls = []
    for row in reader:
        u = row.get("url", "").strip()
        verified = row.get("verified", "").strip().lower()
        if u and (verified == "yes" or verified == "y"):
            verified_urls.append((u, row.get("target", "Phishing Target"), "PhishTank"))
        if len(verified_urls) >= limit * 2:
            break
            
    random.seed(42)
    random.shuffle(verified_urls)
    selected = verified_urls[:limit]
    print(f"    [+] Loaded {len(selected)} real-world verified phishing URLs from PhishTank.")
    return selected

def fetch_openphish_urls(limit=500):
    print("[*] Downloading OpenPhish zero-day phishing feed...")
    url = "https://openphish.com/feed.txt"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"})
    urls = []
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            lines = resp.read().decode("utf-8", errors="ignore").splitlines()
        for line in lines:
            u = line.strip()
            if u.startswith("http"):
                urls.append((u, "Zero-Day Threat", "OpenPhish"))
        selected = urls[:limit]
        print(f"    [+] Loaded {len(selected)} zero-day phishing URLs from OpenPhish.")
        return selected
    except Exception as e:
        print(f"    [-] OpenPhish download notice: {e}")
        return []

def fetch_tranco_legit_urls(limit=10500):
    print("[*] Downloading Tranco Academic Top 1M legitimate research list...")
    url = "https://tranco-list.eu/top-1m.csv.zip"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"})
    with urllib.request.urlopen(req, timeout=45) as resp:
        zip_data = resp.read()
        
    z = zipfile.ZipFile(io.BytesIO(zip_data))
    filename = z.namelist()[0]
    domains = []
    with z.open(filename) as f:
        reader = csv.reader(io.TextIOWrapper(f))
        for i, row in enumerate(reader):
            if len(row) >= 2:
                domains.append(row[1].strip())
            if len(domains) >= limit * 2:
                break
                
    random.seed(42)
    random.shuffle(domains)
    selected_domains = domains[:limit]
    
    legit_records = []
    for dom in selected_domains:
        # Create realistic URL with scheme and typical paths
        scheme = random.choices(["https://", "http://"], weights=[92, 8])[0]
        path = random.choice(COMMON_PATHS)
        full_url = f"{scheme}{dom}{path}"
        legit_records.append((full_url, "Legitimate Web Entity", "Tranco Top-1M"))
        
    print(f"    [+] Built {len(legit_records)} real-world legitimate URLs from Tranco Top-1M.")
    return legit_records

def build_dataset(target_samples_per_class=10000):
    print("=" * 65)
    print("BUILDING REAL-WORLD PHISHING & LEGITIMATE URL DATASET")
    print("=" * 65)
    
    # 1. Collect Phishing URLs
    phish_pt = fetch_phishtank_urls(limit=target_samples_per_class)
    phish_op = fetch_openphish_urls(limit=500)
    all_phish = phish_pt + phish_op
    random.seed(42)
    random.shuffle(all_phish)
    all_phish = all_phish[:target_samples_per_class]
    
    # 2. Collect Legitimate URLs
    all_legit = fetch_tranco_legit_urls(limit=len(all_phish))
    
    # 3. Assemble Dataset
    rows = []
    for u, target, source in all_phish:
        rows.append({
            "url": u,
            "label": 1,
            "category": "phishing",
            "target": target,
            "source": source
        })
        
    for u, target, source in all_legit:
        rows.append({
            "url": u,
            "label": 0,
            "category": "legitimate",
            "target": target,
            "source": source
        })
        
    df = pd.DataFrame(rows)
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)
    
    # Remove any duplicates or empty URLs
    df = df.drop_duplicates(subset=["url"]).reset_index(drop=True)
    
    # Save CSV
    df.to_csv(OUTPUT_CSV, index=False)
    print("=" * 65)
    print(f"[✓] Real-world dataset saved successfully: {OUTPUT_CSV}")
    print(f"    Total Records : {len(df)}")
    print(f"    Phishing URLs : {sum(df['label'] == 1)} (PhishTank & OpenPhish)")
    print(f"    Legitimate    : {sum(df['label'] == 0)} (Tranco Academic Top-1M)")
    print("=" * 65)
    return df

if __name__ == "__main__":
    build_dataset(target_samples_per_class=10000)
