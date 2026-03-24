from apiflask import Schema
from apiflask.fields import String, Integer, Float, Date, List, Nested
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

class PaginationSchema(Schema):
    current_page = Integer()
    page_size = Integer()
    total_items = Integer()
    total_pages = Integer()

class PaginationLinksSchema(Schema):
    self = String()
    first = String()
    prev = String(allow_none=True)
    next = String(allow_none=True)
    last = String()

class ExpensePaginatedResponseSchema(Schema):
    data = List(Nested(ExpenseResponseSchema))
    pagination = Nested(PaginationSchema)
    links = Nested(PaginationLinksSchema)

class ExpenseQuerySchema(Schema):
    user_id = Integer(required=False)
    tag = String(required=False)
    min_amount = Float(required=False, validate=Range(min=0))
    max_amount = Float(required=False, validate=Range(min=0))
    from_date = Date(required=False)
    to_date = Date(required=False)

    sort = String(required=False, load_default="-date")

    page = Integer(
        required=False,
        load_default=1,
        validate=Range(min=1)
    )
    page_size = Integer(
        required=False,
        load_default=10,
        validate=Range(min=1)
    )