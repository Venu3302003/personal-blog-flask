from flask import Blueprint
comments_bp = Blueprint("comments", __name__, url_prefix="/comments")

from app.comments import routes
