from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from services import delete_task

router = APIRouter(prefix="/api", tags=["tasks"])

@router.delete("/tasks/{task_id}", status_code=204)
async def remove_task(
    task_id: int,
    db: AsyncSession = Depends(get_db),
):
    deleted = await delete_task(db, task_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Задача не найдена")