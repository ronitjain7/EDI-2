"""
Auth routes: /auth/signup and /auth/login
"""
from fastapi import APIRouter, HTTPException, status, Depends
from app.db.models import UserSignup, UserLogin, UserOut, Token
from app.db.crud import create_user, get_user_by_email
from app.core.security import verify_password, create_access_token
from app.core.dependencies import get_current_user as get_current_user_dep
from bson import ObjectId

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/signup", response_model=Token, status_code=status.HTTP_201_CREATED)
async def signup(payload: UserSignup):
    """
    Register a new user.
    Returns a JWT token on success.
    """
    # Check if email already exists
    existing = await get_user_by_email(payload.email)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="An account with this email already exists.",
        )

    # Create user in MongoDB
    user = await create_user(
        name=payload.name,
        email=payload.email,
        password=payload.password,
    )

    user_id = str(user["_id"])
    token = create_access_token(user_id=user_id, email=user["email"])

    return Token(access_token=token)


@router.post("/login", response_model=Token)
async def login(payload: UserLogin):
    """
    Authenticate an existing user.
    Returns a JWT token on success.
    """
    user = await get_user_by_email(payload.email)

    if not user or not verify_password(payload.password, user["hashed_password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password.",
        )

    user_id = str(user["_id"])
    token = create_access_token(user_id=user_id, email=user["email"])

    return Token(access_token=token)


@router.get("/me", response_model=UserOut)
async def get_me(current_user: dict = Depends(get_current_user_dep)):
    """Get the currently authenticated user's profile."""
    return UserOut(
        id=str(current_user["_id"]),
        name=current_user["name"],
        email=current_user["email"],
        created_at=current_user["created_at"],
    )
