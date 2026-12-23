from .post_task import router as create_task_router
from .delete_task import router as delete_task_router
from .get_recommendations import router as recommendations_router
from .get_stat import router as stats_router
from .get_tasks import router as get_tasks_router
from .pages import router as pages_router
from .update_task import router as update_task_router

__all__ = [
    "pages_router",
    "get_tasks_router",
    "create_task_router",
    "update_task_router",
    "delete_task_router",
    "stats_router",
    "recommendations_router",
]