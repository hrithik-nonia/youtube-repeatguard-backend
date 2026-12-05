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

    # Cloudflare R2
    R2_ACCOUNT_ID: str = os.getenv("R2_ACCOUNT_ID", "")
    R2_ACCESS_KEY: str = os.getenv("R2_ACCESS_KEY", "")
    R2_SECRET_KEY: str = os.getenv("R2_SECRET_KEY", "")
    R2_BUCKET_NAME: str = os.getenv("R2_BUCKET_NAME", "repeatguard-temp")
    R2_ENDPOINT: str = os.getenv("R2_ENDPOINT", "")

    # File limits
    MAX_VIDEO_SIZE: int = 5 * 1024 * 1024 * 1024   # 5GB
    MAX_AUDIO_SIZE: int = 500 * 1024 * 1024          # 500MB

    # Allowed formats
    ALLOWED_VIDEO_FORMATS: list = ["mp4", "mov", "avi", "mkv"]
    ALLOWED_AUDIO_FORMATS: list = ["mp3", "wav", "m4a"]

settings = Settings()