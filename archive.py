# scripts/archive.py
from pathlib import Path
import json

MODEL_DIR = Path("../models")
BEST_SYMLINK = Path("../models/best_model.joblib")  # can be a small file pointing to best

def set_best(model_path):
    Path(BEST_SYMLINK).unlink(missing_ok=True)
    # simple approach: copy pointer file
    (Path("../models") / "best_model_pointer.txt").write_text(str(model_path))
    print("Set best model to", model_path)

def get_best():
    p = Path("../models/best_model_pointer.txt")
    return p.read_text().strip() if p.exists() else None
