from app.database.session import SessionLocal
from app.models.user import User

db = SessionLocal()

try:
    new_user = User(
        name="Shahriar",
        email="shahriar@example.com"
    )

    db.add(new_user)
    db.commit()

    print("User inserted successfully!")

except Exception as e:
    db.rollback()
    print("Error:", e)

finally:
    db.close()