from apiflask import APIFlask
from flask_cors import CORS
from flask_migrate import Migrate
from .config import Config
from .models import db
from app.routes.user_routes import bp as user_bp
from app.routes.expense_routes import bp as expense_bp
from app.exceptions.exceptions import AppError

migrate = Migrate()

def create_app():
    app = APIFlask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)

    # CORS
    CORS(app)

    @app.errorhandler(AppError)
    def handle_app_error(error):
        return {
            "message": error.message
        }, error.status_code

    app.register_blueprint(user_bp)
    app.register_blueprint(expense_bp)

    # Swagger UI config
    app.config['TITLE'] = 'PyExpenses API'
    app.config['VERSION'] = '0.1.0'

    return app