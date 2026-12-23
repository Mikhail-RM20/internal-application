from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from schemas import TaskCreate, TaskResponse
from services import create_task

router = APIRouter(prefix="/api", tags=["tasks"])


@router.post("/tasks", response_model=TaskResponse, status_code=201)
async def add_task(
    payload: TaskCreate,
    db: AsyncSession = Depends(get_db),
):
    return await create_task(db, payload)