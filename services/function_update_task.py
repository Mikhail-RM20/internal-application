from sqlalchemy.ext.asyncio import AsyncSession

from database import Task
from schemas import TaskUpdate


async def update_task(db: AsyncSession, task_id: int, payload: TaskUpdate) -> Task | None:
    task = await db.get(Task, task_id)
    if not task:
        return None
    for key, value in payload.model_dump().items():
        setattr(task, key, value)
    await db.commit()
    await db.refresh(task)
    return task