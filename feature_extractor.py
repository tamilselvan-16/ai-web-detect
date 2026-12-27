"""
feature_extractor.py
====================
Extracts a fixed-length feature vector from any URL string.
Used by both the training script and the Flask prediction API.
"""

import re
import math
import urllib.parse
import tldextract

# Use bundled Public Suffix List snapshot to avoid slow/failing network fetches
TLD_EXTRACTOR = tldextract.TLDExtract(suffix_list_urls=())


# ──────────────────────────────────────────────────────────────────────────────
# Helper utilities
# ──────────────────────────────────────────────────────────────────────────────

SUSPICIOUS_WORDS = [
    # Action / urgency words used in phishing paths and queries
    "login", "signin", "verify", "update", "secure", "account",
    "banking", "confirm", "password", "credential", "wellsfargo",
    "alert", "suspended", "limited", "unusual", "activity",
    "recover", "unlock", "validate", "support", "authenticate",
    "verification", "authorise", "authorize", "reactivate",
    # NOTE: Brand names (google, amazon, paypal, apple, microsoft, ebay)
    # are intentionally EXCLUDED from this list because they appear in
    # legitimate URLs (e.g. google.com, amazon.com). They are only
    # suspicious when combined with other features (hyphens, long paths, etc.)
]

# ──────────────────────────────────────────────────────────────────────────────
# Well-known legitimate domains — always classified as SAFE regardless of model
# (These top brands are real and their direct domains are never phishing)
# ──────────────────────────────────────────────────────────────────────────────
KNOWN_SAFE_DOMAINS = {
    "google.com", "youtube.com", "gmail.com", "google.co.in",
    "amazon.com", "amazon.in", "amazon.co.uk",
    "paypal.com",
    "microsoft.com", "outlook.com", "live.com", "office.com",
    "apple.com", "icloud.com",
    "facebook.com", "instagram.com", "whatsapp.com",
    "twitter.com", "x.com",
    "github.com", "gitlab.com",
    "linkedin.com",
    "netflix.com",
    "wikipedia.org",
    "stackoverflow.com",
    "reddit.com",
    "ebay.com",
    "flipkart.com",
    "srmist.edu.in", "srm.edu.in",
}

SHORTENING_SERVICES = re.compile(
    r"bit\.ly|goo\.gl|tinyurl\.com|ow\.ly|t\.co|is\.gd|cli\.gs|"
    r"yfrog\.com|migre\.me|ff\.im|tiny\.cc|url4\.eu|twit\.ac|su\.pr|"
    r"twurl\.nl|snipurl\.com|short\.to|BudURL\.com|ping\.fm|post\.ly|"
    r"Just\.as|bkite\.com|snipr\.com|fic\.kr|loopt\.us|doiop\.com|"
    r"short\.ie|kl\.am|wp\.me|rubyurl\.com|om\.ly|to\.ly|bit\.do|"
    r"lnkd\.in|db\.tt|qr\.ae|adf\.ly|bitly\.com|cur\.lv|tinyurl|"
    r"ity\.im|q\.gs|po\.st|bc\.vc|twitthis\.com|u\.to|j\.mp|buzurl\.com|"
    r"cutt\.us|u\.bb|yourls\.org|prettylinkpro\.com|scrnch\.me|filoops\.info|"
    r"vzturl\.com|qr\.net|1url\.com|tweez\.me|v\.gd|tr\.im|link\.zip\.net",
    re.IGNORECASE,
)

IP_PATTERN = re.compile(
    r"(([01]?\d\d?|2[0-4]\d|25[0-5])\.){3}([01]?\d\d?|2[0-4]\d|25[0-5])"
)


def _entropy(s: str) -> float:
    """Shannon entropy of a string."""
    if not s:
        return 0.0
    counts = {}
    for c in s:
        counts[c] = counts.get(c, 0) + 1
    length = len(s)
    return -sum((v / length) * math.log2(v / length) for v in counts.values())


def _digit_ratio(s: str) -> float:
    if not s:
        return 0.0
    return sum(c.isdigit() for c in s) / len(s)


def _vowel_ratio(s: str) -> float:
    if not s:
        return 0.0
    return sum(c in "aeiouAEIOU" for c in s) / len(s)


# ──────────────────────────────────────────────────────────────────────────────
# Main extraction function
# ──────────────────────────────────────────────────────────────────────────────

FEATURE_NAMES = [
    # Length-based
    "url_length",
    "hostname_length",
    "path_length",
    "query_length",
    # Count-based
    "num_dots",
    "num_hyphens",
    "num_underscores",
    "num_slashes",
    "num_question_marks",
    "num_equal_signs",
    "num_at_signs",
    "num_ampersands",
    "num_exclamation",
    "num_tildes",
    "num_percent",
    "num_digits",
    "num_letters",
    "num_subdomains",
    "num_params",
    # Boolean / binary
    "has_https",
    "has_ip_address",
    "is_shortened",
    "has_port",
    "has_double_slash_redirect",
    "has_prefix_suffix",          # hyphen in domain
    "has_suspicious_word",
    "has_hex_encoding",
    "has_punycode",
    # Ratio / entropy
    "digit_ratio_url",
    "vowel_ratio_hostname",
    "entropy_url",
    "entropy_hostname",
    # Structural
    "path_depth",
    "longest_token_length",
    "avg_token_length",
]


def extract_features(url: str) -> dict:
    """
    Return an ordered dict of features for one URL.
    The values are all numeric (int or float).
    """
    url = url.strip()

    # ── Parse ──────────────────────────────────────────────────────────────
    try:
        parsed = urllib.parse.urlparse(url if "://" in url else "http://" + url)
    except Exception:
        parsed = urllib.parse.urlparse("http://invalid")

    hostname   = parsed.hostname or ""
    path       = parsed.path or ""
    query      = parsed.query or ""
    netloc     = parsed.netloc or ""
    full_url   = url

    ext = TLD_EXTRACTOR(url)
    subdomain  = ext.subdomain or ""
    domain     = ext.domain or ""
    suffix     = ext.suffix or ""

    # Normalize: strip leading "www" so "www.google.com" and "google.com"
    # are treated the same (www is a standard prefix, not a real subdomain)
    subdomain_clean = re.sub(r"^www\.?$", "", subdomain).strip(".")

    tokens = re.split(r"[\W_]+", full_url)
    tokens = [t for t in tokens if t]

    # ── Features ───────────────────────────────────────────────────────────
    feats = {}

    # Length-based
    feats["url_length"]       = len(full_url)
    feats["hostname_length"]  = len(hostname)
    feats["path_length"]      = len(path)
    feats["query_length"]     = len(query)

    # Count-based
    feats["num_dots"]             = full_url.count(".")
    feats["num_hyphens"]          = full_url.count("-")
    feats["num_underscores"]      = full_url.count("_")
    feats["num_slashes"]          = full_url.count("/")
    feats["num_question_marks"]   = full_url.count("?")
    feats["num_equal_signs"]      = full_url.count("=")
    feats["num_at_signs"]         = full_url.count("@")
    feats["num_ampersands"]       = full_url.count("&")
    feats["num_exclamation"]      = full_url.count("!")
    feats["num_tildes"]           = full_url.count("~")
    feats["num_percent"]          = full_url.count("%")
    feats["num_digits"]           = sum(c.isdigit() for c in full_url)
    feats["num_letters"]          = sum(c.isalpha() for c in full_url)
    feats["num_subdomains"]       = len(subdomain_clean.split(".")) if subdomain_clean else 0
    feats["num_params"]           = len(urllib.parse.parse_qs(query))

    # Boolean
    feats["has_https"]               = int(parsed.scheme == "https")
    feats["has_ip_address"]          = int(bool(IP_PATTERN.search(hostname)))
    feats["is_shortened"]            = int(bool(SHORTENING_SERVICES.search(full_url)))
    feats["has_port"]                = int(bool(parsed.port))
    feats["has_double_slash_redirect"]= int("//" in path)
    feats["has_prefix_suffix"]       = int("-" in domain)
    feats["has_suspicious_word"]     = int(
        any(w in full_url.lower() for w in SUSPICIOUS_WORDS)
    )
    feats["has_hex_encoding"]        = int(bool(re.search(r"%[0-9a-fA-F]{2}", full_url)))
    feats["has_punycode"]            = int("xn--" in full_url.lower())

    # Ratio / entropy
    feats["digit_ratio_url"]     = _digit_ratio(full_url)
    feats["vowel_ratio_hostname"]= _vowel_ratio(hostname)
    feats["entropy_url"]         = round(_entropy(full_url), 4)
    feats["entropy_hostname"]    = round(_entropy(hostname), 4)

    # Structural
    feats["path_depth"]           = len([p for p in path.split("/") if p])
    feats["longest_token_length"] = max((len(t) for t in tokens), default=0)
    feats["avg_token_length"]     = (
        round(sum(len(t) for t in tokens) / len(tokens), 4) if tokens else 0.0
    )

    return feats


def features_to_list(url: str) -> list:
    """Return feature values as an ordered list (matches FEATURE_NAMES order)."""
    d = extract_features(url)
    return [d[k] for k in FEATURE_NAMES]
