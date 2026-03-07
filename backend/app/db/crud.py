"""
CRUD operations for users and scans.
"""
from __future__ import annotations
from datetime import datetime
from typing import Optional, List
from bson import ObjectId
from app.db.database import users_collection, scans_collection, fs
from app.core.security import hash_password


# ─────────────────────────── USER CRUD ──────────────────────────────

async def create_user(name: str, email: str, password: str) -> dict:
    """Create a new user. Returns the created user dict."""
    user_doc = {
        "name": name,
        "email": email,
        "hashed_password": hash_password(password),
        "created_at": datetime.utcnow(),
    }
    result = await users_collection.insert_one(user_doc)
    user_doc["_id"] = result.inserted_id
    return user_doc


async def get_user_by_email(email: str) -> dict | None:
    """Fetch a user by email."""
    return await users_collection.find_one({"email": email})


async def get_user_by_id(user_id: str) -> dict | None:
    """Fetch a user by their MongoDB ObjectId string."""
    return await users_collection.find_one({"_id": ObjectId(user_id)})


# ─────────────────────────── SCAN CRUD ──────────────────────────────

def store_image_in_gridfs(image_bytes: bytes, filename: str, content_type: str = "image/jpeg") -> str:
    """
    Store image bytes in GridFS (synchronous).
    Returns the GridFS file ObjectId as a string.
    """
    file_id = fs.put(
        image_bytes,
        filename=filename,
        content_type=content_type
    )
    return str(file_id)


def get_image_from_gridfs(file_id: str) -> Optional[bytes]:
    """Retrieve image bytes from GridFS by file_id string."""
    try:
        grid_out = fs.get(ObjectId(file_id))
        return grid_out.read()
    except Exception:
        return None


async def save_scan(
    user_id: str,
    predicted_class: str,
    cnn_confidence: float,
    risk_level: Optional[str] = None,
    risk_score: Optional[float] = None,
    attention_score: Optional[float] = None,
    lesion_coverage_pct: Optional[float] = None,
    gradcam_image_bytes: Optional[bytes] = None,  # Raw GradCAM JPEG bytes for GridFS
) -> dict:
    """Save a scan result. Only the GradCAM image is stored in GridFS."""
    # Store GradCAM in GridFS if provided
    gradcam_gridfs_id = None
    if gradcam_image_bytes:
        gradcam_gridfs_id = store_image_in_gridfs(
            gradcam_image_bytes,
            filename=f"{user_id}_gradcam.jpg",
            content_type="image/jpeg",
        )

    scan_doc = {
        "user_id": user_id,
        "uploaded_at": datetime.utcnow(),
        "predicted_class": predicted_class,
        "confidence": round(float(cnn_confidence), 4),
        "risk_level": risk_level,
        "risk_score": risk_score,
        "attention_score": attention_score,
        "lesion_coverage_pct": lesion_coverage_pct,
        "gradcam_gridfs_id": gradcam_gridfs_id,
    }
    result = await scans_collection.insert_one(scan_doc)
    scan_doc["_id"] = result.inserted_id
    scan_doc["scan_id"] = str(result.inserted_id)
    return scan_doc


async def get_scans_for_user(user_id: str, limit: int = 50, skip: int = 0) -> List[dict]:
    """Fetch all scans for a user, newest first."""
    cursor = scans_collection.find(
        {"user_id": user_id},
        sort=[("uploaded_at", -1)],
        skip=skip,
        limit=limit
    )
    scans = []
    async for doc in cursor:
        doc["scan_id"] = str(doc["_id"])
        scans.append(doc)
    return scans


async def count_scans_for_user(user_id: str) -> int:
    return await scans_collection.count_documents({"user_id": user_id})
