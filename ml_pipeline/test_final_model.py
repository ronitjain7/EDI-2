import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

import pandas as pd
import joblib

print("="*70)
print("RISK PREDICTION TEST - USING FINAL MODEL (91.76% accuracy)")
print("="*70)

# Load FINAL model
print("\nLoading FINAL regularized model...")
model_final = joblib.load('metadata_risk_model_final.pkl')
features_final = joblib.load('metadata_features_final.pkl')
print("  Model loaded successfully!")

# Your vascular lesion case
test_input = {
    'age': 40.0,
    'sex': 'male',
    'localization': 'back',
    'cnn_confidence': 0.85,
    'attention_score': 0.75,
    'cnn_pred_class': 'vasc'  # vascular lesion
}

print("\nInput:")
print(f"  Age: {test_input['age']:.0f}")
print(f"  Sex: {test_input['sex']}")
print(f"  Localization: {test_input['localization']}")
print(f"  CNN Confidence: {test_input['cnn_confidence']}")
print(f"  Attention Score: {test_input['attention_score']}")
print(f"  Diagnosis: {test_input['cnn_pred_class']} (VASCULAR LESION)")

# Prepare input
df = pd.DataFrame([test_input])
df_encoded = pd.get_dummies(df, columns=['sex', 'localization', 'cnn_pred_class'], 
                             prefix=['sex', 'loc', 'dx'])

# Ensure all expected columns present
for col in features_final:
    if col not in df_encoded.columns:
        df_encoded[col] = 0

X = df_encoded[features_final]

# Predict
risk_class = model_final.predict(X)[0]
risk_proba = model_final.predict_proba(X)[0]
risk_score = float(max(risk_proba))

risk_levels = ['Low', 'Medium', 'High']
risk_level = risk_levels[risk_class]

print("\n" + "="*70)
print("RESULT (FINAL MODEL):")
print("="*70)
print(f"  Risk Level: {risk_level}")
print(f"  Risk Score: {risk_score:.4f}")
print(f"  Probabilities: Low={risk_proba[0]:.3f}, Med={risk_proba[1]:.3f}, High={risk_proba[2]:.3f}")

# Interpretation
print("\nInterpretation:")
if risk_level == 'High':
    print("  HIGH RISK - Immediate medical attention required!")
elif risk_level == 'Medium':
    print("  MEDIUM RISK - Follow-up consultation recommended")
else:
    print("  LOW RISK - Routine monitoring sufficient")

print("="*70)
