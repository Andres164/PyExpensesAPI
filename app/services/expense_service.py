import math
from app.models import db, Expense, User
from app.exceptions.exceptions import AppError, NotFoundError
from app.models import Expense, User
from app.models import db

ALLOWED_SORT_FIELDS = {
    "amount": Expense.amount,
    "date": Expense.date,
    "tag": Expense.tag
}

def get_expense_by_id(expense_id):
    expense = db.session.get(Expense, expense_id)

    if not expense:
        raise NotFoundError("Gasto no encontrado")

    return expense

def get_expenses(filters):
    user_id = filters.get("user_id")
    tag = filters.get("tag")
    min_amount = filters.get("min_amount")
    max_amount = filters.get("max_amount")
    from_date = filters.get("from_date")
    to_date = filters.get("to_date")
    sorts = filters.get("sort")

    query = db.session.query(Expense) # TODO: change query implementation, currently using LEGACY method for querying data

    # FILTERING
    if user_id:
        query = query.filter(Expense.user_id == user_id)

    if tag:
        query = query.filter(Expense.tag.ilike(tag))

    if min_amount is not None and max_amount is not None and min_amount > max_amount:
        raise AppError("El rango minimo del gasto debe ser inferior o igual al rango maximo")
    if min_amount is not None:
        query = query.filter(Expense.amount >= min_amount)
    if max_amount is not None:
        query = query.filter(Expense.amount <= max_amount)

    if from_date and to_date and from_date > to_date:
        raise AppError("El rango minimo de fecha debe ser inferior o igual al rango maximo")
    if from_date:
        query = query.filter(Expense.date >= from_date)
    if to_date:
        query = query.filter(Expense.date <= to_date)

    # Sorting
    for sort in sorts.split(","):
        is_descending = sort.startswith("-")
        field_name = sort[1:] if is_descending else sort

        column = ALLOWED_SORT_FIELDS.get(field_name)

        if not column:
            raise AppError(f"Opcion de ordenamiento invalida: {field_name}")
        
        if is_descending:
            query = query.order_by(column.desc())
        else:
            query = query.order_by(column.asc())

    # Pagination
    max_page_size = 50
    page = filters.get("page")
    page_size = filters.get("page_size") if filters.get("page_size") <= max_page_size else max_page_size

    total = query.count()
    total_pages = math.ceil(total / page_size) if total > 0 else 1
    if page > total_pages:
        raise AppError(f"El numero de pagina solicitado esta fuera del rango existente, la ultima pagina es: {total_pages}")

    expenses = query.offset((page - 1) * page_size).limit(page_size).all()


    return {
        "data": expenses,
        "pagination": {
            "current_page": page,
            "page_size": page_size,
            "total_items": total,
            "total_pages": total_pages
        }
    }

def create_expense(new_expense):
    user_id = new_expense.get("user_id")
    amount = new_expense.get("amount")
    description = new_expense.get("description")
    tag = new_expense.get("tag")
    date = new_expense.get("date")

    user = db.session.get(User, user_id) # TODO: Change all instances of db.session.query as it is legacy
    if not user:
        raise AppError("El usuario con el que se intenta ligar el gasto no existe")
    
    expense = Expense(
        user_id=user_id,
        amount=amount,
        description=description,
        tag=tag,
        date=date
    )

    db.session.add(expense)
    db.session.commit()

    return expense

def update_expense(expense_id, updated_expense):    
    amount = updated_expense.get("amount")
    description = updated_expense.get("description")
    tag = updated_expense.get("tag")
    date = updated_expense.get("date")

    expense = db.session.get(Expense, expense_id)
    if not expense:
        raise NotFoundError("Gasto no encontrado")

    if "amount" in updated_expense:
        expense.amount = amount

    if "description" in updated_expense:
        expense.description = description

    if "tag" in updated_expense:
        expense.tag = tag

    if "date" in updated_expense:
        expense.date = date

    db.session.commit()

    return expense

def delete_expense(expense_id):
    expense_to_delete = db.session.get(Expense, expense_id)
    if not expense_to_delete:
        raise NotFoundError()
    
    db.session.delete(expense_to_delete)
    db.session.commit()