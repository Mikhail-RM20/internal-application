from collections import defaultdict

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from database import Task

async def get_stats(
    db: AsyncSession,
    department: str | None = None,
    employee_name: str | None = None,
) -> dict:
    stmt = select(Task)
    if department:
        stmt = stmt.where(Task.department == department)
    if employee_name:
        stmt = stmt.where(Task.employee_name == employee_name)

    result = await db.execute(stmt)
    tasks = result.scalars().all()

    total_minutes = sum(t.weekly_minutes for t in tasks)
    by_department: dict[str, int] = defaultdict(int)
    by_employee: dict[str, int] = defaultdict(int)

    for t in tasks:
        by_department[t.department] += t.weekly_minutes
        by_employee[t.employee_name] += t.weekly_minutes

    top_tasks = sorted(tasks, key=lambda t: t.weekly_minutes, reverse=True)[:5]

    return {
        "total_tasks": len(tasks),
        "total_weekly_minutes": total_minutes,
        "total_weekly_hours": round(total_minutes / 60, 1),
        "by_department": [
            {"department": k, "minutes": v, "hours": round(v / 60, 1)}
            for k, v in sorted(by_department.items(), key=lambda x: x[1], reverse=True)
        ],
        "by_employee": [
            {"employee_name": k, "minutes": v, "hours": round(v / 60, 1)}
            for k, v in sorted(by_employee.items(), key=lambda x: x[1], reverse=True)
        ],
        "top_tasks": [
            {
                "id": t.id,
                "title": t.title,
                "employee_name": t.employee_name,
                "department": t.department,
                "weekly_minutes": t.weekly_minutes,
                "weekly_hours": round(t.weekly_minutes / 60, 1),
            }
            for t in top_tasks
        ],
    }