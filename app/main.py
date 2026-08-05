from fastapi import FastAPI
from app.routes.prediction import router as prediction_router

app = FastAPI(
    title="Healthcare AI",
    version="1.0.0",
    description="Disease Prediction using Lab Reports"
)

app.include_router(prediction_router)


@app.get("/")
def root():
    return {
        "message": "Healthcare AI API is running"
    }