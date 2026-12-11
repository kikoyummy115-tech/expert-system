from datetime import datetime, timezone
from extensions import db
import uuid

class Knowledge(db.Model):
    __tablename__ = "knowledge"

    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))

    title = db.Column(
        db.String(200),
        nullable=False
    )

    content = db.Column(
        db.Text,
        nullable=False
    )

    keywords = db.Column(
        db.String(500)
    )
    
    is_published = db.Column(
        db.Boolean,
        default=False,
        nullable=False
    )

    category_id = db.Column(
        db.String(36),
        db.ForeignKey("categories.id"),
        nullable=False
    )

    updated_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc)
    )


    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    category = db.relationship(
        "Category",
        back_populates="knowledge"
    )