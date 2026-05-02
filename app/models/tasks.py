from sqlmodel import SQLModel, Field
from app.models.enum import PriorityTask

class Task(SQLModel, table = True):
    id: int | None = Field(default=None, primary_key=True)
    title: str = Field(max_length=60, min_length=20)
    description: str = Field(max_length=60, min_length=20)
    complet : bool = Field(default=False)
    priority:  PriorityTask
    