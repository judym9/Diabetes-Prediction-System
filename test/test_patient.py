import pytest
from app import app  # استورد app من مشروعك الأساسي

# ----------------------------
# Fixture للـ client
# ----------------------------
@pytest.fixture
def client():
    app.config["TESTING"] = True
    app.config["WTF_CSRF_ENABLED"] = False  # تعطيل CSRF للاختبارات
    return app.test_client()

# ----------------------------
# 1) اختبارات تسجيل دخول المريض
# ----------------------------
def test_login_success(client):
    resp = client.post("/login/patient",
                       data={"email":"patient_test@example.com",
                             "password":"123456"},
                       follow_redirects=True)
    assert b"patient" in resp.data or b"Dashboard" in resp.data

def test_login_wrong_password(client):
    resp = client.post("/login/patient",
                       data={"email":"patient_test@example.com",
                             "password":"wrong"},
                       follow_redirects=True)
    assert b"Incorrect password" in resp.data

def test_login_email_not_found(client):
    resp = client.post("/login/patient",
                       data={"email":"unknown@example.com",
                             "password":"123"},
                       follow_redirects=True)
    assert b"Email not found" in resp.data

def test_login_empty_fields(client):
    resp = client.post("/login/patient",
                       data={"email":"", "password":""},
                       follow_redirects=True)
    assert b"Please fill all fields" in resp.data

# ----------------------------
# 2) اختبارات تحليل البيانات (AI Test)
# ----------------------------
def test_ai_test_valid(client):
    client.post("/login/patient",
                data={"email":"patient_test@example.com",
                      "password":"123456"},
                follow_redirects=True)

    resp = client.post("/patient/test",
                       data={"age":30, "sugar":90, "bp":"120/80", "bmi":22},
                       follow_redirects=True)
    assert b"risk" in resp.data.lower()  # تحقق من ظهور Low/Moderate/High risk

def test_ai_test_missing(client):
    client.post("/login/patient",
                data={"email":"patient_test@example.com",
                      "password":"123456"},
                follow_redirects=True)

    resp = client.post("/patient/test",
                       data={"age":"", "sugar":100, "bp":"120/80", "bmi":22},
                       follow_redirects=True)
    assert b"missing" in resp.data.lower()

def test_ai_test_high_risk(client):
    client.post("/login/patient",
                data={"email":"patient_test@example.com",
                      "password":"123456"},
                follow_redirects=True)

    resp = client.post("/patient/test",
                       data={"age":70, "sugar":200, "bp":"180/100", "bmi":34},
                       follow_redirects=True)
    assert b"high" in resp.data.lower()
    assert b"urgent_alert" in resp.data.lower() or b"recommendation" in resp.data.lower()

# ----------------------------
# 3) اختبارات صفحة المريض
# ----------------------------
def test_patient_page_requires_login(client):
    resp = client.get("/patient", follow_redirects=True)
    assert b"login" in resp.data.lower()

def test_patient_page_logged_in(client):
    client.post("/login/patient",
                data={"email":"patient_test@example.com",
                      "password":"123456"},
                follow_redirects=True)
    resp = client.get("/patient")
    assert b"patient" in resp.data.lower() or b"Dashboard" in resp.data
