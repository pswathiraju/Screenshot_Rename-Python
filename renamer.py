import os
import shutil
from datetime import datetime

SOURCE_FOLDER = r"c:\Users\ADMIN\Pictures\Screenshots"

# 📂 Destination Folder
DEST_FOLDER = os.path.join(SOURCE_FOLDER, "Organized")

# Create folder if not exists
os.makedirs(DEST_FOLDER, exist_ok=True)

def is_screenshot(filename):
    return ("screenshot" in filename.lower() or "screencapture" in filename.lower()) and filename.lower().endswith(('.png', '.jpg', '.jpeg'))

def rename_and_move():
    files = os.listdir(SOURCE_FOLDER)

    for file in files:
        if is_screenshot(file):
            original = os.path.join(SOURCE_FOLDER, file)

            # Create timestamp
            now = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

            # File extension
            ext = os.path.splitext(file)[1]

            # New Name
            new_name = f"Screenshot_{now}{ext}"
            new_path = os.path.join(DEST_FOLDER, new_name)

            shutil.move(original, new_path)
            print(f"Moved → {file}  →  {new_name}")

    print("\n✅ All screenshots renamed and moved!")

rename_and_move()
