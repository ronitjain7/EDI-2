import asyncio
import sys
import os
import tempfile
from contextlib import asynccontextmanager
from typing import Optional

# ───────────── Path Fix ─────────────
# main.py is at backend/app/main.py.
# Insert backend/ into sys.path so `from app.xxx` imports resolve correctly
# regardless of where uvicorn is launched from.
_BACKEND_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # .../backend/
if _BACKEND_DIR not in sys.path:
    sys.path.insert(0, _BACKEND_DIR)
_PROJECT_ROOT = os.path.dirname(_BACKEND_DIR)  # .../HAM10000/

# ───────────── Windows Fix for Motor SSL ─────────────
if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

# ───────────── FastAPI Imports ─────────────
from fastapi import (
    FastAPI,
    UploadFile,
    File,
    Form,
    Depends,
    HTTPException,
)
from fastapi.middleware.cors import CORSMiddleware

# ───────────── Internal Imports ─────────────
from app.services.model_loader import load_models
from app.services.prediction import predict_cnn
from app.services.pipeline import run_full_analysis
from app.db.database import init_db
from app.db.crud import save_scan
from app.db.models import AnalysisResponse
from app.core.dependencies import get_current_user
from app.routes import auth as auth_router
from app.routes import scans as scans_router


# ─────────────────────────── Lifespan ───────────────────────────
@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Starting up... Loading models.")

    try:
        load_models()
        print("Models loaded successfully.")
    except Exception as e:
        print(f"Model loading failed: {e}")

    print("Initializing database indexes...")
    try:
        await init_db()
        print("Database initialized successfully.")
    except Exception as e:
        print(f"DB init warning: {e}")

    yield
    print("Shutting down...")


# ─────────────────────────── App Init ───────────────────────────
app = FastAPI(
    title="Skin Lesion AI Backend",
    description="Unified pipeline: CNN + GradCAM + Segmentation + Risk Scoring",
    version="2.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─────────────────────────── Routers ────────────────────────────────
app.include_router(auth_router.router)
app.include_router(scans_router.router)


# ─────────────────────────── Health Check ───────────────────────────
@app.get("/")
def read_root():
    return {
        "status": "online",
        "message": "Skin Lesion AI Backend v2.0",
        "endpoints": {
            "signup": "POST /auth/signup",
            "login": "POST /auth/login",
            "analyze": "POST /analyze",
            "history": "GET /users/me/scans",
            "docs": "GET /docs",
        },
    }


# ─────────────────────────── Unified Pipeline ───────────────────────
@app.post("/analyze", response_model=AnalysisResponse)
async def analyze(
    file: UploadFile = File(...),
    age: Optional[int] = Form(None),
    sex: Optional[str] = Form(None),
    localization: Optional[str] = Form(None),
    current_user: dict = Depends(get_current_user),
):
    image_bytes = await file.read()
    suffix = os.path.splitext(file.filename or "upload.jpg")[1] or ".jpg"

    with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as tmp:
        tmp.write(image_bytes)
        tmp_path = tmp.name

    try:
        result = await run_full_analysis(
            image_path=tmp_path,
            age=age,
            sex=sex,
            localization=localization,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {e}")
    finally:
        try:
            os.unlink(tmp_path)
        except Exception:
            pass

    # Save GradCAM image only
    user_id = str(current_user["_id"])
    try:
        scan = await save_scan(
            user_id=user_id,
            predicted_class=result.predicted_class,
            cnn_confidence=result.cnn_confidence,
            risk_level=result.risk_level,
            risk_score=result.risk_score,
            attention_score=result.attention_score,
            lesion_coverage_pct=result.lesion_coverage_pct,
            gradcam_image_bytes=result.gradcam_image_bytes,
        )
        scan_id = str(scan["_id"])
    except Exception as e:
        print(f"Warning: Failed to save scan to DB: {e}")
        scan_id = "unsaved"

    return AnalysisResponse(
        scan_id=scan_id,
        predicted_class=result.predicted_class,
        cnn_confidence=result.cnn_confidence,
        gradcam_image_b64=result.gradcam_image_b64,
        attention_score=result.attention_score,
        segmentation_mask_b64=result.segmentation_mask_b64,
        lesion_coverage_pct=result.lesion_coverage_pct,
        risk_level=result.risk_level,
        risk_score=result.risk_score,
    )


# ─────────────────────────── Test (no auth) ─────────────────────────
@app.get("/predict_test")
def test_prediction():
    sample_path = os.path.join(_PROJECT_ROOT, "sample.jpg")

    if not os.path.exists(sample_path):
        raise HTTPException(status_code=404, detail="sample.jpg not found.")

    try:
        label, confidence = predict_cnn(sample_path)
        return {
            "predicted_class": label,
            "confidence": round(confidence, 4),
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ─────────────────────────── Explainability ─────────────────────────
@app.get("/explain/{image_name}")
def explain_image(image_name: str):

    if image_name == "sample":
        image_path = os.path.join(_PROJECT_ROOT, "sample.jpg")
    else:
        base_name = os.path.splitext(image_name)[0]
        ph2_img_path = os.path.join(
            _PROJECT_ROOT,
            "PH2Dataset",
            "PH2 Dataset images",
            base_name,
            f"{base_name}_Dermoscopic_Image",
            f"{base_name}.bmp",
        )

        if not os.path.exists(ph2_img_path):
            raise HTTPException(status_code=404, detail="Image not found")

        image_path = ph2_img_path

    try:
        from app.services.explainability import generate_gradcam

        gradcam_path, attention, _ = generate_gradcam(image_path)
        return {
            "gradcam_path": gradcam_path,
            "attention_score": attention,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))