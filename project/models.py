from . import db

class Users(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)

class Threads(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    incident = db.Column(db.String(100), nullable=False)

class Messages(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(255), nullable=False)
    id_user = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    id_threads = db.Column(db.Integer, db.ForeignKey('threads.id'), nullable=False)
