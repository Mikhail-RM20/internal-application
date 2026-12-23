from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from services import analyze_tasks

router = APIRouter(prefix="/api", tags=["recommendations"])

@router.get("/recommendations")
async def read_recommendations(db: AsyncSession = Depends(get_db)):
    return await analyze_tasks(db)