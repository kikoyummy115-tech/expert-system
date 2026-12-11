from extensions import db
import uuid

class Category(db.Model):
    __tablename__ = "categories"

    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()) )
    name = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )
    description = db.Column(db.Text)

    knowledge = db.relationship(
        "Knowledge",
        back_populates="category",
        cascade="all, delete-orphan"
    )

    rules = db.relationship(
        "ExpertRule",
        back_populates="category"
    )

    def __repr__(self):
        return f"<Category {self.name}>"