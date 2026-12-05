from dotenv import load_dotenv
import os

load_dotenv()

class Settings:
    # App
    APP_NAME: str = "RepeatGuard API"
    DEBUG: bool = os.getenv("DEBUG", "True") == "True"

    # Database
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql://user:password@localhost/repeatguard")

    # Redis
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")

    # File limits
    MAX_VIDEO_SIZE: int = 5 * 1024 * 1024 * 1024   # 5GB
    MAX_AUDIO_SIZE: int = 500 * 1024 * 1024          # 500MB

    # Allowed formats
    ALLOWED_VIDEO_FORMATS: list = ["mp4", "mov", "avi", "mkv"]
    ALLOWED_AUDIO_FORMATS: list = ["mp3", "wav", "m4a"]

settings = Settings()