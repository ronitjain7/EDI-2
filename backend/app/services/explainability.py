import torch
import numpy as np
import cv2
import os
from PIL import Image
from app.services.model_loader import models_store
from app.utils.gradcam_utils import GradCAM
from app.config import OUTPUTS_DIR, PH2_DATASET_DIR, DEVICE, IMG_SIZE
from app.utils.image_processing import preprocess_image

def generate_gradcam(image_path):
    """
    Generates GradCAM heatmap, overlays it, and saves the result.
    Returns: output_path, attention_score, raw_heatmap
    """
    model = models_store.get('cnn_model')
    if not model:
        raise RuntimeError("Model not loaded")

    # Initialize GradCAM on the final convolutional layer
    # ResNet50: layer4
    grad_cam = GradCAM(model=model, target_layer=model.layer4)
    
    # Preprocess image
    img_tensor = preprocess_image(image_path)
    
    # Generate heatmap
    # Pass class_idx=None to use predicted class
    heatmap = grad_cam(img_tensor) # (224, 224)
    
    # Load original image for overlay
    original_img = cv2.imread(image_path)
    if original_img is None:
         raise ValueError(f"Could not read image: {image_path}")
         
    original_img = cv2.resize(original_img, IMG_SIZE)
    original_img = np.float32(original_img) / 255.0
    
    # Create overlay
    heatmap_colored = cv2.applyColorMap(np.uint8(255 * heatmap), cv2.COLORMAP_JET)
    heatmap_colored = np.float32(heatmap_colored) / 255.0
    
    # Superimpose
    overlay = 0.6 * heatmap_colored + 0.4 * original_img
    overlay = overlay / (np.max(overlay) + 1e-7)
    
    # Save output
    filename = os.path.basename(image_path)
    output_filename = f"gradcam_{filename}"
    output_path = os.path.join(OUTPUTS_DIR, output_filename)
    
    cv2.imwrite(output_path, np.uint8(255 * overlay))
    
    # Calculate attention score (mean intensity)
    attention_score = float(np.mean(heatmap))
    
    return output_path, attention_score, heatmap.tolist() # Return list for JSON serialization

