from pydantic import BaseModel, ConfigDict, Field


class TaskBase(BaseModel):
    employee_name: str = Field(..., min_length=1, max_length=100)
    department: str = Field(..., min_length=1, max_length=100)
    title: str = Field(..., min_length=1, max_length=200)
    description: str | None = None
    duration_minutes: int = Field(..., gt=0)
    frequency: str = Field(default="Еженедельно", max_length=50)
    times_per_week: int = Field(..., gt=0)


class TaskCreate(TaskBase):
    pass


class TaskUpdate(TaskBase):
    pass


class TaskResponse(TaskBase):
    id: int
    weekly_minutes: int

    model_config = ConfigDict(from_attributes=True)