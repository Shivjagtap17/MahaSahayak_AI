
"""MahaSahayak AI - FastAPI application."""

from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session, selectinload

from backend.app.database import get_db
from backend.app.models import Scheme

app = FastAPI(
    title="MahaSahayak AI API",
    description="An AI assistant to help students understand government schemes.",
    version="0.2.0",
)


@app.get("/", tags=["General"])
def read_root() -> dict[str, str]:
    return {
        "message": "Welcome to MahaSahayak AI",
        "project_stage": "MAHA-003 - FastAPI database integration",
    }


@app.get("/health", tags=["General"])
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/schemes", tags=["Schemes"])
def get_schemes(db: Session = Depends(get_db)):
    """Retrieve all schemes from PostgreSQL."""

    schemes = db.query(Scheme).order_by(Scheme.scheme_id).all()

    return [
        {
            "scheme_id": scheme.scheme_id,
            "scheme_code": scheme.scheme_code,
            "scheme_name": scheme.scheme_name,
            "department": scheme.department,
            "category": scheme.category,
            "description": scheme.description,
            "benefit_summary": scheme.benefit_summary,
            "verification_status": scheme.verification_status,
        }
        for scheme in schemes
    ]


@app.get("/schemes/{scheme_id}", tags=["Schemes"])
def get_scheme_by_id(
    scheme_id: int,
    db: Session = Depends(get_db),
):
    """Retrieve one scheme with its rules and documents."""

    scheme = (
        db.query(Scheme)
        .options(
            selectinload(Scheme.eligibility_rules),
            selectinload(Scheme.required_documents),
        )
        .filter(Scheme.scheme_id == scheme_id)
        .first()
    )

    if scheme is None:
        raise HTTPException(
            status_code=404,
            detail="Scheme not found",
        )

    return {
        "scheme_id": scheme.scheme_id,
        "scheme_code": scheme.scheme_code,
        "scheme_name": scheme.scheme_name,
        "department": scheme.department,
        "category": scheme.category,
        "description": scheme.description,
        "benefit_summary": scheme.benefit_summary,
        "verification_status": scheme.verification_status,
        "eligibility_rules": [
            {
                "rule_id": rule.rule_id,
                "rule_description": rule.rule_description,
                "verification_status": rule.verification_status,
            }
            for rule in scheme.eligibility_rules
        ],
        "required_documents": [
            {
                "document_id": document.document_id,
                "document_name": document.document_name,
                "is_mandatory": document.is_mandatory,
            }
            for document in scheme.required_documents
        ],
    }