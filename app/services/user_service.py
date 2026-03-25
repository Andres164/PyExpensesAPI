from werkzeug.security import generate_password_hash
from werkzeug.security import check_password_hash
from app.models import db, User
from app.exceptions.exceptions import ConflictError, UnauthorizedError

def find_user_by_email(email) -> User:
    user = User.query.filter_by(email=email).first()

    if not user:
        return None
    
    return user

def create_user(new_user):
    email = new_user.get("email")
    username = new_user.get("username")
    password = new_user.get("password")

    existing_user = User.query.filter_by(email=email).first()
    if existing_user:
        raise ConflictError("Este email ya fue previamente registrado")
    
    is_username_taken = User.query.filter_by(username=username).first() is not None
    if is_username_taken:
        raise ConflictError("Este nombre de usuario ya esta en uso")
    
    password_hash = generate_password_hash(password)

    user = User(
        email=email,
        username=username,
        password_hash=password_hash
    ) # TODO: Move mapping logic into a UserMapper class, from DTO to Model

    db.session.add(user)
    db.session.commit()

    return user

def validate_credentials(credentials):
    email = credentials.get("email")
    password = credentials.get("password")
    
    user = find_user_by_email(email)
    if not user or not check_password_hash(user.password_hash, password):
        raise UnauthorizedError("Usuario y/o contraseña incorrecto")

    return user
