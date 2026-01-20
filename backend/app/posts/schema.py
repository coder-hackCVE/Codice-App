from pydantic import BaseModel
from datetime import datetime
from app.users.schema import UserResponse


class PostCreate(BaseModel):
    content: str


class PostResponse(BaseModel):
    id: int
    content: str
    created_at: datetime
    user: UserResponse

    class Config:
        from_attributes = True
