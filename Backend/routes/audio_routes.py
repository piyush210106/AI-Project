from fastapi import APIRouter, UploadFile, File
import shutil
import os

from services.stt_service import transcribe_audio
from services.gemini_service import process_transcript
from services.action_service import simulate_actions

router = APIRouter()

UPLOAD_DIR = "temp"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/upload-audio")
async def upload_audio(file: UploadFile = File(...)):
    print("Processing of file started")
    file_path = f"{UPLOAD_DIR}/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Step 1: STT
    transcript = transcribe_audio(file_path)

    # Step 2: Gemini
    ai_output = process_transcript(transcript)

    # Step 3: Action Simulation
    simulate_actions(ai_output["action_items"])

    return {
        "transcript": transcript,
        **ai_output
    }