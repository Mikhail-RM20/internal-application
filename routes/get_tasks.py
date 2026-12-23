from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from schemas import TaskResponse
from services import list_tasks

router = APIRouter(prefix="/api", tags=["tasks"])


@router.get("/tasks", response_model=list[TaskResponse])
async def get_tasks(
    department: str | None = Query(None),
    employee_name: str | None = Query(None),
    db: AsyncSession = Depends(get_db),
):
    return await list_tasks(db, department=department, employee_name=employee_name)