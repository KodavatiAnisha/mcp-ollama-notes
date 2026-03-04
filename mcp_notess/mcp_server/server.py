from fastapi import FastAPI
from pydantic import BaseModel
import os
from datetime import datetime

app = FastAPI()

# Base directory (mcp_note)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTES_FOLDER = os.path.join(BASE_DIR, "notes")

# Create notes folder if it doesn't exist
if not os.path.exists(NOTES_FOLDER):
    os.makedirs(NOTES_FOLDER)


class NoteRequest(BaseModel):
    content: str


@app.post("/save")
def save_note(note: NoteRequest):
    # Create unique file name using timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_name = f"note_{timestamp}.txt"
    file_path = os.path.join(NOTES_FOLDER, file_name)

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(note.content)

    return {"status": "saved", "file": file_name}


@app.get("/get_all")
def get_all_notes():
    all_content = ""

    for file in os.listdir(NOTES_FOLDER):
        if file.endswith(".txt"):
            file_path = os.path.join(NOTES_FOLDER, file)
            with open(file_path, "r", encoding="utf-8") as f:
                all_content += f.read()
                all_content += "\n\n"

    return {"notes": all_content}