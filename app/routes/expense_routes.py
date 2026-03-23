from apiflask import APIBlueprint
from app.services.expense_service import create_expense as expense_service_create
from app.schemas.expense_schema import CreateExpenseSchema, ExpenseResponseSchema

bp = APIBlueprint("expenses", __name__, url_prefix="/expenses")

@bp.post("")
@bp.input(CreateExpenseSchema)
@bp.output(ExpenseResponseSchema, 201)
@bp.doc(responses=[400], summary="Registrar un gasto", description="Registra un gasto hecho por un usuario")
def create_expense(json_data):
    expense = expense_service_create(json_data)
    return expense