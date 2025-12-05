from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# -------------------------
# جدول المريض patient
# -------------------------
class Patient(db.Model):
    __tablename__ = "patient"

    patient_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(200))
    phone = db.Column(db.String(20))
    dob = db.Column(db.String(20))
    gender = db.Column(db.String(10))
    created_at = db.Column(db.DateTime)

# -------------------------
# جدول الطبيب doctor
# -------------------------
class Doctor(db.Model):
    __tablename__ = "doctor"

    doctor_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(200))
    specialization = db.Column(db.String(100))
    phone = db.Column(db.String(20))
    created_at = db.Column(db.DateTime)

# -------------------------
# جدول البيانات الصحية health_data
# -------------------------
class HealthData(db.Model):
    __tablename__ = "health_data"

    health_id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer)
    birth_year = db.Column(db.Integer)
    blood_pressure = db.Column(db.Float)
    sugar_level = db.Column(db.Float)
    weight = db.Column(db.Float)
    high = db.Column(db.Float)
    created_at = db.Column(db.DateTime)

# -------------------------
# جدول النتائج analysis_results
# -------------------------
class AnalysisResult(db.Model):
    __tablename__ = "analysis_results"

    result_id = db.Column(db.Integer, primary_key=True)
    health_id = db.Column(db.Integer)
    risk_level = db.Column(db.String(50))
    recommendation = db.Column(db.String(200))
    created_at = db.Column(db.DateTime)

# -------------------------
# جدول المواعيد appointment
# -------------------------
class Appointment(db.Model):
    __tablename__ = "appointment"

    appointment_id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer)
    doctor_id = db.Column(db.Integer)
    appointment_date = db.Column(db.String(20))
    appointment_time = db.Column(db.String(20))
    status = db.Column(db.String(20))
    notes = db.Column(db.String(200))
    created_at = db.Column(db.DateTime)
