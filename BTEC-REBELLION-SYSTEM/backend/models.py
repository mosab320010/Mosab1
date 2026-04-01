from flask_sqlalchemy import SQLAlchemy
import datetime

db = SQLAlchemy()


class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=True)
    uploaded_file = db.Column(db.String(200))  # تخزين اسم الملف أو مساره
    created_at = db.Column(db.DateTime, default=datetime.datetime.utcnow)
    
    def __repr__(self):
        return f"Task('{self.title}', '{self.created_at}')"


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(80), unique=True, nullable=False)
    role = db.Column(db.String(20), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.datetime.utcnow)


class Feedback(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    task_id = db.Column(db.Integer, nullable=False)
    rating = db.Column(db.Integer, nullable=False)
    evaluator_email = db.Column(db.String(80), nullable=False)
    feedback = db.Column(db.Text, nullable=True)
