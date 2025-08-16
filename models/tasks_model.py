from typing import Optional
from pydantic import BaseModel
from datetime import date

class Tasks(BaseModel):
    name: str
    description: Optional[str] = None
    importance: bool
    created_at: date

class TaskOut(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    importance: bool
    created_at: date
