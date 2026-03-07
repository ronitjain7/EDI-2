import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from app.services.risk_prediction import predict_risk

def main():
    print("Testing predict_risk function...")
    
    # Sample metadata based on HAM10000_metadata_2.csv format
    sample_metadata = {
        'age': 45.0,
        'sex': 'male',
        'localization': 'back',
        'cnn_confidence': 0.85,
        'attention_score': 0.62,
        'cnn_pred_class': 'nv'  # nevus
    }
    
    print(f"\nInput metadata:")
    for key, value in sample_metadata.items():
        print(f"  {key}: {value}")
    
    try:
        result = predict_risk(sample_metadata)
        
        print(f"\nPrediction results:")
        print(f"  Risk Level: {result['risk_level']}")
        print(f"  Risk Score: {result['risk_score']:.4f}")
        
        print("\n✓ Test successful!")
        
    except Exception as e:
        print(f"\n✗ Test failed with error:")
        print(f"  {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
