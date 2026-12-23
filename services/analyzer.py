from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from database import Task

async def analyze_tasks(db: AsyncSession) -> dict:
    result = await db.execute(select(Task))
    tasks = result.scalars().all()

    sorted_tasks = sorted(tasks, key=lambda t: t.weekly_minutes, reverse=True)
    recommendations = []
    total_saved_minutes = 0

    for task in sorted_tasks:
        if task.weekly_minutes < 120:
            continue

        title_lower = task.title.lower()

        if any(w in title_lower for w in ["статистик", "отчет", "отчёт", "остатк", "расход", "сверк"]):
            reason = f"Регулярный ручной сбор и сверка данных ({task.times_per_week} раз/нед) с высоким риском ошибок."
            solution = "Python-скрипт (ETL) или low-code сценарий (n8n/Make) для автовыгрузки по API из CRM/1С в сводную таблицу."
            save_ratio = 0.8
            assumption = "Автоматизация забирает 80% ручного сбора данных, 20% остается на контроль."
        elif any(w in title_lower for w in ["сообщен", "тз", "техническ", "текст", "письм"]):
            reason = f"Высокая частота ({task.times_per_week} раз/нед) однотипной подготовки текста по шаблону."
            solution = "LLM-ассистент (ChatGPT/YandexGPT API) с системными промптами или чат-бот с автошаблонами."
            save_ratio = 0.65
            assumption = "ИИ формирует готовый черновик за секунды, сокращая время на 65%."
        else:
            reason = f"Высокие суммарные трудозатраты ({task.weekly_minutes} мин/нед) на повторяющуюся операцию."
            solution = "Автоматизация через триггеры в таск-трекере и скрипты обработки шаблонных действий."
            save_ratio = 0.5
            assumption = "Оптимизация и частичная автоматизация сокращают рутину на 50%."

        saved_min = round(task.weekly_minutes * save_ratio)
        total_saved_minutes += saved_min

        recommendations.append({
            "task_id": task.id,
            "title": task.title,
            "employee_name": task.employee_name,
            "department": task.department,
            "current_weekly_minutes": task.weekly_minutes,
            "reason": reason,
            "solution": solution,
            "saved_minutes_per_week": saved_min,
            "saved_hours_per_week": round(saved_min / 60, 1),
            "assumption": assumption,
        })

    return {
        "mode": "demo",
        "notice": "Демонстрационный режим без платного API (эвристический анализ на основе данных БД). В продакшене подключается LLM API (OpenAI / YandexGPT).",
        "total_saved_minutes": total_saved_minutes,
        "total_saved_hours": round(total_saved_minutes / 60, 1),
        "recommendations": recommendations,
    }