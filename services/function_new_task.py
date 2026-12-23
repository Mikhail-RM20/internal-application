from sqlalchemy.ext.asyncio import AsyncSession

from database import Task
from schemas  import TaskCreate


async def create_task(db: AsyncSession, payload: TaskCreate) -> Task:
    task = Task(**payload.model_dump())
    db.add(task)
    await db.commit()
    await db.refresh(task)
    return task