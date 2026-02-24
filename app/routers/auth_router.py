from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.core.security import decode_token, create_access_token,create_refresh_token
from app.repositories.user_repository import UserRepository
from app.services.user_service import UserService
from app.schemas.user_schema import UserCreate, UserLogin

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register")
def register(user: UserCreate, db: Session = Depends(get_db)):
    service = UserService(UserRepository(db))

    try:
        return service.register(user)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
    service = UserService(UserRepository(db))
    tokens = service.login(user)

    if not tokens:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    return tokens


@router.post("/refresh")
def refresh(refresh_token: str, db: Session = Depends(get_db)):

    payload = decode_token(refresh_token)

    if not payload or payload.get("type") != "refresh":
        raise HTTPException(status_code=401, detail="Invalid refresh token")

    repo = UserRepository(db)

    # Check if token exists in DB
    stored_token = repo.get_refresh_token(refresh_token)

    if not stored_token:
        raise HTTPException(status_code=401, detail="Token not recognized")

    # Delete old refresh token (rotation)
    repo.delete_refresh_token(refresh_token)

    username = payload.get("sub")
    user = repo.get_by_username(username)

    # Generate new tokens
    new_access_token = create_access_token({
        "sub": user.username,
        "role": user.role
    })

    new_refresh_token = create_refresh_token({
        "sub": user.username
    })

    repo.save_refresh_token(user.id, new_refresh_token)

    return {
        "access_token": new_access_token,
        "refresh_token": new_refresh_token,
        "token_type": "bearer"
    }

# @router.post("/logout")
# def logout(refresh_token: str, db: Session = Depends(get_db)):

#     repo = UserRepository(db)
#     repo.delete_refresh_token(refresh_token)

#     return {"message": "Logged out successfully"}
