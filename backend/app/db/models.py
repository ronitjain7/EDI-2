"""
Pydantic models for request/response validation.
"""
from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime


# ─────────────────────────── AUTH MODELS ────────────────────────────

class UserSignup(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    email: EmailStr
    password: str = Field(..., min_length=6)


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserOut(BaseModel):
    id: str
    name: str
    email: str
    created_at: datetime


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


# ─────────────────────────── SCAN MODELS ────────────────────────────

class ScanResult(BaseModel):
    """Returned when a scan is saved."""
    scan_id: str
    user_id: str
    uploaded_at: datetime
    predicted_class: str
    confidence: float
    risk_level: Optional[str] = None
    risk_score: Optional[float] = None
    attention_score: Optional[float] = None
    lesion_coverage_pct: Optional[float] = None
    gradcam_gridfs_id: Optional[str] = None


class AnalysisResponse(BaseModel):
    """
    Full response from POST /analyze.
    Contains all pipeline outputs; only gradcam is persisted in DB.
    """
    scan_id: str
    # CNN
    predicted_class: str
    cnn_confidence: float
    # GradCAM
    gradcam_image_b64: str        # base64 JPEG — display directly in <img> tag
    attention_score: float
    # Segmentation (in-memory only, not stored in DB)
    segmentation_mask_b64: str    # base64 JPEG B&W mask
    lesion_coverage_pct: float
    # Risk
    risk_level: str
    risk_score: float


class ScanHistoryItem(BaseModel):
    """Lightweight item for history listing."""
    scan_id: str
    uploaded_at: datetime
    predicted_class: str
    confidence: float
    risk_level: Optional[str] = None


class ScanListResponse(BaseModel):
    total: int
    scans: List[ScanHistoryItem]


# ─────────────────────────── PREDICT REQUEST ────────────────────────

class PredictRequest(BaseModel):
    """Optional metadata sent alongside image upload."""
    age: Optional[int] = None
    sex: Optional[str] = None          # 'male' | 'female' | 'unknown'
    localization: Optional[str] = None  # body part
