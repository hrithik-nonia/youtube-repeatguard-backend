from fastapi import APIRouter, UploadFile, File
from app.schemas.video import UploadResponse, TaskStatus
from app.core.validator import validate_video
from app.core.storage import save_temp_file
from app.tasks.video_tasks import process_video
import uuid

router = APIRouter(prefix="/api/video", tags=["Video"])

@router.post("/upload", response_model=UploadResponse)
async def upload_video(file: UploadFile = File(...)):

    # Validate
    await validate_video(file)

    # Task ID
    task_id = str(uuid.uuid4())

    # Local temp mein save karo
    content = await file.read()
    temp_path = save_temp_file(task_id, file.filename, content)

    # Celery background task trigger karo
    process_video.delay(task_id, temp_path)

    return UploadResponse(
        task_id=task_id,
        message=f"Video '{file.filename}' received. Processing shuru hoga.",
        status=TaskStatus.pending
    )