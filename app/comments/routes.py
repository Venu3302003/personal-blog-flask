from flask import render_template
from app.comments import comments_bp

@comments_bp.route("/")
def comments_home():
    return "Comments Home Page"
