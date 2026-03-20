from flask import Blueprint, request, jsonify
from app.services.user_service import create_user as user_service_create

bp = Blueprint("users", __name__, url_prefix="/users")

# TODO: Move controller logic to it's own class, this file should only handle routing
@bp.route("", methods=["POST"])
def create_user():
    data = request.get_json()

    try:
        user = user_service_create(data)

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