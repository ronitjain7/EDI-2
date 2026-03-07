import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from app.services.model_loader import load_models
from app.services.prediction import predict_cnn

# Load models
print("Loading models...")
load_models()

# Image to test
image_name = "ISIC_0027796.jpg"
image_path = os.path.join("images", image_name)

if not os.path.exists(image_path):
    print(f"Error: Image not found at {image_path}")
    print("\nSearching for the image...")
    # Try to find it
    for root, dirs, files in os.walk("."):
        for file in files:
            if file == image_name:
                image_path = os.path.join(root, file)
                print(f"Found at: {image_path}")
                break

print(f"\nTesting CNN prediction on: {image_name}")
print("="*70)

try:
    predicted_class, confidence = predict_cnn(image_path)
    
    print(f"\nPREDICTION RESULTS:")
    print(f"  Predicted Class: {predicted_class}")
    print(f"  Confidence: {confidence:.4f} ({confidence*100:.2f}%)")
    
    # Map class codes to full names
    class_names = {
        'nv': 'Melanocytic nevus (benign)',
        'mel': 'Melanoma (malignant)',
        'bkl': 'Benign keratosis',
        'bcc': 'Basal cell carcinoma',
        'akiec': 'Actinic keratosis',
        'vasc': 'Vascular lesion',
        'df': 'Dermatofibroma'
    }
    
    full_name = class_names.get(predicted_class, 'Unknown')
    print(f"  Full Name: {full_name}")
    
    print("\n" + "="*70)
    
except Exception as e:
    print(f"\nError during prediction: {e}")
    import traceback
    traceback.print_exc()
