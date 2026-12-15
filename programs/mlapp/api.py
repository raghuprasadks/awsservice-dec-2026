"""FastAPI service for the educational diabetes classification model."""

from contextlib import asynccontextmanager
from typing import Literal

from fastapi import FastAPI, Request
from pydantic import BaseModel, Field
from sklearn.pipeline import Pipeline

from diabetics import train_model


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.model = train_model()
    yield


app = FastAPI(
    title="Diabetes Classification API",
    description=(
        "An educational example using the Pima Indians dataset. "
        "Predictions are not medical diagnoses."
    ),
    lifespan=lifespan,
)


class DiabetesFeatures(BaseModel):
    pregnancies: int = Field(ge=0, description="Number of pregnancies")
    glucose: float = Field(ge=0, description="Plasma glucose concentration")
    blood_pressure: float = Field(ge=0, description="Diastolic blood pressure")
    skin_thickness: float = Field(ge=0, description="Triceps skin fold thickness")
    insulin: float = Field(ge=0, description="2-hour serum insulin")
    bmi: float = Field(ge=0, description="Body mass index")
    diabetes_pedigree_function: float = Field(
        ge=0, description="Diabetes pedigree function"
    )
    age: int = Field(ge=0, description="Age in years")

    def as_model_input(self) -> list[float]:
        return [
            self.pregnancies,
            self.glucose,
            self.blood_pressure,
            self.skin_thickness,
            self.insulin,
            self.bmi,
            self.diabetes_pedigree_function,
            self.age,
        ]


class DiabetesPrediction(BaseModel):
    outcome: Literal["diabetic", "not_diabetic"]
    diabetes_probability: float = Field(ge=0, le=1)
    note: str = "Educational prediction only; not a medical diagnosis."


@app.get("/")
def root() -> dict[str, str]:
    return {
        "message": "Diabetes Classification API",
        "docs": "/docs",
        "prediction_endpoint": "POST /predict",
    }


@app.post("/predict", response_model=DiabetesPrediction)
def predict_diabetes(
    features: DiabetesFeatures, request: Request
) -> DiabetesPrediction:
    model: Pipeline = request.app.state.model
    model_input = [features.as_model_input()]
    prediction = int(model.predict(model_input)[0])
    probability = float(model.predict_proba(model_input)[0][1])
    return DiabetesPrediction(
        outcome="diabetic" if prediction == 1 else "not_diabetic",
        diabetes_probability=probability,
    )
