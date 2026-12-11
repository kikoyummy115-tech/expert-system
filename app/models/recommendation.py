from extensions import db
import uuid

class Recommendation(db.Model):
    __tablename__ = "recommendations"

    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))

    consultation_id = db.Column(
        db.String(36),
        db.ForeignKey("consultations.id"),
        nullable=False
    )

    rule_id = db.Column(
        db.String(36),
        db.ForeignKey("expert_rules.id"),
        nullable=False
    )

    conclusion = db.Column(
        db.String(255),
        nullable=False
    )

    explanation = db.Column(
        db.Text,
        nullable=False
    )

    consultation = db.relationship(
        "Consultation",
        back_populates="recommendations"
    )