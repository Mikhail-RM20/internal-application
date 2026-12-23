from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from .models import Task

INITIAL_TASKS = [
    {
        "employee_name": "Анна",
        "department": "Продажи",
        "title": "Сбор статистики продаж",
        "description": "Выгрузка данных из CRM и сведение в общую таблицу продаж",
        "duration_minutes": 60,
        "frequency": "Ежедневно (будни)",
        "times_per_week": 5,
    },
    {
        "employee_name": "Максим",
        "department": "Маркетинг",
        "title": "Сбор статистики блогеров",
        "description": "Сбор охватов, кликов и заявок по рекламным интеграциям",
        "duration_minutes": 90,
        "frequency": "3 раза в неделю",
        "times_per_week": 3,
    },
    {
        "employee_name": "Елена",
        "department": "HR",
        "title": "Подготовка отчёта по подбору",
        "description": "Сводка по открытым вакансиям, воронкам и офферам за неделю",
        "duration_minutes": 120,
        "frequency": "Еженедельно",
        "times_per_week": 1,
    },
    {
        "employee_name": "Дмитрий",
        "department": "Склад",
        "title": "Сверка остатков",
        "description": "Сравнение фактических остатков на складе с учетной системой",
        "duration_minutes": 45,
        "frequency": "Ежедневно (будни)",
        "times_per_week": 5,
    },
    {
        "employee_name": "Ольга",
        "department": "Дизайн",
        "title": "Подготовка технических заданий",
        "description": "Составление и оформление ТЗ на баннеры и карточки товаров",
        "duration_minutes": 30,
        "frequency": "Несколько раз в день",
        "times_per_week": 10,
    },
    {
        "employee_name": "Иван",
        "department": "Аналитика",
        "title": "Обновление ежедневного отчёта",
        "description": "Обновление ключевых метрик компании в сводном дашборде",
        "duration_minutes": 80,
        "frequency": "Ежедневно (будни)",
        "times_per_week": 5,
    },
    {
        "employee_name": "Анна",
        "department": "Продажи",
        "title": "Проверка рекламных расходов",
        "description": "Сверка бюджетов и расходов по рекламным каналам",
        "duration_minutes": 40,
        "frequency": "Ежедневно (будни)",
        "times_per_week": 5,
    },
    {
        "employee_name": "Елена",
        "department": "HR",
        "title": "Подготовка сообщений кандидатам",
        "description": "Написание и отправка приглашений на собеседование и отказов",
        "duration_minutes": 20,
        "frequency": "Несколько раз в день",
        "times_per_week": 10,
    },
]


async def seed_data(session: AsyncSession) -> None:
    result = await session.execute(select(func.count(Task.id)))
    count = result.scalar_one()
    if count == 0:
        session.add_all([Task(**item) for item in INITIAL_TASKS])
        await session.commit()