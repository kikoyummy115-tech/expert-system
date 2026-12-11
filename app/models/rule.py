from extensions import db
import uuid

class ExpertRule(db.Model):
    __tablename__ = "expert_rules"

    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))

    name = db.Column(
        db.String(200),
        nullable=False
    )

    description = db.Column(db.Text)

    category_id = db.Column(
        db.String(36),
        db.ForeignKey("categories.id"),
        nullable=False
    )

    priority = db.Column(
        db.Integer,
        default=1
    )

    enabled = db.Column(
        db.Boolean,
        default=True
    )

    category = db.relationship(
        "Category",
        back_populates="rules"
    )

    conditions = db.relationship(
        "RuleCondition",
        back_populates="rule",
        cascade="all, delete-orphan"
    )

    conclusions = db.relationship(
        "RuleConclusion",
        back_populates="rule",
        cascade="all, delete-orphan"
    )


class RuleCondition(db.Model):
    __tablename__ = "rule_conditions"

    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))

    rule_id = db.Column(
        db.String(36),
        db.ForeignKey("expert_rules.id"),
        nullable=False
    )

    fact_name = db.Column(
        db.String(100),
        nullable=False
    )

    operator = db.Column(
        db.String(20),
        nullable=False
    )

    expected_value = db.Column(
        db.String(255),
        nullable=False
    )

    rule = db.relationship(
        "ExpertRule",
        back_populates="conditions"
    )


class RuleConclusion(db.Model):
    __tablename__ = "rule_conclusions"

    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))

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

    rule = db.relationship(
        "ExpertRule",
        back_populates="conclusions"
    )