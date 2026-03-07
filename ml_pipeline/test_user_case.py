import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from app.services.risk_prediction import predict_risk

# Your specified input
test_metadata = {
    'age': 70.0,
    'sex': 'male',  # Default (not specified)
    'localization': 'back',  # Default (not specified)
    'cnn_confidence': 0.9,
    'attention_score': 0.8,
    'cnn_pred_class': 'mel'  # Melanoma
}

print("="*70)
print("RISK PREDICTION TEST")
print("="*70)
print("\nInput:")
print(f"  Diagnosis: {test_metadata['cnn_pred_class']} (melanoma)")
print(f"  Age: {test_metadata['age']:.0f}")
print(f"  CNN Confidence: {test_metadata['cnn_confidence']}")
print(f"  Attention Score: {test_metadata['attention_score']}")
print(f"  Sex: {test_metadata['sex']} (default)")
print(f"  Localization: {test_metadata['localization']} (default)")

result = predict_risk(test_metadata)

print("\n" + "="*70)
print("RESULT:")
print("="*70)
print(f"  Risk Level: {result['risk_level']}")
print(f"  Risk Score: {result['risk_score']:.4f}")
print("="*70)

# Interpretation
if result['risk_level'] == 'High':
    print("\n⚠️  HIGH RISK")
    print("   → Immediate medical attention strongly recommended")
elif result['risk_level'] == 'Medium':
    print("\n⚡ MEDIUM RISK")
    print("   → Follow-up and monitoring recommended")
else:
    print("\n✓ LOW RISK")
    print("   → Routine monitoring sufficient")
