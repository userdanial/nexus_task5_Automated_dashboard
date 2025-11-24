import os, shutil, datetime, json
from pathlib import Path
import logging

# Ensure logs folder exists
LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

# Setup logging
logging.basicConfig(filename=LOG_DIR / "pipeline.log", level=logging.INFO)
logging.info("Ingestion started")

# CSV and raw data paths
SOURCE = "supermarket_sales.csv"  # CSV should be in the same folder as ingest.py
RAW_DIR = Path("../data/raw")
MANIFEST = Path("../data/manifest.json")

# Create directories if they don't exist
RAW_DIR.mkdir(parents=True, exist_ok=True)
if not MANIFEST.exists():
    MANIFEST.write_text(json.dumps([]))

def ingest(src=SOURCE):
    if not Path(src).exists():
        logging.error(f"Source file not found: {src}")
        raise FileNotFoundError(f"{src} does not exist.")
    
    ts = datetime.datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
    dest = RAW_DIR / f"supermarket_sales_{ts}.csv"
    shutil.copy(src, dest)
    
    # update manifest
    manifest = json.loads(MANIFEST.read_text())
    manifest.append({"path": str(dest), "ingested_at": ts})
    MANIFEST.write_text(json.dumps(manifest, indent=2))
    
    logging.info(f"Ingested: {dest}")
    print("Ingested:", dest)

if __name__ == "__main__":
    ingest()
