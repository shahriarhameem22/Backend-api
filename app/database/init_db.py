from app.database.base import Base
from app.database.connection import engine
from app.models import User, Task

Base.metadata.create_all(bind=engine)