from app.posts import posts_bp

@posts_bp.route("/")
def all_posts():
    return "All Posts Page"
