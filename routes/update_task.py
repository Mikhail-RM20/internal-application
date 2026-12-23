from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from schemas import TaskResponse, TaskUpdate
from services import update_task

router = APIRouter(prefix="/api", tags=["tasks"])


@router.put("/tasks/{task_id}", response_model=TaskResponse)
async def edit_task(
    task_id: int,
    payload: TaskUpdate,
    db: AsyncSession = Depends(get_db),
):
    task = await update_task(db, task_id, payload)
    if not task:
        raise HTTPException(status_code=404, detail="Задача не найдена")
    return task