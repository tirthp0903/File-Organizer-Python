import os
import shutil

FOLDER_PATH = os.getcwd()

FILE_TYPES = {
    "PDFs": [".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx", ".ppt", ".pptx",".md"],
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".tiff", ".svg"],
    "Videos": [".mp4", ".avi", ".mov", ".wmv", ".flv", ".webm"],
    "Audio": [".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"]
}

for folder in FILE_TYPES:
    if not os.path.exists(folder):
        os.mkdir(folder)

for file in os.listdir(FOLDER_PATH):
    if os.path.isdir(file):
        continue

    ext = os.path.splitext(file)[1].lower()

    for folder, extensions in FILE_TYPES.items():
        if ext in extensions:
            shutil.move(file, os.path.join(folder, file))
            break
        
