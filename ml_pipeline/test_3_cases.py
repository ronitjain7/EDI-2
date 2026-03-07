import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from app.services.risk_prediction import predict_risk

# Test 3 different cases
test_cases = [
    {
        'name': 'Case 1: Melanoma LOW confidence',
        'data': {'age': 25.0, 'sex': 'female', 'localization': 'face', 
                 'cnn_confidence': 0.4, 'attention_score': 0.3, 'cnn_pred_class': 'mel'}
    },
    {
        'name': 'Case 2: Benign nevus LOW confidence',  
        'data': {'age': 50.0, 'sex': 'female', 'localization': 'lower extremity',
                 'cnn_confidence': 0.4, 'attention_score': 0.2, 'cnn_pred_class': 'nv'}
    },
    {
        'name': 'Case 3: BCC medium confidence',
        'data': {'age': 60.0, 'sex': 'male', 'localization': 'face',
                 'cnn_confidence': 0.65, 'attention_score': 0.5, 'cnn_pred_class': 'bcc'}
    }
]

print("\nRISK PREDICTION TEST RESULTS")
print("="*70)

for case in test_cases:
    result = predict_risk(case['data'])
    print(f"\n{case['name']}")
    print(f"  Input: dx={case['data']['cnn_pred_class']}, age={case['data']['age']:.0f}, conf={case['data']['cnn_confidence']}, attn={case['data']['attention_score']}")
    print(f"  → Risk Level: {result['risk_level']}, Risk Score: {result['risk_score']:.4f}")

print("\n" + "="*70)
