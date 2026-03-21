import traceback
from flask import Blueprint, request, jsonify
from app.services.expense_service import create_expense as expense_service_create

bp = Blueprint("expenses", __name__, url_prefix="/expenses")

@bp.route("", methods=["POST"])
def create_expense():
    new_expense = request.get_json()

    try:
        expense = expense_service_create(new_expense)

        return jsonify({
            "message": "Gasto creado exitosamente",
            "data": {
                "user_id": expense.user_id,
                "amount": expense.amount,
                "description": expense.description,
                "tag": expense.tag,
                "date": expense.date
            }
        }), 201
    except ValueError as e:
        return jsonify({"message": str(e)}), 400
    
    except Exception as e:
        return jsonify({"message": "Internal server error: " + traceback.format_exc()}), 500