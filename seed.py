from app import create_app
from extensions import db

from app.models import (
    Category,
    ExpertRule,
    RuleCondition,
    RuleConclusion
)


app = create_app()


with app.app_context():

    category = Category(
        name="Event Management",
        description="Expert knowledge for managing events"
    )

    db.session.add(category)
    db.session.flush()

    rule = ExpertRule(
        name="Low Attendance Rule",
        description="Detect low attendance and limited marketing",
        category_id=category.id,
        priority=10
    )

    db.session.add(rule)
    db.session.flush()

    conditions = [
        RuleCondition(
            rule_id=rule.id,
            fact_name="attendance",
            operator="<",
            expected_value="50"
        ),
        RuleCondition(
            rule_id=rule.id,
            fact_name="marketing_budget",
            operator="==",
            expected_value="low"
        )
    ]

    conclusion = RuleConclusion(
        rule_id=rule.id,
        conclusion="Increase targeted marketing",
        explanation=(
            "Attendance is low and marketing investment "
            "is limited. Improve targeted promotion."
        )
    )

    db.session.add_all(conditions)
    db.session.add(conclusion)

    db.session.commit()

    print("Expert knowledge seeded.")