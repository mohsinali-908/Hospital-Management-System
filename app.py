from flask import Flask, render_template, redirect, url_for, flash, request, session
from functools import wraps

from models import db, User, Patient, Doctor, Appointment

from forms import (
    PatientForm,
    DoctorForm,
    AppointmentForm,
    LoginForm
)


app = Flask(__name__)


# ==============================
# APP CONFIGURATION
# ==============================

app.config["SECRET_KEY"] = "hospital-management-secret"

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///hospital.db"

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False


# ==============================
# DATABASE INITIALIZATION
# ==============================

db.init_app(app)


with app.app_context():

    db.create_all()


# ==============================
# LOGIN REQUIRED
# ==============================

def login_required(view):

    @wraps(view)
    def wrapped_view(*args, **kwargs):

        if "user_id" not in session:

            flash(
                "Please login first.",
                "warning"
            )

            return redirect(
                url_for("login")
            )

        return view(*args, **kwargs)

    return wrapped_view


# ==============================
# HOME / DASHBOARD
# ==============================

@app.route("/")
@login_required
def home():

    patient_count = Patient.query.count()

    doctor_count = Doctor.query.count()

    appointment_count = Appointment.query.count()

    return render_template(
        "index.html",
        patient_count=patient_count,
        doctor_count=doctor_count,
        appointment_count=appointment_count
    )


# ==============================
# LOGIN
# ==============================

@app.route("/login", methods=["GET", "POST"])
def login():

    form = LoginForm()

    if form.validate_on_submit():

        username = form.username.data

        password = form.password.data

        user = User.query.filter_by(
            username=username
        ).first()

        if user and user.check_password(password):

            session["user_id"] = user.id

            session["username"] = user.username

            flash(
                "Login successful!",
                "success"
            )

            return redirect(
                url_for("home")
            )

        else:

            flash(
                "Invalid username or password.",
                "danger"
            )

    return render_template(
        "login.html",
        form=form
    )


# ==============================
# LOGOUT
# ==============================

@app.route("/logout")
def logout():

    session.pop("user_id", None)

    session.pop("username", None)

    flash(
        "You have been logged out.",
        "success"
    )

    return redirect(
        url_for("login")
    )


# ==============================
# PATIENTS
# ==============================

@app.route("/patients")
@login_required
def patients():

    search = request.args.get(
        "search",
        ""
    )

    if search:

        all_patients = Patient.query.filter(
            Patient.name.ilike(
                f"%{search}%"
            )
        ).all()

    else:

        all_patients = Patient.query.all()

    return render_template(
        "patients.html",
        patients=all_patients,
        search=search
    )


# ==============================
# ADD PATIENT
# ==============================

@app.route(
    "/add-patient",
    methods=["GET", "POST"]
)
@login_required
def add_patient():

    form = PatientForm()

    if form.validate_on_submit():

        patient = Patient(
            name=form.name.data,
            age=form.age.data,
            gender=form.gender.data,
            phone=form.phone.data,
            disease=form.disease.data
        )

        db.session.add(patient)

        db.session.commit()

        flash(
            "Patient added successfully!",
            "success"
        )

        return redirect(
            url_for("patients")
        )

    return render_template(
        "add_patient.html",
        form=form
    )


# ==============================
# DELETE PATIENT
# ==============================

@app.route(
    "/delete-patient/<int:id>"
)
@login_required
def delete_patient(id):

    patient = Patient.query.get_or_404(id)

    db.session.delete(patient)

    db.session.commit()

    flash(
        "Patient deleted successfully!",
        "success"
    )

    return redirect(
        url_for("patients")
    )


# ==============================
# EDIT / UPDATE PATIENT
# ==============================

@app.route(
    "/edit-patient/<int:id>",
    methods=["GET", "POST"]
)
@login_required
def edit_patient(id):

    patient = Patient.query.get_or_404(id)

    form = PatientForm(
        obj=patient
    )

    if form.validate_on_submit():

        patient.name = form.name.data

        patient.age = form.age.data

        patient.gender = form.gender.data

        patient.phone = form.phone.data

        patient.disease = form.disease.data

        db.session.commit()

        flash(
            "Patient updated successfully!",
            "success"
        )

        return redirect(
            url_for("patients")
        )

    return render_template(
        "add_patient.html",
        form=form
    )


# ==============================
# DOCTORS
# ==============================

@app.route(
    "/doctors",
    methods=["GET", "POST"]
)
@login_required
def doctors():

    form = DoctorForm()

    if form.validate_on_submit():

        doctor = Doctor(
            name=form.name.data,
            specialization=form.specialization.data,
            phone=form.phone.data
        )

        db.session.add(doctor)

        db.session.commit()

        flash(
            "Doctor added successfully!",
            "success"
        )

        return redirect(
            url_for("doctors")
        )

    search = request.args.get(
        "search",
        ""
    )

    specialization = request.args.get(
        "specialization",
        ""
    )

    query = Doctor.query

    if search:

        query = query.filter(
            Doctor.name.ilike(
                f"%{search}%"
            )
        )

    if specialization:

        query = query.filter(
            Doctor.specialization.ilike(
                f"%{specialization}%"
            )
        )

    all_doctors = query.all()

    return render_template(
        "doctors.html",
        form=form,
        doctors=all_doctors,
        search=search,
        specialization=specialization
    )


# ==============================
# DELETE DOCTOR
# ==============================

@app.route(
    "/delete-doctor/<int:id>"
)
@login_required
def delete_doctor(id):

    doctor = Doctor.query.get_or_404(id)

    db.session.delete(doctor)

    db.session.commit()

    flash(
        "Doctor deleted successfully!",
        "success"
    )

    return redirect(
        url_for("doctors")
    )


# ==============================
# EDIT / UPDATE DOCTOR
# ==============================

@app.route(
    "/edit-doctor/<int:id>",
    methods=["GET", "POST"]
)
@login_required
def edit_doctor(id):

    doctor = Doctor.query.get_or_404(id)

    form = DoctorForm(
        obj=doctor
    )

    if form.validate_on_submit():

        doctor.name = form.name.data

        doctor.specialization = form.specialization.data

        doctor.phone = form.phone.data

        db.session.commit()

        flash(
            "Doctor updated successfully!",
            "success"
        )

        return redirect(
            url_for("doctors")
        )

    return render_template(
        "doctors.html",
        form=form,
        doctors=Doctor.query.all(),
        search="",
        specialization=""
    )


# ==============================
# APPOINTMENTS
# ==============================

@app.route(
    "/appointments",
    methods=["GET", "POST"]
)
@login_required
def appointments():

    form = AppointmentForm()

    # Patients dropdown

    form.patient_id.choices = [
        (patient.id, patient.name)
        for patient in Patient.query.all()
    ]

    # Doctors dropdown

    form.doctor_id.choices = [
        (doctor.id, doctor.name)
        for doctor in Doctor.query.all()
    ]

    if form.validate_on_submit():

        appointment = Appointment(
            patient_id=form.patient_id.data,
            doctor_id=form.doctor_id.data,
            date=form.date.data,
            time=form.time.data,
            reason=form.reason.data
        )

        db.session.add(appointment)

        db.session.commit()

        flash(
            "Appointment booked successfully!",
            "success"
        )

        return redirect(
            url_for("appointments")
        )

    return render_template(
        "appointments.html",
        form=form,
        appointments=Appointment.query.all()
    )


# ==============================
# DELETE APPOINTMENT
# ==============================

@app.route(
    "/delete-appointment/<int:id>"
)
@login_required
def delete_appointment(id):

    appointment = Appointment.query.get_or_404(id)

    db.session.delete(appointment)

    db.session.commit()

    flash(
        "Appointment deleted successfully!",
        "success"
    )

    return redirect(
        url_for("appointments")
    )


# ==============================
# EDIT / UPDATE APPOINTMENT
# ==============================

@app.route(
    "/edit-appointment/<int:id>",
    methods=["GET", "POST"]
)
@login_required
def edit_appointment(id):

    appointment = Appointment.query.get_or_404(id)

    form = AppointmentForm(
        obj=appointment
    )

    # Patients dropdown

    form.patient_id.choices = [
        (patient.id, patient.name)
        for patient in Patient.query.all()
    ]

    # Doctors dropdown

    form.doctor_id.choices = [
        (doctor.id, doctor.name)
        for doctor in Doctor.query.all()
    ]

    if form.validate_on_submit():

        appointment.patient_id = form.patient_id.data

        appointment.doctor_id = form.doctor_id.data

        appointment.date = form.date.data

        appointment.time = form.time.data

        appointment.reason = form.reason.data

        db.session.commit()

        flash(
            "Appointment updated successfully!",
            "success"
        )

        return redirect(
            url_for("appointments")
        )

    return render_template(
        "appointments.html",
        form=form,
        appointments=Appointment.query.all()
    )


# ==============================
# RUN APPLICATION
# ==============================

if __name__ == "__main__":

    app.run(debug=True)