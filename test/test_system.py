import sys
import os
import pytest

# إضافة مجلد المشروع إلى sys.path لتجنب مشاكل import
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import create_app, db
from modules import User

# ----------------------------
# Fixture لإنشاء التطبيق
# ----------------------------
@pytest.fixture
def app():
    app = create_app()
    app.config.update({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:"  # قاعدة بيانات مؤقتة للاختبارات
    })

    with app.app_context():
        db.create_all()

        # إنشاء طبيب تجريبي
        doctor = User(username="doctor_test", role="doctor")
        doctor.set_password("doctorpass")
        db.session.add(doctor)

        # إنشاء مريض تجريبي
        patient = User(username="patient_test", role="patient")
        patient.set_password("patientpass")
        db.session.add(patient)
        db.session.commit()

        # إضافة سجل صحي للمريض
        db.session.execute(
            "INSERT INTO health_data (user_id, age, sugar, bp, bmi, risk_level, recommendation) "
            "VALUES (:uid, :age, :sugar, :bp, :bmi, :risk, :rec)",
            {"uid": patient.id, "age":45, "sugar":150, "bp":"140/90", "bmi":28, "risk":"Moderate", "rec":"Initial"}
        )
        db.session.commit()

    yield app

# ----------------------------
# Fixture للـ client
# ----------------------------
@pytest.fixture
def client(app):
    return app.test_client()

# ----------------------------
# 1) تحليل بيانات المريض
# ----------------------------
def test_analyze_patient(client, app):
    client.post("/login", data={"username":"doctor_test","password":"doctorpass"}, follow_redirects=True)
    with app.app_context():
        patient = User.query.filter_by(username="patient_test").first()
        record_id = db.session.execute(
            "SELECT id FROM health_data WHERE user_id=:uid", {"uid":patient.id}
        ).fetchone()[0]

    resp = client.post(f"/doctor/analyze_patient/{record_id}", follow_redirects=True)
    assert b"risk_level" in resp.data.lower() or b"high" in resp.data.lower() or b"moderate" in resp.data.lower()

# ----------------------------
# 2) توليد تقارير المرضى
# ----------------------------
def test_generate_report(client, app):
    client.post("/login", data={"username":"doctor_test","password":"doctorpass"}, follow_redirects=True)
    with app.app_context():
        patient = User.query.filter_by(username="patient_test").first()
        record_id = db.session.execute(
            "SELECT id FROM health_data WHERE user_id=:uid", {"uid":patient.id}
        ).fetchone()[0]

    resp = client.get(f"/doctor/generate_report/{record_id}")
    assert resp.status_code == 200
    assert b"report" in resp.data.lower() or b"pdf" in resp.data.lower()

# ----------------------------
# 3) إرسال تنبيه
# ----------------------------
def test_send_alert(client, app):
    client.post("/login", data={"username":"doctor_test","password":"doctorpass"}, follow_redirects=True)
    with app.app_context():
        patient = User.query.filter_by(username="patient_test").first()
        record_id = db.session.execute(
            "SELECT id FROM health_data WHERE user_id=:uid", {"uid":patient.id}
        ).fetchone()[0]

    resp = client.post(f"/doctor/send_alert/{record_id}", follow_redirects=True)
    assert b"alert sent" in resp.data.lower() or b"urgent_alert" in resp.data.lower()

# ----------------------------
# 4) توليد عامل الخطورة
# ----------------------------
def test_calculate_risk(client, app):
    client.post("/login", data={"username":"doctor_test","password":"doctorpass"}, follow_redirects=True)
    with app.app_context():
        patient = User.query.filter_by(username="patient_test").first()
        record_id = db.session.execute(
            "SELECT id FROM health_data WHERE user_id=:uid", {"uid":patient.id}
        ).fetchone()[0]

    resp = client.post(f"/doctor/calculate_risk/{record_id}", follow_redirects=True)
    assert b"low" in resp.data.lower() or b"moderate" in resp.data.lower() or b"high" in resp.data.lower()
