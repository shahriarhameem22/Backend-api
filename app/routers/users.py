
import logging

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.schemas.users import UserCreate, UserResponse, UserLogin
from app.database.dependencies import get_db
from app.models.user import User
from app.core.security import hash_password, verify_password
from app.core.tokens import create_access_token


from app.services.users import (
    create_user as create_user_service,
    get_users as get_users_service
)

from app.core.dependencies import get_current_user
router = APIRouter()

logger = logging.getLogger(__name__)

# GET: Retrieve all users
@router.get("/", response_model=list[UserResponse])
def get_users(db: Session = Depends(get_db)):
    return get_users_service(db)


# POST: Create a new user
# POST: Create a new user
@router.post("/", response_model=UserResponse)
def create_user_endpoint(
    user: UserCreate,
    db: Session = Depends(get_db)
):
    try:
        new_user = create_user_service(db, user)

        logger.info("New user registered: %s", new_user.email)

        return new_user

    except IntegrityError:
        db.rollback()

        logger.warning("Registration failed: email already exists")

        raise HTTPException(
            status_code=409,
            detail="Email already exists"
        )
# POST: Login user and generate JWT
# POST: Login user and generate JWT
@router.post("/login")
def login_user(
    user: UserLogin,
    db: Session = Depends(get_db)
):
    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if not existing_user:
        logger.warning("Login failed: user not found")
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    if not existing_user.hashed_password or not verify_password(
        user.password,
        existing_user.hashed_password
    ):
        logger.warning("Login failed: invalid credentials")
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    access_token = create_access_token({
        "sub": str(existing_user.id)
    })

    logger.info("User logged in successfully: %s", existing_user.email)

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

@router.get("/me", response_model=UserResponse)
def get_my_profile(
    current_user: User = Depends(get_current_user)
):
    return current_user