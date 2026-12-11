from flask import Blueprint, render_template, request

from app.models import Knowledge, Category


public_bp = Blueprint(
    "public",
    __name__
)


@public_bp.route("/")
def home():

    categories = Category.query.all()

    recent_articles = Knowledge.query.filter_by(
        is_published=True
    ).order_by(
        Knowledge.created_at.desc()
    ).limit(6).all()

    return render_template(
        "public/index.html",
        categories=categories,
        articles=recent_articles
    )


@public_bp.route("/knowledge")
def knowledge_list():

    articles = Knowledge.query.filter_by(
        is_published=True
    ).order_by(
        Knowledge.created_at.desc()
    ).all()

    return render_template(
        "public/knowledge.html",
        articles=articles
    )


@public_bp.route("/knowledge/<knowledge_id>")
def knowledge_detail(knowledge_id):

    article = Knowledge.query.filter_by(
        id=knowledge_id,
        is_published=True
    ).first_or_404()

    return render_template(
        "public/detail.html",
        article=article
    )


@public_bp.route("/search")
def search():

    query = request.args.get("q", "").strip()

    articles = []

    if query:

        articles = Knowledge.query.filter(
            Knowledge.is_published.is_(True),
            Knowledge.title.ilike(f"%{query}%")
        ).all()

    return render_template(
        "public/knowledge.html",
        articles=articles,
        query=query
    )



@public_bp.route("/categories/<category_id>")
def category_detail(category_id):

    category = Category.query.get_or_404(category_id)

    articles = Knowledge.query.filter_by(
        category_id=category.id,
        is_published=True
    ).all()

    return render_template(
        "public/knowledge.html",
        articles=articles,
        query=""
    )