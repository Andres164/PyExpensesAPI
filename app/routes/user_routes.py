from apiflask import APIBlueprint
from app.services.user_service import find_user_by_email, create_user, validate_credentials
from app.schemas.user_schema import UserRegisterSchema, UserResponseSchema, UserCredentialsSchema

bp = APIBlueprint("users", __name__, url_prefix="/users")

@bp.get("/<string:email>")
@bp.output(UserResponseSchema, status_code=200)
@bp.doc(responses=[400, 404], summary="Obtener un usuario por su email", description="Busca un usuario con el email dado")
def get_user(email):
    return find_user_by_email(email)

@bp.post("")
@bp.input(UserRegisterSchema)
@bp.output(UserResponseSchema, status_code=201)
@bp.doc(responses=[400], summary="Registrar un usuario", description="Registra un usuario, el email no debe haberse registrado previamente")
def register(json_data):
    return create_user(json_data)

@bp.post("/login")
@bp.input(UserCredentialsSchema)
@bp.output(UserResponseSchema, status_code=200)
def login(json_data):
    return validate_credentials(json_data)