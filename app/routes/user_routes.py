import traceback
from apiflask import APIBlueprint, abort
from app.services.user_service import create_user
from app.services.user_service import validate_credentials
from app.services.user_service import find_user_by_email
from app.schemas.user_schema import UserRegisterSchema, UserResponseSchema

bp = APIBlueprint("users", __name__, url_prefix="/users")

@bp.post("")
@bp.input(UserRegisterSchema)
@bp.output(UserResponseSchema, status_code=201)
@bp.doc(responses=[400], summary="Registrar un usuario", description="Registra un usuario, el email no debe haberse registrado previamente")
def register(json_data):
    user = create_user(json_data)
    return user

@bp.post("/login")
@bp.input(UserRegisterSchema)
@bp.output(UserResponseSchema, status_code=200)
def login(json_data):
        user = validate_credentials(json_data)
        return user