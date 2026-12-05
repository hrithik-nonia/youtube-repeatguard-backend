from pydantic import BaseModel, validator
from typing import Optional
from enum import Enum

class TaskStatus(str, Enum):
    pending = "pending"
    processing = "processing"
    completed = "completed"
    failed = "failed"

class UploadResponse(BaseModel):
    task_id: str
    message: str
    status: TaskStatus

class AnalysisResult(BaseModel):
    task_id: str
    status: TaskStatus
    audio_repetition_percent: Optional[float] = None
    visual_repetition_percent: Optional[float] = None
    monetization_risk: Optional[str] = None  # LOW, MEDIUM, HIGH
    summary: Optional[str] = None

class SaveAnalysisRequest(BaseModel):
    task_id: str
    title: Optional[str] = None

class DiscardAnalysisRequest(BaseModel):
    task_id: str