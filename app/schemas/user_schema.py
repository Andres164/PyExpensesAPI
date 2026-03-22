from apiflask import Schema
from apiflask.fields import String, Integer

class UserRegisterSchema(Schema):
    email = String(required=True)
    password = String(required=True)

class UserResponseSchema(Schema):
    id = Integer()
    email = String()