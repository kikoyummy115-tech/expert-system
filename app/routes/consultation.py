
from flask import Blueprint, render_template, request, jsonify

from extensions import db

from app.models import Consultation, Recommendation
from app.services.question_service import (
    CONSULTATION_TOPICS,
    get_consultation_topic
)
from app.services.inference_engine import run_inference


consultation_bp = Blueprint(
    "consultation",
    __name__,
    url_prefix="/consultation"
)


@consultation_bp.route("/")
def index():

    return render_template(
        "consultation/index.html",
        topics=CONSULTATION_TOPICS
    )


@consultation_bp.route("/<topic_name>")
def start(topic_name):

    topic = get_consultation_topic(topic_name)

    if not topic:
        return "Consultation topic not found", 404

    return render_template(
        "consultation/form.html",
        topic=topic,
        topic_name=topic_name
    )


@consultation_bp.route("/submit", methods=["POST"])
def submit():

    data = request.get_json() or {}

    question = data.get("question", "").strip()
    topic_name = data.get("topic")
    facts = data.get("facts")

    topic = get_consultation_topic(topic_name)

    if not topic or not question or not isinstance(facts, dict):
        return jsonify({
            "error": "Invalid consultation data"
        }), 400

    required_fields = topic["questions"]

    for field in required_fields:

        name = field["name"]

        if name not in facts or facts[name] in (None, ""):
            return jsonify({
                "error": f"Missing information: {name}"
            }), 400

    results = run_inference(facts)

    consultation = Consultation(
        question=question,
        facts=facts
    )

    db.session.add(consultation)
    db.session.flush()

    for result in results:

        recommendation = Recommendation(
            consultation_id=consultation.id,
            rule_id=result["rule_id"],
            conclusion=result["conclusion"],
            explanation=result["explanation"]
        )

        db.session.add(recommendation)

    db.session.commit()

    return jsonify({
        "success": True,
        "consultation_id": consultation.id,
        "recommendations": results
    })
