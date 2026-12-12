
from datetime import date, datetime

from sqlalchemy import (
    BigInteger,
    Boolean,
    Date,
    DateTime,
    ForeignKey,
    Identity,
    String,
    Text,
    text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.app.database import Base


class Scheme(Base):
    __tablename__ = "schemes"

    scheme_id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True
    )

    scheme_code: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False
    )

    scheme_name: Mapped[str] = mapped_column(
        String(250),
        nullable=False
    )

    department: Mapped[str | None] = mapped_column(String(150))
    category: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[str | None] = mapped_column(Text)
    benefit_summary: Mapped[str | None] = mapped_column(Text)
    official_source: Mapped[str | None] = mapped_column(Text)

    verification_status: Mapped[str | None] = mapped_column(
        String(30),
        server_default=text("'needs_review'")
    )

    source_checked_at: Mapped[date | None] = mapped_column(Date)

    created_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        server_default=text("CURRENT_TIMESTAMP")
    )

    eligibility_rules: Mapped[list["EligibilityRule"]] = relationship(
        back_populates="scheme",
        cascade="all, delete-orphan",
        passive_deletes=True
    )

    required_documents: Mapped[list["RequiredDocument"]] = relationship(
        back_populates="scheme",
        cascade="all, delete-orphan",
        passive_deletes=True
    )


class EligibilityRule(Base):
    __tablename__ = "eligibility_rules"

    rule_id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True
    )

    scheme_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("schemes.scheme_id", ondelete="CASCADE"),
        nullable=False
    )

    rule_description: Mapped[str] = mapped_column(Text, nullable=False)

    verification_status: Mapped[str | None] = mapped_column(
        String(30),
        server_default=text("'needs_review'")
    )

    source_reference: Mapped[str | None] = mapped_column(Text)

    scheme: Mapped["Scheme"] = relationship(
        back_populates="eligibility_rules"
    )


class RequiredDocument(Base):
    __tablename__ = "required_documents"

    document_id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True
    )

    scheme_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("schemes.scheme_id", ondelete="CASCADE"),
        nullable=False
    )

    document_name: Mapped[str] = mapped_column(
        String(200),
        nullable=False
    )

    is_mandatory: Mapped[bool | None] = mapped_column(
        Boolean,
        server_default=text("TRUE")
    )

    source_reference: Mapped[str | None] = mapped_column(Text)

    scheme: Mapped["Scheme"] = relationship(
        back_populates="required_documents"
    )
