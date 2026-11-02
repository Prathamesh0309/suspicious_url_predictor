# Suspicious URL Detection Pipeline

A security tool that scores URLs for risk and groups them into attack campaigns. It combines lexical feature extraction, a FastText classifier, rule-based heuristics, and infrastructure signals (SSL certificates, page titles), with a Streamlit dashboard on top.

<!-- Add a screenshot of the dashboard here, e.g. ![Dashboard](docs/dashboard.png) -->

## How it works

### 1. Hybrid risk score
Each URL gets a risk score (0–10+) from three components:

| Component | Weight | What it checks |
| --- | --- | --- |
| **FastText model** | 40% | Subtle textual patterns learned from labeled malicious and benign URLs |
| **Heuristics** | 40% | Typosquatting and brand similarity (Levenshtein distance), suspicious TLDs |
| **Infrastructure** | 20% | SSL certificate validity, IP-based hosting, page-title signatures |

URLs above a threshold are flagged as suspicious.

### 2. Campaign clustering
Domains that share the same **SSL certificate fingerprint** or **page-title hash** are linked together, which reveals infrastructure reused by the same threat actor across different phishing domains.

### 3. Lexical features
Every URL is also converted into numerical features:

| Feature | Description |
| --- | --- |
| `url_length` | Total characters in the URL |
| `num_digits` | Count of digits (often used for obfuscation) |
| `num_special_chars` | Symbols such as `/`, `?`, `=`, `@` |
| `num_subdomains` | Subdomain depth (`a.b.c.com`) |
| `has_https` | 1 if the URL uses HTTPS |
| `has_ip` | 1 if the URL uses an IP address instead of a domain |
| `num_hyphens`, `num_dots` | Character counts |

<!-- Add evaluation results here once measured: precision / recall / F1 on a held-out set, and how the hybrid score compares with FastText alone. -->

## Quick start

### Option A: Docker (recommended)

```bash
docker-compose up
```

Open http://localhost:8501. After changing source files, run `docker-compose build`.

### Option B: Local

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## Data setup

Large datasets are not committed. Download them into `data/` before running:

1. **Malicious URLs:** [URLhaus CSV](https://urlhaus.abuse.ch/api/#retrieve), saved as `data/urlhaus.csv`
2. **Benign URLs:** [Tranco Top 1M](https://tranco-list.eu), saved as `data/top-1m.csv`. Change the header line to `id,url`.
3. **FastText model:** place `fasttext_model.ftz` in `data/`, or train it in step 3 below.

## Pipeline steps (in the Streamlit UI)

1. **Fetch fresh URLs** from live sources (URLhaus, PhishStats)
2. **Merge dataset** with the benign list into a training file (`data/fasttextData.txt`)
3. **Train FastText** and save to `data/fasttext_model.ftz`
4. **Run batch pipeline** to extract features and assign risk scores (`data/streamlit_scored_urls.csv`)
5. **Campaign clustering** by shared patterns and infrastructure

## Project structure

- `app.py`: Streamlit dashboard
- `classifier.py`: final risk-score calculation
- `fasttext_classifier.py`: FastText training and inference
- `feature_extractor.py`: lexical URL features
- `campaign_clusters.py`: campaign clustering
- `docker-compose.yml`, `Dockerfile`: container setup
- `data/`: datasets and trained model (not committed)

## Troubleshooting

On macOS, if Docker raises a `PermissionError` writing to `data/`:

```bash
chmod -R 777 data
```

## Limitations and next steps

- Heuristic weights are hand-set; tune them on labeled data
- Benign baseline (Tranco) skews toward popular domains, which can inflate apparent accuracy
- Add automated tests for the feature extractor and scoring logic
