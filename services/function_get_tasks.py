from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from database import Task


async def list_tasks(
    db: AsyncSession,
    department: str | None = None,
    employee_name: str | None = None,
) -> list[Task]:
    stmt = select(Task).order_by(Task.id.desc())
    if department:
        stmt = stmt.where(Task.department == department)
    if employee_name:
        stmt = stmt.where(Task.employee_name == employee_name)
    result = await db.execute(stmt)
    return list(result.scalars().all())