import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from app.services.risk_prediction import predict_risk

print("="*70)
print("RISK PREDICTION DEMONSTRATION")
print("="*70)

# Test Case 1: High Risk - Melanoma
print("\n" + "="*70)
print("TEST CASE 1: Elderly patient with melanoma")
print("="*70)
case1 = {
    'age': 68.0,
    'sex': 'female',
    'localization': 'scalp',
    'cnn_confidence': 0.87,
    'attention_score': 0.75,
    'cnn_pred_class': 'mel'
}
print("Input:")
print(f"  Age: {case1['age']:.0f}, Sex: {case1['sex']}, Location: {case1['localization']}")
print(f"  Diagnosis: {case1['cnn_pred_class']} (melanoma)")
print(f"  CNN Confidence: {case1['cnn_confidence']:.2f}, Attention: {case1['attention_score']:.2f}")

result1 = predict_risk(case1)
print(f"\n→ Risk Level: {result1['risk_level']}")
print(f"→ Risk Score: {result1['risk_score']:.4f}")
print(f"→ Recommendation: Immediate medical attention required!")

# Test Case 2: Medium Risk - BCC with medium confidence
print("\n" + "="*70)
print("TEST CASE 2: Middle-aged patient with basal cell carcinoma")
print("="*70)
case2 = {
    'age': 52.0,
    'sex': 'male',
    'localization': 'face',
    'cnn_confidence': 0.72,
    'attention_score': 0.68,
    'cnn_pred_class': 'bcc'
}
print("Input:")
print(f"  Age: {case2['age']:.0f}, Sex: {case2['sex']}, Location: {case2['localization']}")
print(f"  Diagnosis: {case2['cnn_pred_class']} (basal cell carcinoma)")
print(f"  CNN Confidence: {case2['cnn_confidence']:.2f}, Attention: {case2['attention_score']:.2f}")

result2 = predict_risk(case2)
print(f"\n→ Risk Level: {result2['risk_level']}")
print(f"→ Risk Score: {result2['risk_score']:.4f}")
print(f"→ Recommendation: Follow-up consultation recommended")

# Test Case 3: Low Risk - Benign nevus with high confidence
print("\n" + "="*70)
print("TEST CASE 3: Young patient with benign nevus")
print("="*70)
case3 = {
    'age': 28.0,
    'sex': 'female',
    'localization': 'back',
    'cnn_confidence': 0.94,
    'attention_score': 0.82,
    'cnn_pred_class': 'nv'
}
print("Input:")
print(f"  Age: {case3['age']:.0f}, Sex: {case3['sex']}, Location: {case3['localization']}")
print(f"  Diagnosis: {case3['cnn_pred_class']} (benign nevus)")
print(f"  CNN Confidence: {case3['cnn_confidence']:.2f}, Attention: {case3['attention_score']:.2f}")

result3 = predict_risk(case3)
print(f"\n→ Risk Level: {result3['risk_level']}")
print(f"→ Risk Score: {result3['risk_score']:.4f}")
print(f"→ Recommendation: Routine monitoring sufficient")

# Test Case 4: High Risk - Uncertain diagnosis (low confidence)
print("\n" + "="*70)
print("TEST CASE 4: Uncertain diagnosis - Low confidence")
print("="*70)
case4 = {
    'age': 45.0,
    'sex': 'male',
    'localization': 'trunk',
    'cnn_confidence': 0.45,
    'attention_score': 0.38,
    'cnn_pred_class': 'bkl'
}
print("Input:")
print(f"  Age: {case4['age']:.0f}, Sex: {case4['sex']}, Location: {case4['localization']}")
print(f"  Diagnosis: {case4['cnn_pred_class']} (benign keratosis)")
print(f"  CNN Confidence: {case4['cnn_confidence']:.2f} (LOW!), Attention: {case4['attention_score']:.2f}")

result4 = predict_risk(case4)
print(f"\n→ Risk Level: {result4['risk_level']}")
print(f"→ Risk Score: {result4['risk_score']:.4f}")
print(f"→ Recommendation: Further examination needed due to low confidence")

print("\n" + "="*70)
print("SUMMARY")
print("="*70)
print(f"Case 1 (Melanoma):         {result1['risk_level']} Risk ⚠️")
print(f"Case 2 (BCC):              {result2['risk_level']} Risk ⚡")
print(f"Case 3 (Benign Nevus):     {result3['risk_level']} Risk ✓")
print(f"Case 4 (Low Confidence):   {result4['risk_level']} Risk ⚠️")
print("="*70)
