"""
Unified analysis pipeline.

Runs all four stages for a single image + metadata input:
  1. CNN classification   → predicted_class, cnn_confidence
  2. GradCAM             → heatmap overlay (base64 JPEG) + attention_score
  3. Segmentation        → B&W mask (base64 JPEG) + lesion_coverage_pct
  4. Risk scoring        → risk_level, risk_score   (uses CNN outputs + user metadata)

Stages 2, 3, 4 run concurrently via asyncio.to_thread (they are CPU-bound sync functions).
Only the GradCAM image bytes are returned for database storage.
Segmentation mask is returned in-memory only (not persisted).
"""
from __future__ import annotations

import asyncio
import base64
import cv2
import numpy as np
import os
import tempfile
from dataclasses import dataclass
from typing import Optional

from app.services.prediction import predict_cnn
from app.services.explainability import generate_gradcam
from app.services.segmentation import segment_lesion
from app.services.risk_prediction import predict_risk
from app.config import IMG_SIZE


@dataclass
class AnalysisResult:
    # CNN
    predicted_class: str
    cnn_confidence: float

    # GradCAM
    gradcam_image_b64: str        # base64-encoded JPEG overlay
    gradcam_image_bytes: bytes    # raw bytes — for GridFS storage
    attention_score: float

    # Segmentation
    segmentation_mask_b64: str    # base64-encoded B&W mask JPEG
    lesion_coverage_pct: float
    bbox: tuple                   # (x, y, w, h)

    # Risk
    risk_level: str
    risk_score: float


def _encode_numpy_image_to_b64(img_array: np.ndarray) -> str:
    """Encode a numpy BGR/Gray image to base64 JPEG string."""
    success, buffer = cv2.imencode(".jpg", img_array, [cv2.IMWRITE_JPEG_QUALITY, 90])
    if not success:
        raise RuntimeError("Failed to encode image to JPEG.")
    return base64.b64encode(buffer).decode("utf-8")


def _run_gradcam(image_path: str, cnn_confidence: float, predicted_class: str, attention_score_ref: list) -> tuple[str, bytes, float]:
    """
    Synchronous wrapper: runs GradCAM and returns (b64_string, raw_bytes, attention_score).
    Reads the saved file back so we have raw bytes for GridFS.
    """
    output_path, attention_score, _ = generate_gradcam(image_path)
    attention_score_ref.append(attention_score)

    # Read the saved overlay image
    overlay_img = cv2.imread(output_path)
    if overlay_img is None:
        raise RuntimeError(f"GradCAM output not found: {output_path}")

    # Encode to base64
    b64 = _encode_numpy_image_to_b64(overlay_img)

    # Raw bytes for GridFS
    _, buf = cv2.imencode(".jpg", overlay_img, [cv2.IMWRITE_JPEG_QUALITY, 90])
    raw_bytes = buf.tobytes()

    # Clean up temp file
    try:
        os.remove(output_path)
    except Exception:
        pass

    return b64, raw_bytes, attention_score


def _run_segmentation(image_path: str) -> tuple[str, float, tuple]:
    """
    Synchronous wrapper: runs segmentation and returns (mask_b64, lesion_coverage_pct, bbox).
    """
    mask, _, bbox = segment_lesion(image_path)

    # mask is a (H, W) uint8 array — 255=lesion, 0=background
    # Already B&W — encode directly
    b64 = _encode_numpy_image_to_b64(mask)

    # Lesion coverage
    total_pixels = mask.shape[0] * mask.shape[1]
    lesion_pixels = int(np.sum(mask > 0))
    coverage_pct = round(lesion_pixels / total_pixels * 100, 2)

    return b64, coverage_pct, bbox


def _run_risk(
    cnn_confidence: float,
    attention_score: float,
    predicted_class: str,
    age: Optional[int],
    sex: Optional[str],
    localization: Optional[str],
) -> tuple[str, float]:
    """
    Synchronous wrapper: builds metadata dict and runs risk prediction.
    Returns (risk_level, risk_score).
    """
    metadata = {
        "age": age if age is not None else 45,
        "sex": sex if sex else "unknown",
        "localization": localization if localization else "back",
        "cnn_confidence": cnn_confidence,
        "attention_score": attention_score,
        "cnn_pred_class": predicted_class,
    }
    result = predict_risk(metadata)
    return result["risk_level"], result["risk_score"]


async def run_full_analysis(
    image_path: str,
    age: Optional[int] = None,
    sex: Optional[str] = None,
    localization: Optional[str] = None,
) -> AnalysisResult:
    """
    Orchestrates the full analysis pipeline.

    Args:
        image_path:   Path to the uploaded image (temp file, will be cleaned up by caller).
        age:          Patient age (optional).
        sex:          Patient sex — 'male', 'female', or None.
        localization: Body part (e.g. 'back', 'abdomen').

    Returns:
        AnalysisResult dataclass with all outputs.
    """
    # ── Stage 1: CNN classification (fast, sequential — other stages need its output) ──
    predicted_class, cnn_confidence = predict_cnn(image_path)

    # ── Stages 2 & 3: GradCAM + Segmentation run in parallel threads ──
    # Note: risk scoring (stage 4) needs attention_score from GradCAM, so it runs after.
    gradcam_result, segmentation_result = await asyncio.gather(
        asyncio.to_thread(_run_gradcam, image_path, cnn_confidence, predicted_class, []),
        asyncio.to_thread(_run_segmentation, image_path),
    )

    gradcam_b64, gradcam_bytes, attention_score = gradcam_result
    seg_b64, coverage_pct, bbox = segmentation_result

    # ── Stage 4: Risk scoring (uses GradCAM attention_score) ──
    risk_level, risk_score = await asyncio.to_thread(
        _run_risk, cnn_confidence, attention_score, predicted_class, age, sex, localization
    )

    return AnalysisResult(
        predicted_class=predicted_class,
        cnn_confidence=round(cnn_confidence, 4),
        gradcam_image_b64=gradcam_b64,
        gradcam_image_bytes=gradcam_bytes,
        attention_score=round(attention_score, 4),
        segmentation_mask_b64=seg_b64,
        lesion_coverage_pct=coverage_pct,
        bbox=bbox,
        risk_level=risk_level,
        risk_score=round(risk_score, 4),
    )
