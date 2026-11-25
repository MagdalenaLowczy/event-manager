# /register, /token, /me
"""1. Użytkownicy:
- POST /register – rejestracja (username, email, password)
- POST /token – logowanie, zwraca JWT (access + refresh)
- GET /me – dane zalogowanego użytkownika"""

# narazie bez tokenów, czyli sama rejestracja

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from ..dependencies import get_db
from ..models.user import User
from ..schemas.user import UserCreate, UserResponse
from ..security import hash_password

router = APIRouter(prefix="/auth", tags=["auth"])


# narazie bez tokenów - tylko rejestracja


@router.post(
    "/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED
)
async def register(user_data: UserCreate, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(User).where(
            (User.username == user_data.username) | (User.email == user_data.email)
        )
    )
    existing_user = result.first()

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User with this username or email already exists.",
        )

    new_user = User(
        username=user_data.username,
        email=user_data.email,
        hashed_password=hash_password(user_data.password),
    )
    db.add(new_user)

    await db.flush()  # flush wysyła INSERT i nadaje id, a commit zrobi get_db na końcu żądania
    await db.refresh(new_user)

    return new_user
