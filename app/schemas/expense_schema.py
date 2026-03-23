from apiflask import Schema
from apiflask.fields import String, Integer, Float, Date
from apiflask.validators import Length, Range

class CreateExpenseSchema(Schema):
    user_id = Integer(required=True)

    amount = Float(
        required=True,
        validate=Range(min=0.1)
    )

    description = String(
        required=False,
        validate=Length(max=255)
    )

    tag = String(
        required=False,
        validate=Length(max=40)
    )
    
    date = Date(required=True)

class UpdateExpenseSchema(Schema):
    amount = Float(
        required=False,
        validate=Range(min=0.1)
    )

    description = String(
        required=False,
        validate=Length(max=255)
    )

    tag = String(
        required=False,
        validate=Length(max=40)
    )

    date = Date(required=False)

class ExpenseResponseSchema(Schema):
    id = Integer()
    user_id = Integer()
    amount = Float()
    description = String()
    tag = String()
    date = Date()

class ExpenseQuerySchema(Schema):
    user_id = Integer(required=False)

    tag = String(required=False)

    min_amount = Float(required=False, validate=Range(min=0))

    max_amount = Float(required=False, validate=Range(min=0))

    from_date = Date(required=False)

    to_date = Date(required=False)

    sort = String(required=False)