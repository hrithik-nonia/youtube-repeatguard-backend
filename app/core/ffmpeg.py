import subprocess
import os

def extract_audio(video_path: str, task_id: str) -> str:
    audio_path = f"/tmp/repeatguard/{task_id}_audio.mp3"
    
    command = [
        "ffmpeg",
        "-i", video_path,        # input video
        "-q:a", "0",             # best quality
        "-map", "a",             # sirf audio
        "-y",                    # overwrite if exists
        audio_path
    ]
    
    result = subprocess.run(
        command,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    
    if result.returncode != 0:
        raise Exception(f"FFmpeg failed: {result.stderr.decode()}")
    
    return audio_path


def extract_frames(video_path: str, task_id: str) -> list:
    frames_dir = f"/tmp/repeatguard/{task_id}_frames"
    os.makedirs(frames_dir, exist_ok=True)

    command = [
        "ffmpeg",
        "-i", video_path,
        "-vf", "fps=1/30,scale=640:-2",          # ← scale add kiya
        "-pix_fmt", "yuvj420p",                   # ← yeh add karo
        "-strict", "unofficial",                   # ← yeh add karo
        "-y",
        f"{frames_dir}/frame_%04d.jpg"
    ]

    result = subprocess.run(
        command,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )

    if result.returncode != 0:
        raise Exception(f"FFmpeg frames failed: {result.stderr.decode()}")

    frames = sorted([
        os.path.join(frames_dir, f)
        for f in os.listdir(frames_dir)
        if f.endswith(".jpg")
    ])

    return frames