import sys
import os
import shutil

# Add project root to path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from app.services.model_loader import load_models
from app.services.explainability import generate_gradcam
from app.config import OUTPUTS_DIR

def main():
    print("Loading models...")
    load_models()
    
    # Use sample.jpg or find an image from PH2
    sample_path = os.path.join(os.path.dirname(__file__), "sample.jpg")
    
    if not os.path.exists(sample_path):
        print(f"Sample image not found at {sample_path}")
        # Try to find a PH2 image
        ph2_path = os.path.join(os.path.dirname(__file__), "PH2Dataset", "PH2 Dataset images")
        if os.path.exists(ph2_path):
            # Get first available image
            for folder in os.listdir(ph2_path):
                img_folder = os.path.join(ph2_path, folder, f"{folder}_Dermoscopic_Image")
                if os.path.exists(img_folder):
                    for img_file in os.listdir(img_folder):
                        if img_file.lower().endswith(('.bmp', '.jpg', '.png')):
                            sample_path = os.path.join(img_folder, img_file)
                            print(f"Using PH2 image: {sample_path}")
                            break
                    break
    
    if not os.path.exists(sample_path):
        print("No image found!")
        return
    
    print(f"Generating GradCAM for: {sample_path}")
    gradcam_path, attention_score, heatmap = generate_gradcam(sample_path)
    
    print(f"GradCAM generated: {gradcam_path}")
    print(f"Attention score: {attention_score}")
    
    # Rename to pranav2.jpg
    dest_path = os.path.join(OUTPUTS_DIR, "pranav2.jpg")
    if os.path.exists(dest_path):
        os.remove(dest_path)
    shutil.copy(gradcam_path, dest_path)
    
    print(f"Saved as: {dest_path}")

if __name__ == "__main__":
    main()
