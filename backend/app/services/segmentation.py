import cv2
import numpy as np
import os
from app.config import OUTPUTS_DIR

def segment_lesion(image_path):
    """
    Segments the lesion using GrabCut initialized from the image center.
    Dermatoscopy images always have the lesion centered, so a center
    rectangle seed gives precise lesion segmentation without picking up
    the dark vignette borders.

    Args:
        image_path: Path to the input skin lesion image

    Returns:
        mask:        Binary numpy array (H, W) - 255 = lesion, 0 = background
        cropped_img: BGR image tightly cropped around the lesion bounding box
        bbox:        (x, y, w, h) bounding box of the lesion
    """
    img = cv2.imread(image_path)
    if img is None:
        raise ValueError(f"Could not read image: {image_path}")

    original = img.copy()
    h, w = img.shape[:2]

    # --- GrabCut with center-rectangle seed ---
    # Initialize: use the central 60% of the image as the foreground hint
    margin_x = int(w * 0.20)
    margin_y = int(h * 0.20)
    rect = (margin_x, margin_y, w - 2 * margin_x, h - 2 * margin_y)  # (x,y,width,height)

    bgd_model = np.zeros((1, 65), np.float64)
    fgd_model = np.zeros((1, 65), np.float64)
    gc_mask = np.zeros((h, w), np.uint8)

    try:
        cv2.grabCut(img, gc_mask, rect, bgd_model, fgd_model, 5, cv2.GC_INIT_WITH_RECT)
        # Pixels marked as definite or probable foreground
        fg_mask = np.where((gc_mask == cv2.GC_FGD) | (gc_mask == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
    except Exception:
        # Fallback to center crop mask if GrabCut fails
        fg_mask = np.zeros((h, w), dtype=np.uint8)
        fg_mask[margin_y:h-margin_y, margin_x:w-margin_x] = 255

    # Morphological cleanup: close small holes, remove noise
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))
    fg_mask = cv2.morphologyEx(fg_mask, cv2.MORPH_CLOSE, kernel, iterations=3)
    fg_mask = cv2.morphologyEx(fg_mask, cv2.MORPH_OPEN,  kernel, iterations=1)

    # Keep only the LARGEST single contour → the main lesion
    contours, _ = cv2.findContours(fg_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if contours:
        largest = max(contours, key=cv2.contourArea)
        # Apply convex hull for a clean, smooth boundary
        hull = cv2.convexHull(largest)
        clean_mask = np.zeros((h, w), dtype=np.uint8)
        cv2.drawContours(clean_mask, [hull], -1, 255, cv2.FILLED)
        x, y, bw, bh = cv2.boundingRect(hull)
        bbox = (x, y, bw, bh)
    else:
        # Final fallback: center region
        clean_mask = fg_mask
        bbox = (margin_x, margin_y, w - 2*margin_x, h - 2*margin_y)

    x, y, bw, bh = bbox
    cropped_img = original[y:y+bh, x:x+bw]

    return clean_mask, cropped_img, bbox




def save_segmentation(image_path):
    """
    Segments lesion and saves 3 output images:
    - segmentation_mask_<name>.jpg   : Binary mask (white=lesion)
    - segmentation_overlay_<name>.jpg: Original with lesion boundary overlay
    - segmentation_crop_<name>.jpg   : Tightly cropped lesion region

    Args:
        image_path: Path to input image

    Returns:
        dict with paths to all 3 saved images and the bbox
    """
    mask, cropped, bbox = segment_lesion(image_path)

    original = cv2.imread(image_path)
    filename = os.path.splitext(os.path.basename(image_path))[0]

    # 1. Save binary mask
    mask_path = os.path.join(OUTPUTS_DIR, f"segmentation_mask_{filename}.jpg")
    cv2.imwrite(mask_path, mask)

    # 2. Save overlay (green contour on original)
    overlay = original.copy()
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    cv2.drawContours(overlay, contours, -1, (0, 255, 0), 3)
    x, y, bw, bh = bbox
    cv2.rectangle(overlay, (x, y), (x+bw, y+bh), (0, 0, 255), 2)
    overlay_path = os.path.join(OUTPUTS_DIR, f"segmentation_overlay_{filename}.jpg")
    cv2.imwrite(overlay_path, overlay)

    # 3. Save cropped lesion
    crop_path = os.path.join(OUTPUTS_DIR, f"segmentation_crop_{filename}.jpg")
    cv2.imwrite(crop_path, cropped)

    # Compute lesion coverage percent
    total_pixels = mask.shape[0] * mask.shape[1]
    lesion_pixels = int(np.sum(mask > 0))
    coverage_pct = round(lesion_pixels / total_pixels * 100, 2)

    return {
        "mask_path": mask_path,
        "overlay_path": overlay_path,
        "crop_path": crop_path,
        "bbox": bbox,
        "lesion_coverage_pct": coverage_pct
    }
