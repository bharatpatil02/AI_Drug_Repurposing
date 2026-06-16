# AI Drug Repurposing System

## Overview

AI Drug Repurposing System is a Knowledge Graph-based Drug Recommendation Platform that leverages Graph Machine Learning techniques to identify potential drug-disease relationships.

The system constructs a biomedical knowledge graph connecting drugs, genes, and diseases, generates graph embeddings using Node2Vec, and recommends candidate drugs based on similarity analysis. It also provides explainable AI capabilities by showing the biological path connecting a recommended drug to a disease.

---

## Key Features

* Knowledge Graph Construction
* Drug-Gene-Disease Relationship Modeling
* Graph Visualization
* Node2Vec Graph Embeddings
* Similarity-Based Drug Recommendation
* Explainable AI Path Analysis
* FastAPI Backend
* Interactive Swagger API Documentation
* Streamlit Dashboard
* Logging and Monitoring Endpoints

---

## Project Architecture

```text
Biomedical Data
       │
       ▼
Data Preprocessing
       │
       ▼
Knowledge Graph Construction
       │
       ▼
NetworkX Graph
       │
       ▼
Node2Vec Embeddings
       │
       ▼
Drug Recommendation Engine
       │
       ▼
Explainable AI
       │
       ▼
FastAPI API
       │
       ▼
Streamlit Dashboard
```

---

## Project Structure

```text
AI_Drug_Repurposing/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── embeddings/
│
├── frontend/
│
├── src/
│   ├── api/
│   ├── embeddings/
│   ├── explainability/
│   ├── graph_builder/
│   ├── ingestion/
│   ├── models/
│   ├── preprocessing/
│   └── utils/
│
├── tests/
│
├── docs/
│
├── Dockerfile
├── requirements.txt
└── README.md
```

---

## Technologies Used

### Backend

* Python
* FastAPI
* Uvicorn

### Machine Learning

* Node2Vec
* Gensim

### Graph Analytics

* NetworkX
* PyVis

### Frontend

* Streamlit

### Data Processing

* Pandas
* NumPy

---

## Installation

### Clone Repository

```bash
git clone https://github.com/bharatpatil02/AI_Drug_Repurposing.git

cd AI_Drug_Repurposing
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Project

### Generate Knowledge Graph

```bash
python src/graph_builder/graph_constructor.py
```

### Visualize Graph

```bash
python src/graph_builder/visualize.py
```

### Generate Node2Vec Embeddings

```bash
python src/embeddings/node2vec_embedding.py
```

### Start FastAPI Server

```bash
python -m uvicorn src.api.main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

### Start Streamlit Dashboard

```bash
streamlit run frontend/app.py
```

Open:

```text
http://localhost:8501
```

---

## API Endpoints

| Endpoint                    | Description         |
| --------------------------- | ------------------- |
| `/`                         | API Status          |
| `/health`                   | Health Check        |
| `/predict/{disease}`        | Drug Recommendation |
| `/explain/{drug}/{disease}` | Explain Prediction  |
| `/metrics`                  | Model Statistics    |
| `/info`                     | Project Information |

---

## Example Prediction

### Request

```http
GET /predict/Arthritis
```

### Response

```json
{
  "disease": "Arthritis",
  "recommended_drugs": [
    {
      "drug": "Aspirin",
      "score": 99.9
    },
    {
      "drug": "Paracetamol",
      "score": 35.79
    }
  ]
}
```

---

## Explainable AI Example

### Request

```http
GET /explain/Aspirin/Arthritis
```

### Response

```json
{
  "drug": "Aspirin",
  "disease": "Arthritis",
  "explanation_path": [
    "Aspirin",
    "PTGS1",
    "Arthritis"
  ]
}
```

This provides transparency into why a drug was recommended.

---

## Future Enhancements

* Neo4j Graph Database Integration
* DrugBank Dataset Integration
* DisGeNET Dataset Integration
* Random Forest Link Prediction
* Graph Neural Networks (GCN)
* GraphSAGE
* Cloud Deployment
* CI/CD Pipeline

---

## Author

**Bharat Patil**

Cybersecurity & Artificial Intelligence Enthusiast

GitHub:
https://github.com/bharatpatil02
