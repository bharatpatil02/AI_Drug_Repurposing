from pydantic import BaseModel
from typing import List


class DrugRecommendation(BaseModel):
    drug: str
    score: float


class PredictionResponse(BaseModel):
    disease: str
    recommended_drugs: List[DrugRecommendation]


class HealthResponse(BaseModel):
    status: str


class ExplanationResponse(BaseModel):
    drug: str
    disease: str
    explanation_path: list


class MetricsResponse(BaseModel):
    nodes: int
    edges: int
    embedding_dimension: int
    model: str

    