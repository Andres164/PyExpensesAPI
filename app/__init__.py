from flask import Flask
from flask_migrate import Migrate
from .config import Config
from .models import db
from app.routes.user_routes import bp as user_bp
from app.routes.expense_routes import bp as expense_bp

migrate = Migrate()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)

    app.register_blueprint(user_bp)
    app.register_blueprint(expense_bp)

    return app