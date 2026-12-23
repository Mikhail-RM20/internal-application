from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from services import get_stats

router = APIRouter(prefix="/api", tags=["stats"])

@router.get("/stats")
async def read_stats(
    department: str | None = Query(None),
    employee_name: str | None = Query(None),
    db: AsyncSession = Depends(get_db),
):
    return await get_stats(db, department=department, employee_name=employee_name)