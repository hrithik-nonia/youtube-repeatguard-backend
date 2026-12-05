import os
import shutil

TEMP_DIR = "/tmp/repeatguard"

# Temp folder banao agar nahi hai
def create_temp_dir():
    os.makedirs(TEMP_DIR, exist_ok=True)

# File save karo temp mein
def save_temp_file(task_id: str, filename: str, content: bytes) -> str:
    create_temp_dir()
    temp_path = f"{TEMP_DIR}/{task_id}_{filename}"
    with open(temp_path, "wb") as f:
        f.write(content)
    return temp_path

# File delete karo temp se
def delete_temp_file(file_path: str):
    if os.path.exists(file_path):
        os.remove(file_path)