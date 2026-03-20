from app.models import db, User
from werkzeug.security import generate_password_hash

def create_user(newUser):
    email = newUser.get("email")
    password = newUser.get("password")

    if not email or not password:
        raise ValueError("El correo y contraseña son campos requeridos") # TODO: Validation should be performed in its own class for a clean separation of concerns
    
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