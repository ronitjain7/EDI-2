import torch
import torch.nn.functional as F
from app.services.model_loader import models_store
from app.utils.image_processing import preprocess_image
from app.config import DEVICE

def predict_cnn(image_path):
    """
    Runs inference on the image using the loaded CNN model.
    Returns the predicted class and confidence score.
    """
    model = models_store.get('cnn_model')
    le = models_store.get('label_encoder')
    
    if not model or not le:
        raise RuntimeError("Models not loaded. Call load_models() first.")
    
    # Preprocess
    img_tensor = preprocess_image(image_path)
    
    # Inference
    with torch.no_grad():
        outputs = model(img_tensor)
        probabilities = F.softmax(outputs, dim=1)
        
        # Get top prediction
        confidence, predicted_idx = torch.max(probabilities, 1)
        
        predicted_class_idx = predicted_idx.item()
        confidence_score = confidence.item()
        
        # Decode label
        predicted_label = le.classes_[predicted_class_idx]
        
    return predicted_label, confidence_score
