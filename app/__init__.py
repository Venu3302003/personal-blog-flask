from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

db = SQLAlchemy()
login_manager = LoginManager()
login_manager.login_view = "auth.login"   # where to go if not logged in


def create_app():
    app = Flask(__name__)

    app.config["SECRET_KEY"] = "your_secret_key"
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///blog.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    login_manager.init_app(app)

    # 🔥 Import Blueprints from routes files
    from app.main.routes import main_bp
    from app.auth.routes import auth_bp

    # 🔥 Register Blueprints
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)

    return app
