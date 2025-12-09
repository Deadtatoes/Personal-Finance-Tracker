from flask_sqlalchemy import SQLAlchemy


db = SQLAlchemy()

class Expense(db.Model):
    __tablename__ = 'expenses'
    id = db.Column(db.Integer, primary_key = True)
    description = db.Column(db.String(200), nullable = False)
    amount = db.Column(db.Float, nullable = False)
    category = db.Column(db.String(100), nullable = False)
    date = db.Column(db.Date, nullable = False)
    user_id = db.Column(db.String(40), db.ForeignKey('user.id'),nullable = False)

    user = db.relationship('user', backref = 'expenses')

class User(db.Model):
    __tablename = 'user'
    id= db.Column(db.string(40), primary_key = True, nullable = False)
    first_name = db.Column(db.String(30), nullable = False)
    last_name = db.Column(db.String(30), nullable = False)
    email = db.Column(db.String(50), unique = True ,nullable = False)

user = db.relationship('user', backref = 'expenses')