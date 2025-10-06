import os
from fastapi import UploadFile
import shutil
from datetime import datetime

UPLOAD_DIR = "./uploaded_docs"

def save_uploaded_file(file: UploadFile) -> str:
    """
    Saves an uploaded file to disk with a timestamped name.
    """
    if not os.path.exists(UPLOAD_DIR):
        os.makedirs(UPLOAD_DIR)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_path = os.path.join(UPLOAD_DIR, f"{timestamp}_{file.filename}")

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return file_path
