from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

# Initialize SQLAlchemy
db = SQLAlchemy()

# =============================
# User Table (Admin / HR Login)
# =============================
class User(UserMixin, db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(20), default='admin')  # admin / hr

    def __repr__(self):
        return f"<User {self.username}>"

# =============================
# Employee Master Table
# =============================
class Employee(db.Model):
    __tablename__ = 'employees'

    id = db.Column(db.Integer, primary_key=True)
    emp_code = db.Column(db.String(20), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    department = db.Column(db.String(50))
    designation = db.Column(db.String(50))
    biometric_id = db.Column(db.String(50))
    status = db.Column(db.String(20), default='Active')

    def __repr__(self):
        return f"<Employee {self.emp_code} - {self.name}>"

# =============================
# Attendance Table
# =============================
class Attendance(db.Model):
    __tablename__ = 'attendance'
    id = db.Column(db.Integer, primary_key=True)
    emp_code = db.Column(db.String(50))
    date = db.Column(db.String(20))
    check_in = db.Column(db.String(10))
    check_out = db.Column(db.String(10))
    status = db.Column(db.String(30))
    reason = db.Column(db.String(200))
    def __repr__(self):
        return f"<Attendance {self.emp_code} {self.date}>"
