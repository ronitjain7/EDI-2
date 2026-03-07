import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from app.services.risk_prediction import predict_risk

print("="*70)
print("RISK PREDICTION TEST")
print("="*70)

# Your input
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
print(f"  Diagnosis: {test_input['cnn_pred_class']} (vascular lesion)")

result = predict_risk(test_input)

print("\n" + "="*70)
print("RESULT:")
print("="*70)
print(f"  Risk Level: {result['risk_level']}")
print(f"  Risk Score: {result['risk_score']:.4f}")

# Interpretation
print("\nInterpretation:")
if result['risk_level'] == 'High':
    print("  HIGH RISK - Immediate medical attention recommended")
elif result['risk_level'] == 'Medium':
    print("  MEDIUM RISK - Follow-up consultation recommended")
else:
    print("  LOW RISK - Routine monitoring sufficient")

print("="*70)
