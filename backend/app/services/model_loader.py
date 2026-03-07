import joblib
import torch
import torch.nn as nn
from torchvision import models
import os
import sys
from app.config import (
    CNN_MODEL_PATH, RISK_MODEL_PATH, FEATURES_PATH, 
    LABEL_ENCODER_PATH, DEVICE
)

# Global model store
models_store = {}

def verify_files():
    """Checks if all required model files exist."""
    missing = []
    for path in [CNN_MODEL_PATH, RISK_MODEL_PATH, FEATURES_PATH, LABEL_ENCODER_PATH]:
        if not os.path.exists(path):
            missing.append(path)
    if missing:
        raise FileNotFoundError(f"Missing model files: {missing}")
    print("All model files verified.")

def load_label_encoder():
    """Loads the label encoder to get class names."""
    print(f"Loading label encoder from {LABEL_ENCODER_PATH}...")
    # Use joblib as standard for sklearn models/objects
    le = joblib.load(LABEL_ENCODER_PATH)
             
    print(f"Label encoder loaded. Classes: {le.classes_}")
    return le

def load_cnn_model(num_classes):
    """Loads the ResNet50 model with modified final layer."""
    print(f"Loading CNN model from {CNN_MODEL_PATH}...")
    
    # Initialize basic ResNet50
    model = models.resnet50(weights=None)  # No need for ImageNet weights; we load our custom state dict below
    
    # Modify the final layer to match the number of classes
    num_ftrs = model.fc.in_features
    model.fc = nn.Linear(num_ftrs, num_classes)
    
    # Load state dict
    # map_location needed if loading on CPU a model trained on GPU
    state_dict = torch.load(CNN_MODEL_PATH, map_location=DEVICE)
    model.load_state_dict(state_dict)
    
    model = model.to(DEVICE)
    model.eval() # Set to evaluation mode
    print(f"CNN model loaded on {DEVICE}.")
    return model

def load_sklearn_model(path, name):
    print(f"Loading {name} from {path}...")
    # Use joblib as standard for sklearn models/objects
    model = joblib.load(path)
    print(f"{name} loaded.")
    return model

def load_models():
    """
    Main function to load all models into the global store.
    Should be called at startup.
    """
    try:
        verify_files()
        
        # 1. Load Label Encoder first to get num_classes
        le = load_label_encoder()
        models_store['label_encoder'] = le
        
        # 2. Load CNN Model
        num_classes = len(le.classes_)
        cnn_model = load_cnn_model(num_classes)
        models_store['cnn_model'] = cnn_model
        
        # 3. Load Risk Model & Features
        models_store['risk_model'] = load_sklearn_model(RISK_MODEL_PATH, "Risk Model")
        models_store['features'] = load_sklearn_model(FEATURES_PATH, "Metadata Features")
        
        print("All models loaded successfully.")
        
    except Exception as e:
        print(f"CRITICAL ERROR: Failed to load models. {e}")
        # In production, we might want to exit. For now, re-raise.
        raise e
