
from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.users import UserCreate
from app.core.security import hash_password


def create_user(db: Session, user: UserCreate):
    new_user = User(
        name=user.name,
        email=user.email,
        hashed_password=hash_password(user.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


def get_users(db: Session):
    return db.query(User).all()
