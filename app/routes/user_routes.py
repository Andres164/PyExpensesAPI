import traceback
from flask import Blueprint, request, jsonify
from app.services.user_service import create_user as user_service_create
from app.services.user_service import validate_credentials
from app.services.user_service import find_user_by_email

bp = Blueprint("users", __name__, url_prefix="/users")

# TODO: Move controller logic to it's own class, this file should only handle routing
@bp.route("", methods=["POST"])
def create_user():
    new_user = request.get_json()

    try:
        email = new_user.get("email")
        password = new_user.get("password")

        if not email or not password:
            raise ValueError("El correo y contraseña son campos requeridos") # TODO: Validation should be performed in its own class for a clean separation of concerns
        
        user = user_service_create(new_user)

        return jsonify({
            "message": "Usuario creado exitosamente",
            "data": {
                "id": user.id,
                "email": user.email # TODO: Should not map the user to JSON manually
            }
        }), 201
    # TODO: catch custom exception on email conflict to return 409 Conflict Status Code
    except ValueError as e:
        return jsonify({"message": str(e)}), 400
    
    except Exception as e:
        return jsonify({"message":"Internal server error: " + str(e)}), 500

@bp.route("/login", methods=["POST"])
def login():
    log_in_user = request.get_json()

    try:
        email = log_in_user.get("email")
        password = log_in_user.get("password")

        if not email or not password:
            raise ValueError("El correo y contraseña son campos requeridos") # TODO: Validation should be performed in its own class for a clean separation of concerns
        
        if not validate_credentials(email, password):
            return jsonify({
                "message":"Usuario y/o contraseña incorrecto"
            }), 401 # Unauthorized

        user = find_user_by_email(email)
        return jsonify({
            "message":"Credenciales validas",
            "data": {
                "id": user.id,
                "email": user.email
            }
        }), 200
    
    except ValueError as e:
        return jsonify({"message": str(e)}), 400
    
    except Exception as e:
        return jsonify({"message":"Internal server error: " + traceback.format_exc()}), 500