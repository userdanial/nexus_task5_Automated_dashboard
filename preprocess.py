# scripts/preprocess.py
import pandas as pd
import numpy as np
from pathlib import Path
import json

RAW_DIR = Path("../data/raw")
PROC_DIR = Path("../data/processed")
MANIFEST = Path("../data/manifest.json")
PROC_DIR.mkdir(parents=True, exist_ok=True)

def latest_raw():
    manifest = json.loads(MANIFEST.read_text())
    return manifest[-1]["path"]

def preprocess(src_path=None):
    src = src_path or latest_raw()
    df = pd.read_csv(src)
    # --- Example cleaning steps ---
    df.columns = df.columns.str.strip()
    # drop duplicates
    df = df.drop_duplicates()
    # handle missing (example)
    df = df.fillna(method='ffill').fillna(0)
    # feature engineering example
    if 'Order_Date' in df.columns:
        df['Order_Date'] = pd.to_datetime(df['Order_Date'])
        df['Order_Month'] = df['Order_Date'].dt.to_period('M').astype(str)
    # save processed
    out = PROC_DIR / f"processed_{Path(src).stem}.parquet"
    df.to_parquet(out, index=False)
    print("Processed saved to:", out)
    return out

if __name__ == "__main__":
    preprocess()
