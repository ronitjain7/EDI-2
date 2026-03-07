import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from app.services.model_loader import load_models
from app.services.explainability import generate_gradcam

# Load models
print("Loading models...")
load_models()

# Randomly selected image
image_name = "ISIC_0032304.jpg"
image_path = os.path.join("images", image_name)

print(f"\nRunning GradCAM on: {image_name}")
print(f"Image path: {image_path}")
print("="*60)

if not os.path.exists(image_path):
    print(f"ERROR: Image not found at {image_path}")
    sys.exit(1)

try:
    gradcam_path, attention_score, heatmap = generate_gradcam(image_path)

    print(f"\nGradCAM Results:")
    print(f"  Attention Score: {attention_score:.4f}")
    print(f"  Output saved to: {gradcam_path}")
    print(f"  Heatmap shape: {len(heatmap)} x {len(heatmap[0])}")
    print("\nDone!")

except Exception as e:
    print(f"\nError: {e}")
    import traceback
    traceback.print_exc()
