from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash


db = SQLAlchemy()


# ==============================
# USER MODEL
# ==============================

class User(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    username = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    password = db.Column(
        db.String(200),
        nullable=False
    )

    def set_password(self, password):

        self.password = generate_password_hash(password)

    def check_password(self, password):

        return check_password_hash(
            self.password,
            password
        )

    def __repr__(self):

        return f"<User {self.username}>"


# ==============================
# PATIENT MODEL
# ==============================

class Patient(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(100),
        nullable=False
    )

    age = db.Column(
        db.Integer,
        nullable=False
    )

    gender = db.Column(
        db.String(20),
        nullable=False
    )

    phone = db.Column(
        db.String(15),
        nullable=False
    )

    disease = db.Column(
        db.String(200),
        nullable=False
    )

    def __repr__(self):

        return f"<Patient {self.name}>"


# ==============================
# DOCTOR MODEL
# ==============================

class Doctor(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(100),
        nullable=False
    )

    specialization = db.Column(
        db.String(100),
        nullable=False
    )

    phone = db.Column(
        db.String(15),
        nullable=False
    )

    def __repr__(self):

        return f"<Doctor {self.name}>"


# ==============================
# APPOINTMENT MODEL
# ==============================

class Appointment(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    patient_id = db.Column(
        db.Integer,
        db.ForeignKey("patient.id"),
        nullable=False
    )

    doctor_id = db.Column(
        db.Integer,
        db.ForeignKey("doctor.id"),
        nullable=False
    )

    date = db.Column(
        db.String(20),
        nullable=False
    )

    time = db.Column(
        db.String(20),
        nullable=False
    )

    reason = db.Column(
        db.String(200),
        nullable=False
    )

    patient = db.relationship("Patient")

    doctor = db.relationship("Doctor")

    def __repr__(self):

        return f"<Appointment {self.id}>"