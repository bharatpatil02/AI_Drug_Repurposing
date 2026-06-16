from fastapi import FastAPI, HTTPException

from src.models.predictor import predict
from src.explainability.path_explainer import explain

from src.api.schemas import (
    PredictionResponse,
    HealthResponse,
    ExplanationResponse,
    MetricsResponse
)

from src.utils.logger import logger


app = FastAPI(
    title="AI Drug Repurposing API",
    description="""
AI-powered Drug Repurposing Platform

Features:
- Disease → Drug Prediction
- Knowledge Graph Analysis
- Explainable AI
- Node2Vec Graph Embeddings
- Similarity-Based Recommendation
""",
    version="3.0.0"
)


@app.get("/")
def home():

    logger.info("Home endpoint accessed")

    return {
        "status": "running",
        "project": "AI Drug Repurposing System",
        "version": "3.0.0"
    }


@app.get(
    "/health",
    response_model=HealthResponse,
    tags=["System"]
)
def health_check():

    logger.info("Health check requested")

    return {
        "status": "healthy"
    }


@app.get(
    "/predict/{disease}",
    response_model=PredictionResponse,
    tags=["Prediction"]
)
def get_prediction(disease: str):

    logger.info(
        f"Prediction request received for: {disease}"
    )

    predictions = predict(disease)

    if not predictions:

        logger.warning(
            f"No predictions found for: {disease}"
        )

        raise HTTPException(
            status_code=404,
            detail="Disease not found"
        )

    logger.info(
        f"Predictions generated for: {disease}"
    )

    return {
        "disease": disease,
        "recommended_drugs": predictions
    }


@app.get(
    "/explain/{drug}/{disease}",
    response_model=ExplanationResponse,
    tags=["Explainability"]
)
def explain_prediction(
    drug: str,
    disease: str
):

    logger.info(
        f"Explanation requested: {drug} -> {disease}"
    )

    path = explain(
        drug,
        disease
    )

    return {
        "drug": drug,
        "disease": disease,
        "explanation_path": path
    }


@app.get(
    "/metrics",
    response_model=MetricsResponse,
    tags=["Monitoring"]
)
def metrics():

    logger.info(
        "Metrics endpoint accessed"
    )

    return {
        "nodes": 15,
        "edges": 10,
        "embedding_dimension": 64,
        "model": "Node2Vec"
    }


@app.get(
    "/info",
    tags=["Information"]
)
def project_info():

    logger.info(
        "Project information requested"
    )

    return {
        "name": "AI Drug Repurposing System",
        "embedding_model": "Node2Vec",
        "graph_type": "Knowledge Graph",
        "backend": "FastAPI",
        "frontend": "Streamlit",
        "version": "3.0.0"
    }

