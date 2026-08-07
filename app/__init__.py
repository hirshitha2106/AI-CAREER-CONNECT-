"""
AI Career Connect — Application Factory
Creates and configures the Flask application instance.
"""

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager

from config import config_by_name

# ── Extensions (initialised here, bound to app in create_app) ──────────
db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.login_message_category = 'info'


def create_app(config_name: str = 'development') -> Flask:
    """Application factory — returns a fully configured Flask app."""

    app = Flask(__name__)
    app.config.from_object(config_by_name[config_name])

    # Ensure instance & upload folders exist
    import os
    os.makedirs(app.instance_path, exist_ok=True)
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    # Initialise extensions
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    # ── Register blueprints ─────────────────────────────────────────
    from app.routes.auth import auth_bp
    from app.routes.dashboard import dashboard_bp
    from app.routes.career import career_bp
    from app.routes.voice import voice_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(career_bp)
    app.register_blueprint(voice_bp)

    # ── Create DB tables on first run ───────────────────────────────
    with app.app_context():
        from app import models  # noqa: F401 — import so SQLAlchemy sees the models
        db.create_all()

    return app
