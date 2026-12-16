from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
PROCESSED_DIR = ROOT / "data" / "processed"
OUTPUT_DIR = ROOT / "data" / "outputs"
VISUAL_DIR = ROOT / "visuals"
REPORT_DIR = ROOT / "reports"
DB_PATH = ROOT / "database" / "commerce360.db"
RAW_XLSX = RAW_DIR / "online_retail_II.xlsx"
CLEAN_PARQUET = PROCESSED_DIR / "transactions_clean.parquet"
UCI_ZIP_URL = "https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip"

for directory in (RAW_DIR, PROCESSED_DIR, OUTPUT_DIR, VISUAL_DIR, REPORT_DIR, DB_PATH.parent):
    directory.mkdir(parents=True, exist_ok=True)
