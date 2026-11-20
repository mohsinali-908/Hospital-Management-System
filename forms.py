from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SelectField, SubmitField
from wtforms.validators import DataRequired, NumberRange, Length, Regexp


# ==============================
# PATIENT FORM
# ==============================

class PatientForm(FlaskForm):

    name = StringField(
        "Name",
        validators=[
            DataRequired(),
            Length(min=2, max=100)
        ]
    )

    age = IntegerField(
        "Age",
        validators=[
            DataRequired(),
            NumberRange(min=1, max=120)
        ]
    )

    gender = SelectField(
        "Gender",
        choices=[
            ("Male", "Male"),
            ("Female", "Female"),
            ("Other", "Other")
        ],
        validators=[
            DataRequired()
        ]
    )

    phone = StringField(
        "Phone",
        validators=[
            DataRequired(),
            Length(min=10, max=15),
            Regexp(
                r"^[0-9]+$",
                message="Phone number must contain only digits."
            )
        ]
    )

    disease = StringField(
        "Disease",
        validators=[
            DataRequired(),
            Length(min=2, max=200)
        ]
    )

    submit = SubmitField("Add Patient")


# ==============================
# DOCTOR FORM
# ==============================

class DoctorForm(FlaskForm):

    name = StringField(
        "Name",
        validators=[
            DataRequired(),
            Length(min=2, max=100)
        ]
    )

    specialization = StringField(
        "Specialization",
        validators=[
            DataRequired()
        ]
    )

    phone = StringField(
        "Phone",
        validators=[
            DataRequired(),
            Length(min=10, max=15),
            Regexp(
                r"^[0-9]+$",
                message="Phone number must contain only digits."
            )
        ]
    )

    submit = SubmitField("Add Doctor")


# ==============================
# APPOINTMENT FORM
# ==============================

class AppointmentForm(FlaskForm):

    patient_id = SelectField(
        "Patient",
        coerce=int,
        validators=[
            DataRequired()
        ]
    )

    doctor_id = SelectField(
        "Doctor",
        coerce=int,
        validators=[
            DataRequired()
        ]
    )

    date = StringField(
        "Date",
        validators=[
            DataRequired(),
            Regexp(
                r"^\d{2}/\d{2}/\d{4}$",
                message="Date must be in DD/MM/YYYY format."
            )
        ]
    )

    time = StringField(
        "Time",
        validators=[
            DataRequired(),
            Regexp(
                r"^(0[0-9]|1[0-9]|2[0-3]):[0-5][0-9]$",
                message="Time must be in HH:MM format."
            )
        ]
    )

    reason = StringField(
        "Reason",
        validators=[
            DataRequired(),
            Length(min=2, max=200)
        ]
    )

    submit = SubmitField("Book Appointment")


# ==============================
# LOGIN FORM
# ==============================

class LoginForm(FlaskForm):

    username = StringField(
        "Username",
        validators=[
            DataRequired(),
            Length(min=3, max=100)
        ]
    )

    password = StringField(
        "Password",
        validators=[
            DataRequired(),
            Length(min=4, max=100)
        ]
    )

    submit = SubmitField("Login")