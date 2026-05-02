from pydantic import BaseModel, ConfigDict, field_validator, Field, model_validator
from app.models.enum import PriorityTask


class TaskBase(BaseModel):
    title: str = Field(max_length=60, min_length=5)
    description: str = Field(max_length=60, min_length=5)
    complet : bool = Field(default=False)
    priority:  PriorityTask


class CreateTask(TaskBase):
    pass

class UpdateTask(TaskBase):
    pass

class PatchTask(BaseModel):
    title: str  | None = Field(default=None, max_length=60, min_length=5)
    description: str | None = Field(default=None, max_length=60, min_length=5)
    complet : bool | None = None
    priority:  PriorityTask | None= None
    @model_validator(mode="after")
    def validate_priority(self):
        if self.priority == PriorityTask.alta:
            if self.priority == PriorityTask.alta and len(self.description) < 10:
                raise ValueError("Alta prioridad debe ser mas detallado")
            return self

class ResponseTask(TaskBase):
    model_config = ConfigDict(from_attributes=True)
    id: int

