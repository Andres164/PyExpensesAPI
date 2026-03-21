from app.models import db, User
from werkzeug.security import generate_password_hash
from werkzeug.security import check_password_hash

def find_user_by_email(email) -> User:
    user = User.query.filter_by(email=email).first()

    if not user:
        return None
    
    return user

def create_user(new_user):
    email = new_user.get("email")
    password = new_user.get("password")

    existing_user = User.query.filter_by(email=email).first()
    if existing_user:
        raise ValueError("Este email ya fue previamente registrado") # TODO: Raise custom error to return a 409 Conflict in the controller layer
    
    password_hash = generate_password_hash(password)

    user = User(
        email=email,
        password_hash=password_hash
    ) # TODO: Move mapping logic into a UserMapper class, from DTO to Model

    db.session.add(user)
    db.session.commit()

    return user

def validate_credentials(email, password):
    user = find_user_by_email(email)
    if not user:
        return False
    if not check_password_hash(user.password_hash, password):
        return False
    
    return True
