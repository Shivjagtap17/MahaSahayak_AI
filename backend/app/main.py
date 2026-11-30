"""Day 1 API entry point for MahaSahayak AI."""

from fastapi import FastAPI

# Create FastAPI application
app = FastAPI(
    title="MahaSahayak AI API",
    description="Farmer Scheme Assistant",
    version="0.1.0"
)

# Home endpoint
@app.get("/")
def read_root():
    return {
        "message": "Welcome to MahaSahayak AI",
        "project_stage": "Day 1 - foundation"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "ok"}
