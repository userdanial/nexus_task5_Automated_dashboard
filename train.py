import joblib
import pandas as pd
import numpy as np
from pathlib import Path
import datetime, json
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
import logging
import glob, os

# Ensure logs folder exists
LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logging.info("Training started...")

RAW_DIR = Path("../data/raw")
MODEL_DIR = Path("../models")
ART_DIR = Path("../artifacts")
MODEL_DIR.mkdir(parents=True, exist_ok=True)
ART_DIR.mkdir(parents=True, exist_ok=True)

def latest_ingested():
    files = glob.glob(str(RAW_DIR / "*.csv"))
    if not files:
        raise FileNotFoundError("No CSV files found in raw data folder")
    return max(files, key=os.path.getctime)

def train_model():
    df = pd.read_csv(latest_ingested())
    
    # Example: predict 'Total' sales; change if needed
    target = 'Revenue'  
    if target not in df.columns:
        raise ValueError(f"Target {target} not in data")
    
    X = df.drop(columns=[target])
    X = pd.get_dummies(X, drop_first=True)
    y = df[target].values

    X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42)
    model = RandomForestRegressor(n_estimators=200, random_state=42)
    model.fit(X_train, y_train)

    preds = model.predict(X_val)
    mse = mean_squared_error(y_val, preds)
    r2 = r2_score(y_val, preds)

    ts = datetime.datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
    model_path = MODEL_DIR / f"forecast_model_{ts}.joblib"
    joblib.dump({"model": model, "columns": X.columns.tolist()}, model_path)

    # Save metrics
    metrics = {
        "model_path": str(model_path),
        "mse": float(mse),
        "r2": float(r2),
        "trained_at": ts
    }
    (ART_DIR / f"metrics_{ts}.json").write_text(json.dumps(metrics, indent=2))
    
    logging.info(f"Training completed. Model saved at {model_path}")
    logging.info(f"Metrics: {metrics}")
    print("Saved model:", model_path)
    print("Metrics:", metrics)
    return model_path, metrics

if __name__ == "__main__":
    train_model()
