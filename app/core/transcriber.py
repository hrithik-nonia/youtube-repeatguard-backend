from faster_whisper import WhisperModel
import subprocess
import os

model = WhisperModel("tiny", device="cpu", compute_type="int8")

def convert_to_wav(audio_path: str) -> str:
    wav_path = audio_path.replace(".mp3", ".wav").replace(".m4a", ".wav")
    if not wav_path.endswith(".wav"):
        wav_path = audio_path + ".wav"

    command = [
        "ffmpeg",
        "-i", audio_path,
        "-ar", "16000",      # 16kHz — Whisper ke liye optimal
        "-ac", "1",          # mono
        "-f", "wav",
        "-y",
        wav_path
    ]

    result = subprocess.run(
        command,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )

    if result.returncode != 0:
        raise Exception(f"WAV conversion failed: {result.stderr.decode()}")

    return wav_path


def transcribe_audio(audio_path: str) -> str:
    wav_path = None
    try:
        # MP3 → WAV convert karo (av bypass)
        wav_path = convert_to_wav(audio_path)

        # Whisper se transcribe karo
        segments, info = model.transcribe(
            wav_path,
            beam_size=1,
            language="en"    # language fix karo — faster hoga
        )

        transcript = " ".join([seg.text for seg in segments])
        return transcript.strip()

    finally:
        # WAV file cleanup
        if wav_path and os.path.exists(wav_path):
            os.remove(wav_path)