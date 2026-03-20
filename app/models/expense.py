from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
#from app import db

db = SQLAlchemy()

class Expense(db.Model):
    __tablename__ = "expenses"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        index=True
    )
    amount = db.Column(db.Numeric(10, 2), nullable=False)
    description = db.Column(db.String(255), nullable=True)
    tag = db.Column(db.String(40), nullable=True, index=True)
    date = db.Column(db.Date, nullable=False)
    created_at = db.Column(
        db.DateTime,
        default=datetime.now(datetime.UTC),
        nullable=False
    )