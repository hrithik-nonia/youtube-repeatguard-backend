from fastapi import UploadFile, HTTPException
from app.config import settings

async def validate_video(file: UploadFile):
    # Format check
    extension = file.filename.split(".")[-1].lower()
    if extension not in settings.ALLOWED_VIDEO_FORMATS:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid format. Allowed: {settings.ALLOWED_VIDEO_FORMATS}"
        )

    # Size check — file ka content_length header se
    if file.size and file.size > settings.MAX_VIDEO_SIZE:
        raise HTTPException(
            status_code=400,
            detail="Video size exceeds 5GB limit"
        )

    return True

async def validate_audio(file: UploadFile):
    # Format check
    extension = file.filename.split(".")[-1].lower()
    if extension not in settings.ALLOWED_AUDIO_FORMATS:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid format. Allowed: {settings.ALLOWED_AUDIO_FORMATS}"
        )

    # Size check
    if file.size and file.size > settings.MAX_AUDIO_SIZE:
        raise HTTPException(
            status_code=400,
            detail="Audio size exceeds 500MB limit"
        )

    return True