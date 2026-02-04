from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required,current_user
from app import db
from app.models import Post, User
from app.main import main_bp
 
main_bp = Blueprint( 'main' , __name__)

# 🏠 HOME PAGE — Show All Posts + Blog Stats
@main_bp.route('/')
def home():
    posts = Post.query.order_by(Post.date_posted.desc()).all()

    # 📊 Blog Statistics
    total_posts = Post.query.count()
    total_users = User.query.count()

    stats = {
        "total_posts": total_posts,
        "total_users": total_users
    }

    return render_template('home.html', posts=posts, stats=stats)


# ℹ️ ABOUT PAGE
@main_bp.route('/about')
def about():
    return render_template('about.html')


# 📝 CREATE NEW POST
@main_bp.route('/post/new', methods=['GET', 'POST'])
def new_post():
    if request.method == 'POST':
        title = request.form.get('title')
        content = request.form.get('content')

        if not title or not content:
            flash("Title and Content are required!", "danger")
            return redirect(url_for('main.new_post'))

        # ⚠️ Temporary user (until login system added)
        user = User.query.first()
        if not user:
            user = User(username="Admin", email="admin@test.com", password="1234")
            db.session.add(user)
            db.session.commit()

        post = Post(title=title, content=content, author=user)
        db.session.add(post)
        db.session.commit()

        flash("Post created successfully!", "success")
        return redirect(url_for('main.home'))

    return render_template('create_post.html')


# 📬 NEWSLETTER SUBSCRIBE
@main_bp.route('/subscribe', methods=['POST'])
def subscribe():
    email = request.form.get('email')

    if email:
        flash("Subscribed successfully!", "success")
    else:
        flash("Please enter a valid email", "danger")

    return redirect(url_for('main.home'))
