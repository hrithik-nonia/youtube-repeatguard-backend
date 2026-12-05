import whisper

# Model load karo — pehli baar ~150MB download hoga
model = whisper.load_model("base")

def transcribe_audio(audio_path: str) -> str:
    result = model.transcribe(audio_path)
    return result["text"].strip()