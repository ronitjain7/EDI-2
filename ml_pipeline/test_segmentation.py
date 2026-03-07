import sys
import os

sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from app.services.segmentation import save_segmentation

image_path = os.path.join("images", "ISIC_0027433.jpg")

print("="*60)
print("LESION SEGMENTATION TEST")
print("="*60)
print(f"\nImage: {image_path}")

result = save_segmentation(image_path)

print("\nResults:")
print(f"  Bounding Box:      {result['bbox']}")
print(f"  Lesion Coverage:   {result['lesion_coverage_pct']}%")
print(f"  Mask saved to:     {result['mask_path']}")
print(f"  Overlay saved to:  {result['overlay_path']}")
print(f"  Crop saved to:     {result['crop_path']}")
print("\nDone!")
print("="*60)
