"""Day 1 API entry point for MahaSahayak AI."""

from fastapi import FastAPI

app = FastAPI(
    title="MahaSahayak AI API",
    description="A farmer-focused assistant for understanding Maharashtra government schemes.",
    version="0.1.0",
)


@app.get("/", tags=["General"])
def read_root() -> dict[str, str]:
    """Return a welcome message."""
    return {
        "message": "Welcome to MahaSahayak AI",
        "project_stage": "Day 1 - foundation",
    }


@app.get("/health", tags=["General"])
def health_check() -> dict[str, str]:
    """Basic health check used to confirm that the API is running."""
    return {"status": "ok"}
