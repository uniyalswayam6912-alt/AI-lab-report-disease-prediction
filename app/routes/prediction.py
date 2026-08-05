from pathlib import Path
from fastapi import APIRouter, UploadFile, File
from ocr.reader import process_report
import shutil
from patient.patient import Patient

router = APIRouter(
    prefix="/predict",
    tags=["Prediction"]
)

UPLOAD_DIR = Path("temp_uploads")


@router.post("/")
async def predict(file: UploadFile = File(...)):

    file_path = UPLOAD_DIR / file.filename
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    values = process_report(str(file_path))

    patient = Patient(**values)

    return patient.model_dump()