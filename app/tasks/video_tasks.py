from app.tasks.worker import celery_app
from app.core.storage import delete_temp_file
from app.core.ffmpeg import extract_audio, extract_frames
from app.core.transcriber import transcribe_audio
import os
import shutil

@celery_app.task(bind=True)
def process_video(self, task_id: str, temp_path: str):
    audio_path = None
    frames_dir = None

    try:
        # Step 1: Audio extract karo
        self.update_state(state="PROCESSING", meta={"step": "Extracting audio"})
        audio_path = extract_audio(temp_path, task_id)

        # Step 2: Frames extract karo
        self.update_state(state="PROCESSING", meta={"step": "Extracting frames"})
        frames = extract_frames(temp_path, task_id)

        # Step 3: Transcript banao
        self.update_state(state="PROCESSING", meta={"step": "Transcribing audio"})
        transcript = transcribe_audio(audio_path)

        print(f"✅ Transcript ready: {transcript[:100]}...")
        print(f"✅ Frames extracted: {len(frames)} frames")

        # Cleanup
        delete_temp_file(temp_path)
        delete_temp_file(audio_path)
        frames_dir = f"/tmp/repeatguard/{task_id}_frames"
        if os.path.exists(frames_dir):
            shutil.rmtree(frames_dir)

        return {
            "task_id": task_id,
            "status": "completed",
            "transcript": transcript[:200],
            "frames_count": len(frames)
        }

    except Exception as e:
        # Error pe bhi cleanup karo
        if temp_path: delete_temp_file(temp_path)
        if audio_path: delete_temp_file(audio_path)
        raise Exception(f"Processing failed: {str(e)}")