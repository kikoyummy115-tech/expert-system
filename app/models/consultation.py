from datetime import datetime
from extensions import db
import uuid

class Consultation(db.Model):
    __tablename__ = "consultations"

    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))

    question = db.Column(
        db.Text,
        nullable=False
    )

    facts = db.Column(
        db.JSON,
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    recommendations = db.relationship(
        "Recommendation",
        back_populates="consultation",
        cascade="all, delete-orphan"
    )