import joblib
import os
import sys

sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from app.config import FEATURES_PATH, RISK_MODEL_PATH

print("Inspecting pickle files...\n")

print(f"1. metadata_features.pkl from: {FEATURES_PATH}")
if os.path.exists(FEATURES_PATH):
    features = joblib.load(FEATURES_PATH)
    print(f"   Type: {type(features)}")
    print(f"   Content: {features}")
else:
    print("   File not found!")

print(f"\n2. metadata_risk_model.pkl from: {RISK_MODEL_PATH}")
if os.path.exists(RISK_MODEL_PATH):
    model = joblib.load(RISK_MODEL_PATH)
    print(f"   Type: {type(model)}")
    print(f"   Model: {model}")
else:
    print("   File not found!")
