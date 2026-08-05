from pathlib import Path
from fastapi import APIRouter, UploadFile, File
from ocr.reader import process_report
import shutil
from patient.patient import Patient
from patient.validator import validate_patient
from questionnaire.questionnaire import (
    get_missing_questions,
    REQUIRED_FIELDS,
)

from app.schemas.continue_request import ContinuePredictionRequest

from patient.merger import merge_patient_data
from patient.validator import validate_patient

from prediction.predictor import predict_all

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

    errors = validate_patient(patient)

    if errors:
        return {
            "status": "validation_error",
            "errors": errors,
        }

    missing_questions = get_missing_questions(
    patient,
    REQUIRED_FIELDS,
    )

    if missing_questions:
        return {
            "status": "need_more_information",
            "questions": missing_questions,
            "report_data": patient.model_dump(),
        }

    return patient.model_dump()

@router.post("/continue")
async def continue_prediction(request: ContinuePredictionRequest):

    patient = merge_patient_data(
        request.report_data,
        request.user_answers,
    )

    print(patient.model_dump())
    
    errors = validate_patient(patient)

    if errors:
        return {
            "status": "validation_error",
            "errors": errors,
        }

    predictions = predict_all(patient)

    return {
        "status": "success",
        "predictions": predictions,
    }