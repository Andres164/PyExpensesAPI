from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
#from app import db

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(100), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(
        db.DateTime,
        default=datetime.now(datetime.UTC),
        nullable=False
    )

    expenses = db.relationship("Expense", backref="user", lazy=True)