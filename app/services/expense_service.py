from app.models import db, Expense, User
from app.exceptions.exceptions import AppError

def create_expense(new_expense):
    user_id = new_expense.get("user_id")
    amount = new_expense.get("amount")
    description = new_expense.get("description")
    tag = new_expense.get("tag")
    date = new_expense.get("date")

    user = User.query.get(user_id) # TODO: Change all instances of Model.query.get as it is legacy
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