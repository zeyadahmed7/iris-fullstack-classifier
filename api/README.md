
# Iris Full-Stack Classifier

A full-stack Iris flower classification application using FastAPI, Streamlit, PostgreSQL, and Docker Compose.

## Features
- Predict Iris flower species using four measurements.
- Streamlit web interface.
- FastAPI prediction endpoint.
- PostgreSQL inference logging.
- Docker Compose deployment.

## Input Features
- Sepal Length (cm)
- Sepal Width (cm)
- Petal Length (cm)
- Petal Width (cm)

## Prediction Classes
- Setosa
- Versicolor
- Virginica

## Project Structure
```text
iris-fullstack-classifier/
├── api/
│   ├── model/
│   ├── main.py
│   ├── Dockerfile
│   ├── requirements.txt
│   └── .env
├── ui/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
├── compose.yaml
└── README.md
```

## Run with Docker Compose

Make sure Docker Desktop is running.

```bash
docker compose up --build
```

## Access the Application

- Streamlit UI: http://localhost:8501
- FastAPI Docs: http://localhost:8000/docs

## Database

PostgreSQL 16 Alpine is used to store inference records.

Database name: iris

Table: inferences

Each record stores the input measurements, prediction, and timestamp.
