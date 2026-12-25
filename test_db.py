from sqlalchemy.exc import SQLAlchemyError

from app.database.session import SessionLocal
from app.models.user import User

db = SessionLocal()

try:
    new_user = User(name="Shahriar", email="shahriar@example.com")

    db.add(new_user)
    db.commit()

    print("User inserted successfully!")

except SQLAlchemyError as e:
    db.rollback()
    print("Database error:", e)

finally:
    db.close()
