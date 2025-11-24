import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# -------------------------
# Paths
# -------------------------
RAW_DIR = Path("../data/raw")
MODEL_DIR = Path("../models")
ART_DIR = Path("../artifacts")

# -------------------------
# Load latest model
# -------------------------
latest_model_file = sorted(MODEL_DIR.glob("*.joblib"))[-1]
model_data = joblib.load(latest_model_file)
model = model_data["model"]
columns = model_data["columns"]

st.title("Supermarket Sales Forecast Dashboard")
st.write(f"Loaded model: `{latest_model_file.name}`")

# -------------------------
# Option 1: Upload CSV
# -------------------------
uploaded_file = st.file_uploader("Upload a CSV file for prediction", type="csv")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write("Data preview:")
    st.dataframe(df.head())
else:
    # Option 2: Use latest ingested CSV
    latest_csv = sorted(RAW_DIR.glob("*.csv"))[-1]
    df = pd.read_csv(latest_csv)
    st.write(f"Using latest ingested data: `{latest_csv.name}`")
    st.dataframe(df.head())

# Clean columns
df.columns = df.columns.str.strip()

# -------------------------
# Predict button
# -------------------------
target_column = "Revenue"  # Change if your target column differs

if st.button("Predict"):
    if target_column not in df.columns:
        st.error(f"Target column '{target_column}' not found in data")
    else:
        X = df.drop(columns=[target_column])
        X = pd.get_dummies(X, drop_first=True)
        X = X.reindex(columns=columns, fill_value=0)
        
        preds = model.predict(X)
        df["Predicted_Total"] = preds
        
        st.success("Predictions complete!")
        st.dataframe(df[[target_column, "Predicted_Total"]].head())