from fastapi import APIRouter, HTTPException
from app.schemas.video import AnalysisResult, TaskStatus

router = APIRouter(prefix="/api/task", tags=["Task Status"])

# Abhi temporary in-memory store — baad mein Redis se aayega
task_store = {}

@router.get("/{task_id}", response_model=AnalysisResult)
async def get_task_status(task_id: str):

    # Task mila?
    if task_id not in task_store:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task_store[task_id]