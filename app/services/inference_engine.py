from app.models.rule import ExpertRule


def compare_values(actual, operator, expected):
    try:
        actual_num = float(actual)
        expected_num = float(expected)

        numeric = True

    except (ValueError, TypeError):
        numeric = False

    if numeric:
        if operator == "==":
            return actual_num == expected_num

        if operator == ">":
            return actual_num > expected_num

        if operator == "<":
            return actual_num < expected_num

        if operator == ">=":
            return actual_num >= expected_num

        if operator == "<=":
            return actual_num <= expected_num

        if operator == "!=":
            return actual_num != expected_num


    actual = str(actual).lower()
    expected = str(expected).lower()

    if operator == "==":
        return actual == expected

    if operator == "!=":
        return actual != expected

    if operator == "contains":
        return expected in actual

    return False


def evaluate_rule(rule, facts):

    for condition in rule.conditions:

        fact_value = facts.get(condition.fact_name)

        if fact_value is None:
            return False

        matched = compare_values(
            fact_value,
            condition.operator,
            condition.expected_value
        )

        if not matched:
            return False

    return True


def run_inference(facts):

    rules = ExpertRule.query.filter_by(
        enabled=True
    ).order_by(
        ExpertRule.priority.desc()
    ).all()

    results = []

    for rule in rules:

        if evaluate_rule(rule, facts):

            for conclusion in rule.conclusions:

                results.append({
                    "rule_id": rule.id,
                    "rule_name": rule.name,
                    "conclusion": conclusion.conclusion,
                    "explanation": conclusion.explanation,
                    "knowledge": ({
                        "id": conclusion.knowledge.id,
                        "title": conclusion.knowledge.title
                    }
                    if conclusion.knowledge
                    and conclusion.knowledge.is_published
                    else None)
                })

    return results