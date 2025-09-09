from pydantic import BaseModel, Field
from datetime import datetime

class Todo(BaseModel):
    title: str
    description: str
    is_completed: bool = False
    is_deleted: bool = False
    updated_at: int = Field(default_factory=lambda: int(datetime.timestamp(datetime.now())))
    creation: int = Field(default_factory=lambda: int(datetime.timestamp(datetime.now())))
