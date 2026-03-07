import os
import torch
from dotenv import load_dotenv

# Load .env file from project root
# config.py lives at backend/app/config.py → 3 dirname levels → HAM10000/
_HERE = os.path.abspath(__file__)                          # .../backend/app/config.py
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(_HERE)))  # .../HAM10000/
load_dotenv(os.path.join(BASE_DIR, ".env"))

# ─────────────────────────── MongoDB Config ─────────────────────────
MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
DB_NAME = os.getenv("DB_NAME", "skinlesion_db")

# ─────────────────────────── JWT Config ─────────────────────────────
JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "change-this-secret")
JWT_ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")
JWT_EXPIRE_MINUTES = int(os.getenv("JWT_EXPIRE_MINUTES", "10080"))  # 7 days default

# ─────────────────────────── Model Paths ────────────────────────────
MODEL_DIR = os.path.join(BASE_DIR, "ml_pipeline")
CNN_MODEL_PATH = os.path.join(MODEL_DIR, "skin_resnet50_focal_verified.pth")
RISK_MODEL_PATH = os.path.join(MODEL_DIR, "metadata_risk_model_final.pkl")
FEATURES_PATH = os.path.join(MODEL_DIR, "metadata_features_final.pkl")
LABEL_ENCODER_PATH = os.path.join(MODEL_DIR, "cnn_label_encoder.pkl")

# ─────────────────────────── Device Config ──────────────────────────
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

# ─────────────────────────── Image Config ───────────────────────────
IMG_SIZE = (224, 224)
NORMALIZATION_MEAN = [0.485, 0.456, 0.406]
NORMALIZATION_STD = [0.229, 0.224, 0.225]

# ─────────────────────────── Output Config ──────────────────────────
OUTPUTS_DIR = os.path.join(BASE_DIR, "outputs")
os.makedirs(OUTPUTS_DIR, exist_ok=True)

# PH2 Dataset Path
PH2_DATASET_DIR = os.path.join(BASE_DIR, "PH2Dataset", "PH2 Dataset images")
