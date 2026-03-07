"""
Scan history routes — requires authentication.
GET  /users/me/scans       → list all past scans for the logged-in user
GET  /users/me/scans/{id}  → get a specific scan
GET  /users/me/scans/{id}/image → retrieve the original uploaded image
"""
from fastapi import APIRouter, HTTPException, Depends, Response
from app.core.dependencies import get_current_user
from app.db.crud import get_scans_for_user, count_scans_for_user, get_image_from_gridfs
from app.db.models import ScanListResponse, ScanHistoryItem, ScanResult
from app.db.database import scans_collection
from bson import ObjectId

router = APIRouter(prefix="/users/me", tags=["Scan History"])


@router.get("/scans", response_model=ScanListResponse)
async def list_scans(
    limit: int = 20,
    skip: int = 0,
    current_user: dict = Depends(get_current_user),
):
    """
    Returns the authenticated user's scan history, newest first.
    Supports pagination via `limit` and `skip` query params.
    """
    user_id = str(current_user["_id"])
    scans = await get_scans_for_user(user_id, limit=limit, skip=skip)
    total = await count_scans_for_user(user_id)

    items = [
        ScanHistoryItem(
            scan_id=s["scan_id"],
            uploaded_at=s["uploaded_at"],
            predicted_class=s["predicted_class"],
            confidence=s["confidence"],
            risk_level=s.get("risk_level"),
        )
        for s in scans
    ]

    return ScanListResponse(total=total, scans=items)


@router.get("/scans/{scan_id}", response_model=ScanResult)
async def get_scan_detail(
    scan_id: str,
    current_user: dict = Depends(get_current_user),
):
    """Get full details of a specific scan."""
    try:
        oid = ObjectId(scan_id)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid scan ID format.")

    scan = await scans_collection.find_one({"_id": oid})
    if not scan:
        raise HTTPException(status_code=404, detail="Scan not found.")

    # Ensure the scan belongs to the requesting user
    if scan["user_id"] != str(current_user["_id"]):
        raise HTTPException(status_code=403, detail="Not your scan.")

    return ScanResult(
        scan_id=str(scan["_id"]),
        user_id=scan["user_id"],
        uploaded_at=scan["uploaded_at"],
        predicted_class=scan["predicted_class"],
        confidence=scan["confidence"],
        risk_level=scan.get("risk_level"),
        image_gridfs_id=scan.get("image_gridfs_id"),
        gradcam_gridfs_id=scan.get("gradcam_gridfs_id"),
    )


@router.get("/scans/{scan_id}/image")
async def get_scan_image(
    scan_id: str,
    current_user: dict = Depends(get_current_user),
):
    """
    Retrieve the original uploaded image for a scan as binary JPEG.
    """
    try:
        oid = ObjectId(scan_id)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid scan ID format.")

    scan = await scans_collection.find_one({"_id": oid})
    if not scan:
        raise HTTPException(status_code=404, detail="Scan not found.")

    if scan["user_id"] != str(current_user["_id"]):
        raise HTTPException(status_code=403, detail="Not your scan.")

    image_id = scan.get("image_gridfs_id")
    if not image_id:
        raise HTTPException(status_code=404, detail="No image stored for this scan.")

    image_bytes = get_image_from_gridfs(image_id)
    if not image_bytes:
        raise HTTPException(status_code=404, detail="Image not found in storage.")

    return Response(content=image_bytes, media_type="image/jpeg")
