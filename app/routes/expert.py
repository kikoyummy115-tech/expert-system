from flask import Blueprint, request, jsonify, render_template, flash, redirect, url_for

from extensions import db

from app.models import (
    Category,
    Knowledge,
    ExpertRule,
    RuleCondition,
    RuleConclusion,
    Consultation,
    Recommendation
)

from app.services.inference_engine import run_inference


expert_bp = Blueprint(
    "expert",
    __name__,
    url_prefix="/api"
)


@expert_bp.route("/categories", methods=["GET"])
def get_categories():

    categories = Category.query.all()

    return jsonify([
        {
            "id": c.id,
            "name": c.name,
            "description": c.description
        }
        for c in categories
    ])


# Knowledge CRUD OPERATION

@expert_bp.route("/knowledge")
def knowledge_list():

    knowledge = Knowledge.query.order_by(
        Knowledge.updated_at.desc()
    ).all()

    return render_template(
        "expert/knowledge_list.html",
        knowledge=knowledge
    )
    
@expert_bp.route("/knowledge/create", methods=["GET", "POST"])
def knowledge_create():

    categories = Category.query.order_by(
        Category.name
    ).all()

    if request.method == "POST":

        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()
        keywords = request.form.get("keywords", "").strip()
        category_id = request.form.get("category_id")

        category = db.session.get(Category, category_id)

        if not title or not content or not category:
            flash("Please complete all required fields.", "error")

            return render_template(
                "expert/knowledge_form.html",
                categories=categories,
                article=None
            )

        article = Knowledge(
            title=title,
            content=content,
            keywords=keywords,
            category_id=category.id,
            is_published=False
        )

        db.session.add(article)
        db.session.commit()

        flash("Knowledge created successfully.", "success")

        return redirect(
            url_for("expert.knowledge_list")
        )

    return render_template(
        "expert/knowledge_form.html",
        categories=categories,
        article=None
    )
    
@expert_bp.route(
    "/knowledge/<knowledge_id>/edit",
    methods=["GET", "POST"]
)
def knowledge_edit(knowledge_id):

    article = db.get_or_404(Knowledge, knowledge_id)

    categories = Category.query.order_by(
        Category.name
    ).all()

    if request.method == "POST":

        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()
        keywords = request.form.get("keywords", "").strip()
        category_id = request.form.get("category_id")

        category = db.session.get(Category, category_id)

        if not title or not content or not category:
            flash("Please complete all required fields.", "error")

            return render_template(
                "expert/knowledge_form.html",
                categories=categories,
                article=article
            )

        article.title = title
        article.content = content
        article.keywords = keywords
        article.category_id = category.id

        db.session.commit()

        flash("Knowledge updated successfully.", "success")

        return redirect(
            url_for("expert.knowledge_list")
        )

    return render_template(
        "expert/knowledge_form.html",
        categories=categories,
        article=article
    )
    
@expert_bp.route(
    "/knowledge/<knowledge_id>/delete",
    methods=["POST"]
)
def knowledge_delete(knowledge_id):

    article = db.get_or_404(Knowledge, knowledge_id)

    db.session.delete(article)
    db.session.commit()

    flash("Knowledge deleted.", "success")

    return redirect(
        url_for("expert.knowledge_list")
    )

@expert_bp.route(
    "/knowledge/<knowledge_id>/publish",
    methods=["POST"]
)
def knowledge_publish(knowledge_id):

    article = db.get_or_404(Knowledge, knowledge_id)

    article.is_published = not article.is_published
    db.session.commit()
    flash("Publication status updated.", "success")

    return redirect(
        url_for("expert.knowledge_list")
    )

@expert_bp.route("/consult", methods=["POST"])
def consult():

    data = request.get_json() or {}

    question = data.get("question")
    facts = data.get("facts")

    if not question or not isinstance(facts, dict):
        return jsonify({
            "error": "Question and facts are required"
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
        "consultation_id": consultation.id,
        "question": question,
        "facts": facts,
        "recommendations": results
    })


@expert_bp.route("/consultations/<consultation_id>", methods=["GET"])
def get_consultation(consultation_id):

    consultation = db.session.get(
        Consultation,
        consultation_id
    )

    if not consultation:
        return jsonify({"error": "Not found"}), 404

    return jsonify({
        "id": consultation.id,
        "question": consultation.question,
        "facts": consultation.facts,
        "recommendations": [
            {
                "conclusion": r.conclusion,
                "explanation": r.explanation
            }
            for r in consultation.recommendations
        ]
    })