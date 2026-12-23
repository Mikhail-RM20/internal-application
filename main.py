from contextlib import asynccontextmanager

from fastapi import FastAPI

from database import Base, SessionLocal, engine, seed_data
from routes import (
    create_task_router,
    delete_task_router,
    get_tasks_router,
    pages_router,
    recommendations_router,
    stats_router,
    update_task_router,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    async with SessionLocal() as session:
        await seed_data(session)
    yield


app = FastAPI(
    title="Трекер процессов и приоритетов автоматизации",
    lifespan=lifespan,
)

app.include_router(pages_router)
app.include_router(get_tasks_router)
app.include_router(create_task_router)
app.include_router(update_task_router)
app.include_router(delete_task_router)
app.include_router(stats_router)
app.include_router(recommendations_router)