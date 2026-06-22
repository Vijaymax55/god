# GOD — Grow Own Data

> Operational dashboard for live piezoelectric sensor data collection, model accuracy tracking, and session monitoring — built during the Blusim contactless vital prediction research.

---

## What It Does

GOD (Grow Own Data) is the data collection and monitoring layer of the Blusim system. During a sleep session, it:

- Downloads raw piezoelectric sensor CSV files from AWS S3 in real time
- Displays multi-channel sensor streams via an interactive Dash web dashboard
- Compares model predictions against Apple Watch ground truth to track accuracy
- Monitors the git repository for new model commits and logs changes

---

## Components

| File | Role |
|---|---|
| `dashboard_script.py` | Dash web app — plots raw piezo channels and per-session model accuracy |
| `execution.py` | Orchestrator — launches dashboard, S3 downloader, and accuracy tracker as parallel processes |
| `mat_data_get.py` | Downloads hourly piezo CSV files (21:00–09:00) from AWS S3 for a given date |
| `accuracy_csv.py` | Reads Apple Watch export and logs per-session accuracy metrics to CSV |
| `files_git.py` | Monitors the git repo for new model commits and tracks diffs |
| `requirement.txt` | Python dependencies |

---

## Setup

1. Add a `conf/` folder (not committed) containing:
   - AWS S3 credentials and bucket config
   - `path.py` — set `video_path` to your NAS storage path

2. Install dependencies:
   ```bash
   pip install -r requirement.txt
   ```

3. Run the dashboard:
   ```bash
   python execution.py
   ```
   This starts the Dash app, S3 downloader, and accuracy tracker in parallel.

---

## Folder Structure

![Folder structure](https://github.com/blusim/god/blob/e931718a8f9ba1c4a20ca67396faa1020b168854/folder/folder_path.png)

---

## Part of the Blusim Contactless Vital Prediction System

This dashboard is the data collection component of a larger system:

- **GOD** (this repo) — live data dashboard and collection
- **sleep_cycle** — sleep stage prediction model (v1)
- **contactless-vital-predictor** — full production ML pipeline (signal processing, deep learning, REST API)
