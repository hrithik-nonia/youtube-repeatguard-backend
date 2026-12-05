from fastapi import APIRouter
from app.tasks.worker import celery_app
from app.schemas.video import AnalysisResult, TaskStatus

router = APIRouter(prefix="/api/task", tags=["Task Status"])

@router.get("/{task_id}", response_model=AnalysisResult)
async def get_task_status(task_id: str):

    # Celery se actual status lo
    task = celery_app.AsyncResult(task_id)

    if task.state == "PENDING":
        status = TaskStatus.pending
    elif task.state == "PROCESSING":
        status = TaskStatus.processing
    elif task.state == "SUCCESS":
        status = TaskStatus.completed
    elif task.state == "FAILURE":
        status = TaskStatus.failed
    else:
        status = TaskStatus.pending

    return AnalysisResult(
        task_id=task_id,
        status=status,
        summary=str(task.result) if task.result else None
    )