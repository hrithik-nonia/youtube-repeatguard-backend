from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.api.routes.video import router as video_router
from app.api.routes.audio import router as audio_router
from app.api.routes.status import router as status_router

app = FastAPI(
    title=settings.APP_NAME,
    description="YouTube content repetition checker API",
    version="1.0.0"
)

# CORS — frontend se baat karne ke liye
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Next.js frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health check
@app.get("/")
def root():
    return {"status": "RepeatGuard API is running"}

app.include_router(video_router)
app.include_router(audio_router)
app.include_router(status_router)

