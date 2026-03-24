from apiflask import APIBlueprint
from app.services.expense_service import get_expense_by_id, get_expenses, create_expense as expense_service_create, update_expense, delete_expense
from app.schemas.expense_schema import CreateExpenseSchema, ExpenseResponseSchema, ExpenseQuerySchema, UpdateExpenseSchema, ExpensePaginatedResponseSchema
from app.utils.pagination_builder import build_pagination_links

bp = APIBlueprint("expenses", __name__, url_prefix="/expenses")

@bp.get("/<int:expense_id>")
@bp.output(ExpenseResponseSchema)
@bp.doc(responses=[404], summary="Obtener un gasto", description="Busca un gasto con el id proporcionado")
def get_expense(expense_id):
    return get_expense_by_id(expense_id)

@bp.get("")
@bp.input(ExpenseQuerySchema, location="query")
@bp.output(ExpensePaginatedResponseSchema)
@bp.doc(responses=[400], summary="Obtener una lista de gastos", description="Obten una lista de gastos opcionalmente filtrados.")
def get_expenses_route(query_data):
    paginated_expenses = get_expenses(query_data)
    
    links = build_pagination_links(
        "expenses",
        paginated_expenses.pagination.page,
        paginated_expenses.pagination.page_size,
        paginated_expenses.pagination.total_pages,
        query_data
    )
    return {
        "data": paginated_expenses.data,
        "pagination": paginated_expenses.pagination,
        "links": links
    }

@bp.post("")
@bp.input(CreateExpenseSchema)
@bp.output(ExpenseResponseSchema, 201)
@bp.doc(responses=[400], summary="Registrar un gasto", description="Registra un gasto hecho por un usuario")
def create_expense(json_data):
    return expense_service_create(json_data)

@bp.patch("/<int:expense_id>")
@bp.input(UpdateExpenseSchema)
@bp.output(ExpenseResponseSchema)
@bp.doc(responses=[400, 404], summary="Actualizar un gasto", description="Actualiza un gasto existente, es posible actualizar parcialmente, esto quiere decir que puede actualizar de un campo o mas a la vez")
def patch_expense(expense_id, json_data):
    return update_expense(expense_id, json_data)

@bp.delete("/<int:expense_id>")
@bp.output(ExpenseResponseSchema, 204)
@bp.doc(responses=[404], summary="Eliminar un gasto", description="Elimina un gasto existente")
def delete_expense_route(expense_id):
    delete_expense(expense_id)