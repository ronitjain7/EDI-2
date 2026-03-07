import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from app.services.risk_prediction import predict_risk

def main():
    print("Testing predict_risk with melanoma case...")
    
    # High-risk case: melanoma in elderly patient
    test_metadata = {
        'age': 70.0,
        'sex': 'male',  # Default
        'localization': 'back',  # Default
        'cnn_confidence': 0.9,
        'attention_score': 0.8,
        'cnn_pred_class': 'mel'  # Melanoma - high risk
    }
    
    print(f"\nInput metadata:")
    for key, value in test_metadata.items():
        print(f"  {key}: {value}")
    
    try:
        result = predict_risk(test_metadata)
        
        print(f"\n{'='*50}")
        print(f"PREDICTION RESULTS:")
        print(f"{'='*50}")
        print(f"  Risk Level: {result['risk_level']}")
        print(f"  Risk Score: {result['risk_score']:.4f}")
        print(f"{'='*50}")
        
        # Interpretation
        print(f"\nInterpretation:")
        if result['risk_level'] == 'High':
            print("  ⚠️  HIGH RISK - Immediate medical attention recommended")
        elif result['risk_level'] == 'Medium':
            print("  ⚡ MEDIUM RISK - Follow-up recommended")
        else:
            print("  ✓ LOW RISK - Routine monitoring")
        
    except Exception as e:
        print(f"\n✗ Test failed with error:")
        print(f"  {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
