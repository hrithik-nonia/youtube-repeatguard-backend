from fastapi import APIRouter, UploadFile, File
from app.schemas.video import UploadResponse, TaskStatus
from app.core.validator import validate_video
import uuid

router = APIRouter(prefix="/api/video", tags=["Video"])

@router.post("/upload", response_model=UploadResponse)
async def upload_video(file: UploadFile = File(...)):

    # Step 1: Validate
    await validate_video(file)

    # Step 2: Unique task ID generate karo
    task_id = str(uuid.uuid4())

    # Step 3: Response return karo
    return UploadResponse(
        task_id=task_id,
        message=f"Video '{file.filename}' received. Processing shuru hoga.",
        status=TaskStatus.pending
    )