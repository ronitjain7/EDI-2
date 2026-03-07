from PIL import Image
import torchvision.transforms as transforms
from app.config import IMG_SIZE, NORMALIZATION_MEAN, NORMALIZATION_STD, DEVICE

def get_transforms():
    """
    Returns the transformation pipeline for inference.
    """
    return transforms.Compose([
        transforms.Resize(IMG_SIZE),
        transforms.ToTensor(),
        transforms.Normalize(mean=NORMALIZATION_MEAN, std=NORMALIZATION_STD)
    ])

def preprocess_image(image_path):
    """
    Loads and preprocesses an image for the model.
    """
    try:
        image = Image.open(image_path).convert('RGB')
        transform = get_transforms()
        image_tensor = transform(image).unsqueeze(0) # Add batch dimension
        return image_tensor.to(DEVICE)
    except Exception as e:
        raise ValueError(f"Error processing image {image_path}: {str(e)}")
