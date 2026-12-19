
from pydantic import BaseModel, Field


class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)


class TaskResponse(BaseModel):
    id: int
    title: str
    completed: bool
    user_id: int

    model_config = {
        "from_attributes": True
    }
class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=100)
    completed: bool | None = None