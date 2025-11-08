from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

# create an instance from the database
db = SQLAlchemy()

# create class for User with attributes: id, username, password, is_admin
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    is_admin = db.Column(db.Boolean, default=False)

# create class for Pet with attributes: id, name, species, age, description, image_url, adopted
class Pet(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    species = db.Column(db.String(80), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    description = db.Column(db.String(200))
    image_url = db.Column(db.String(300))
    adopted = db.Column(db.Boolean, default=False)
