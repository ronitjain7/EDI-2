import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from app.services.risk_prediction import predict_risk

def test_case(name, metadata):
    """Test a single case and display results."""
    print(f"\n{'='*60}")
    print(f"TEST CASE: {name}")
    print(f"{'='*60}")
    print("Input:")
    for key, value in metadata.items():
        print(f"  {key}: {value}")
    
    try:
        result = predict_risk(metadata)
        print(f"\nResult:")
        print(f"  Risk Level: {result['risk_level']}")
        print(f"  Risk Score: {result['risk_score']:.4f}")
    except Exception as e:
        print(f"\n✗ Error: {str(e)}")

def main():
    print("Testing predict_risk with various scenarios...")
    
    # Test Case 1: Melanoma, high confidence, elderly
    test_case("Melanoma - High Confidence - Elderly", {
        'age': 70.0,
        'sex': 'male',
        'localization': 'back',
        'cnn_confidence': 0.9,
        'attention_score': 0.8,
        'cnn_pred_class': 'mel'
    })
    
    # Test Case 2: Melanoma, LOW confidence, young
    test_case("Melanoma - Low Confidence - Young", {
        'age': 25.0,
        'sex': 'female',
        'localization': 'face',
        'cnn_confidence': 0.45,
        'attention_score': 0.3,
        'cnn_pred_class': 'mel'
    })
    
    # Test Case 3: Benign nevus, high confidence
    test_case("Benign Nevus - High Confidence", {
        'age': 35.0,
        'sex': 'male',
        'localization': 'trunk',
        'cnn_confidence': 0.95,
        'attention_score': 0.7,
        'cnn_pred_class': 'nv'
    })
    
    # Test Case 4: Benign nevus, LOW confidence
    test_case("Benign Nevus - Low Confidence", {
        'age': 50.0,
        'sex': 'female',
        'localization': 'lower extremity',
        'cnn_confidence': 0.4,
        'attention_score': 0.2,
        'cnn_pred_class': 'nv'
    })
    
    # Test Case 5: Basal Cell Carcinoma (bcc), medium confidence
    test_case("BCC - Medium Confidence", {
        'age': 60.0,
        'sex': 'male',
        'localization': 'face',
        'cnn_confidence': 0.65,
        'attention_score': 0.5,
        'cnn_pred_class': 'bcc'
    })
    
    # Test Case 6: Actinic Keratosis (akiec), elderly, low confidence
    test_case("Actinic Keratosis - Low Confidence - Elderly", {
        'age': 75.0,
        'sex': 'male',
        'localization': 'scalp',
        'cnn_confidence': 0.35,
        'attention_score': 0.25,
        'cnn_pred_class': 'akiec'
    })
    
    print(f"\n{'='*60}")
    print("All tests completed!")
    print(f"{'='*60}")

if __name__ == "__main__":
    main()
