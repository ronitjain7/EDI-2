import pandas as pd
import joblib
import os
from app.config import FEATURES_PATH, RISK_MODEL_PATH

# Load models and transformers at module level
feature_columns = None
risk_model = None

def load_risk_models():
    """Load metadata feature list and risk prediction model."""
    global feature_columns, risk_model
    
    if not os.path.exists(FEATURES_PATH):
        raise FileNotFoundError(f"Features file not found: {FEATURES_PATH}")
    if not os.path.exists(RISK_MODEL_PATH):
        raise FileNotFoundError(f"Risk model not found: {RISK_MODEL_PATH}")
    
    print(f"Loading feature columns from {FEATURES_PATH}")
    feature_columns = joblib.load(FEATURES_PATH)
    
    print(f"Loading risk model from {RISK_MODEL_PATH}")
    risk_model = joblib.load(RISK_MODEL_PATH)
    
    print(f"Risk prediction models loaded successfully")
    print(f"Expected features: {feature_columns}")

def predict_risk(metadata):
    """
    Predict risk level and score from patient metadata.
    
    Args:
        metadata: dict containing:
            - age: int or float
            - sex: str ('male' or 'female')
            - localization: str (body part, e.g., 'back', 'abdomen', etc.)
            - cnn_confidence: float (0-1)
            - attention_score: float (0-1) 
            - cnn_pred_class: str (predicted diagnosis, e.g., 'nv', 'mel', 'bkl', etc.)
    
    Returns:
        dict containing:
            - risk_level: str ('Low', 'Medium', 'High')
            - risk_score: float (0-1)
    """
    global feature_columns, risk_model
    
    # Load models if not already loaded
    if feature_columns is None or risk_model is None:
        load_risk_models()
    
    # Create dataframe from metadata - start with raw input
    df = pd.DataFrame([metadata])
    
    # Apply one-hot encoding for categorical columns
    # Get dummies for sex, localization, and cnn_pred_class
    df_encoded = pd.get_dummies(df, columns=['sex', 'localization', 'cnn_pred_class'], prefix=['sex', 'loc', 'dx'])
    
    # Ensure all expected columns are present (add missing ones with value 0)
    for col in feature_columns:
        if col not in df_encoded.columns:
            df_encoded[col] = 0
    
    # Select only the columns needed by the model (in correct order)
    X = df_encoded[feature_columns]
    
    # Predict using metadata_risk_model.pkl
    risk_probability = risk_model.predict_proba(X)[0]
    risk_score = float(max(risk_probability))  # Confidence of prediction
    risk_class = int(risk_model.predict(X)[0])
    
    # Map risk class to level
    risk_levels = ['Low', 'Medium', 'High']
    risk_level = risk_levels[risk_class] if risk_class < len(risk_levels) else 'Unknown'
    
    return {
        'risk_level': risk_level,
        'risk_score': risk_score
    }
