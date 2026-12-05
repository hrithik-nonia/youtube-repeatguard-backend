from fastapi import APIRouter, UploadFile, File
from app.schemas.video import UploadResponse, TaskStatus
from app.core.validator import validate_audio
import uuid

router = APIRouter(prefix="/api/audio", tags=["Audio"])

@router.post("/upload", response_model=UploadResponse)
async def upload_audio(file: UploadFile = File(...)):

    # Validate
    await validate_audio(file)

    # Task ID generate karo
    task_id = str(uuid.uuid4())

    return UploadResponse(
        task_id=task_id,
        message=f"Audio '{file.filename}' received. Processing shuru hoga.",
        status=TaskStatus.pending
    )