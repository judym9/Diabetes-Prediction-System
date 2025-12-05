from flask import Flask, render_template, request, jsonify, redirect, session
import joblib
import pymysql
import numpy as np
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import timedelta

app = Flask(__name__)
app.secret_key = "secret123"  # استخدم مفتاح قوي في الإنتاج
app.permanent_session_lifetime = timedelta(minutes=15)

# تحميل نموذج الذكاء الاصطناعي
model = joblib.load("model.pkl")

# الاتصال بالداتا بيز
connection = pymysql.connect(
    host="localhost",
    user="root",
    password="",
    database="hospital",
    cursorclass=pymysql.cursors.DictCursor
)

# --------------------- SIGNUP ---------------------

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        try:
            name = request.form["name"]
            email = request.form["email"]
            password = request.form["password"]
            confirm = request.form["confirm"]
            dob = request.form.get("dob")  

            if password != confirm:
                return render_template("signUp.html", success=False, error="Passwords do not match!")

            if not all([name, email, password, dob]):
                return render_template("signUp.html", success=False, error="Please fill all required fields!")

            hashed_password = generate_password_hash(password)

            with connection.cursor() as cursor:
                sql = "INSERT INTO patient (name, email, password, dob) VALUES (%s, %s, %s, %s)"
                cursor.execute(sql, (name, email, hashed_password, dob))
            connection.commit()

            return render_template("signUp.html", success=True, error="")

        except Exception as e:
            return render_template("signUp.html", success=False, error=str(e))

    return render_template("signUp.html", success=False, error="")

# --------------------- HOME ---------------------


@app.route("/")
def home():
    return render_template("mainPage.html")


# --------------------- PATIENT LOGIN ---------------------


@app.route("/login/patient", methods=["GET", "POST"])
def login_patient():
    if request.method == "GET":
        return render_template("loginPatient.html", patient_error="")

    # POST logic
    email = request.form.get("email")
    password = request.form.get("password")

    if not email or not password:
        return render_template("loginPatient.html", patient_error="Please fill all fields!")

    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM patient WHERE email=%s", (email,))
            user = cursor.fetchone()

        if not user:
            return render_template("loginPatient.html", patient_error="Email not found!")

        db_password = user.get("password")
        if isinstance(db_password, (bytes, bytearray)):
            db_password = db_password.decode()

        if not check_password_hash(db_password, password):
            return render_template("loginPatient.html", patient_error="Incorrect password!")

        # تخزين البيانات في السيشن
        session.permanent = True   
        session["user_id"] = user["patient_id"]
        session["user_role"] = "patient"
        session["user_name"] = user["name"]  # تخزين اسم المستخدم

        return redirect("/patient")

    except Exception as e:
        print(e)
        return render_template("loginPatient.html", patient_error="Error")

# --------------------- DOCTOR LOGIN ---------------------


@app.route("/login/doctor", methods=["GET", "POST"])
def login_doctor():
    if request.method == "GET":
        return render_template("loginDoctor.html", doctor_error="")

    email = request.form.get("email")
    password = request.form.get("password")

    if not email or not password:
        return render_template("loginDoctor.html", doctor_error="Please fill all fields!")

    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM doctor WHERE email=%s", (email,))
            user = cursor.fetchone()

        if not user:
            return render_template("loginDoctor.html", doctor_error="Email not found!")

        db_password = user.get("password")
        if isinstance(db_password, (bytes, bytearray)):
            db_password = db_password.decode()

        if not check_password_hash(db_password, password):
            return render_template("loginDoctor.html", doctor_error="Incorrect password!")

        # ← تخزين السيشن بعد التأكد من البريد وكلمة السر
        session.permanent = True     
        session["doctor_id"] = user["doctor_id"]
        session["user_id"] = user["doctor_id"]
        session["user_role"] = "doctor"
        session["user_name"] = user["name"]

        return redirect("/doctor")

    except Exception as e:
        print(e)
        return render_template("loginDoctor.html", doctor_error="Error occurred")

    

# --------------------- DOCTOR PAGE ---------------------

@app.route("/doctor")
def doctor_page():
    if "doctor_id" not in session:
        return redirect("/login/doctor")

    doctor_id = session["doctor_id"]

    with connection.cursor() as cursor:
        # بيانات الطبيب
        cursor.execute("SELECT name, specialization FROM doctor WHERE doctor_id=%s", (doctor_id,))
        doctor = cursor.fetchone()

        # جلب كل المرضى لديهم مواعيد مؤكدة مع هذا الطبيب
        cursor.execute("""
            SELECT DISTINCT p.patient_id, p.name
            FROM appointment a
            JOIN patient p ON a.patient_id = p.patient_id
            WHERE a.doctor_id = %s AND a.status='confirmed'
            ORDER BY p.name ASC
        """, (doctor_id,))
        patients = cursor.fetchall()

        # جلب مواعيد الطبيب
        cursor.execute("""
            SELECT a.appointment_id, a.appointment_date, a.appointment_time, a.status,
                p.name AS patient_name
            FROM appointment a
            JOIN patient p ON a.patient_id = p.patient_id
            WHERE a.doctor_id = %s AND a.status='confirmed'
            ORDER BY a.appointment_date ASC, a.appointment_time ASC
        """, (doctor_id,))
        appointments = cursor.fetchall()

    return render_template("doctor.html", doctor=doctor, patients=patients, appointments=appointments)


#-------------------- Testing ---------------------------


def my_ai_algorithm(d1, d2, d3, d4):
    input_data = np.array([[float(d1), float(d2), float(d3), float(d4)]])
    
    # جلب الاحتمال بدل التصنيف
    probability = model.predict_proba(input_data)[0][1]  # احتمال الإصابة = العمود 1

    # تحويله لنسبة مئوية
    percent = round(probability * 100, 2)

    return percent



@app.route("/patient/test", methods=["POST"])
def patient_test():
    if "user_id" not in session:
        return redirect("/login/patient")

    patient_id = session["user_id"]

    age = request.form.get("age")
    sugar = request.form.get("sugar")
    bp = request.form.get("bp")
    bmi = request.form.get("bmi")

    if None in (bp, sugar, bmi, age):
        return render_template("patient.html", lab_result="Error: missing input")

    try:
        age = int(age)
        birth_year = datetime.now().year - age
        sugar = float(sugar)
        bmi = float(bmi)
        bp_value = float(bp.split("/")[0])
    except ValueError:
        return render_template("patient.html", lab_result="Error: invalid input")

    risk_percent = my_ai_algorithm(sugar, bp_value, bmi, age)

    if risk_percent <= 30:
        risk_level = "Low"
    elif 30 < risk_percent <= 60:
        risk_level = "Moderate"
    else:
        risk_level = "High"

    recommendation = None
    if risk_level == "High":
        rec_list = []
        if sugar > 120:
            rec_list.append("Reduce sugar intake")
        if bp_value > 140:
            rec_list.append("Reduce salt intake")
        if bmi > 30:
            rec_list.append("Start light exercises")

        if rec_list:
            recommendation = ", ".join(rec_list)

    try:
        with connection.cursor() as cursor:

            sql1 = """
                INSERT INTO health_data (patient_id, birth_year, blood_pressure, sugar_level, bmi)
                VALUES (%s, %s, %s, %s, %s)
            """
            cursor.execute(sql1, (patient_id, birth_year, bp, sugar, bmi))
            connection.commit()

            cursor.execute("SELECT LAST_INSERT_ID() AS id")
            health_id = cursor.fetchone()["id"]

            sql2 = """
                INSERT INTO analysis_results (health_id, risk_level, percent, recommendation)
                VALUES (%s, %s, %s, %s)
            """
            cursor.execute(sql2, (health_id, risk_level, risk_percent, recommendation))
            connection.commit()

    except Exception as e:
        print("DB ERROR:", e)
        return render_template("patient.html", lab_result="Database error")

    final_message = f"{risk_level} risk ({risk_percent}%)"
    if recommendation:
        final_message += f" | Recommendation: {recommendation}"

    urgent_alert = None
    if risk_level == "High":
        urgent_alert = "Your risk level is high. Please book an appointment as soon as possible."

    return render_template("patient.html", lab_result=final_message, urgent_alert=urgent_alert)


#---------------------- medical Record ----------------------


@app.route("/patient")
def patient_page():
    # التأكد من تسجيل دخول المستخدم
    if "user_name" not in session:
        return redirect("/login/patient")

    patient_id = session["user_id"]

    with connection.cursor() as cursor:

        # -------- 1) جلب السجل الطبي + التوصيات من جدول analysis_results ------------
        cursor.execute("""
            SELECT 
                h.health_id,
                h.blood_pressure,
                h.sugar_level,
                h.bmi,
                h.birth_year,
                r.risk_level,
                r.percent,
                r.created_at,
                r.recommendation     
            FROM health_data h
            LEFT JOIN analysis_results r 
                ON h.health_id = r.health_id
            WHERE h.patient_id = %s
            ORDER BY h.health_id DESC
        """, (patient_id,))
        medical_records = cursor.fetchall()

        # -------- 2) جلب قائمة الأطباء ------------
        cursor.execute("""
            SELECT doctor_id, name, specialization
            FROM doctor
            ORDER BY name ASC
        """)
        doctors = cursor.fetchall()

        # -------- 3) جلب المواعيد ------------
        cursor.execute("""
            SELECT 
                a.appointment_id,
                a.appointment_date,
                a.appointment_time,
                a.status,
                d.name AS doctor_name,
                d.specialization
            FROM appointment a
            JOIN doctor d ON a.doctor_id = d.doctor_id
            WHERE a.patient_id = %s
            ORDER BY a.appointment_date ASC, a.appointment_time ASC
        """, (patient_id,))
        appointments_upcoming = cursor.fetchall()

    return render_template(
        "patient.html",
        user_name=session["user_name"],
        medical_records=medical_records,
        doctors=doctors,
        appointments_upcoming=appointments_upcoming
    )

#------------------------- delete appointment ------------------------------

@app.route("/patient/delete_appointment/<int:appointment_id>", methods=["POST"])
def delete_appointment(appointment_id):
    if "user_id" not in session:
        return redirect("/login/patient")

    patient_id = session["user_id"]

    try:
        with connection.cursor() as cursor:
            # حذف الموعد
            cursor.execute("""
                DELETE FROM appointment
                WHERE appointment_id=%s AND patient_id=%s
            """, (appointment_id, patient_id))
            connection.commit()

        return redirect("/patient")

    except Exception as e:
        print("DB ERROR:", e)
        return "Database error", 500

#--------------------------- book appointment ----------------------------------------------

@app.route("/patient/book_appointment", methods=["POST"])
def book_appointment():
    if "user_id" not in session:
        return redirect("/login/patient")

    patient_id = session["user_id"]
    doctor_id = request.form.get("doctor_id")
    appointment_date = request.form.get("appointment_date")
    appointment_time = request.form.get("appointment_time")

    if None in (doctor_id, appointment_date, appointment_time) or doctor_id == "":
        return "Error: Missing data", 400

    try:
        with connection.cursor() as cursor:
            # تحقق إذا الموعد محجوز بالفعل للطبيب
            cursor.execute("""
                SELECT * FROM appointment
                WHERE doctor_id=%s AND appointment_date=%s AND appointment_time=%s
            """, (doctor_id, appointment_date, appointment_time))
            existing = cursor.fetchone()

            if existing:
                return "This slot is already booked. Please choose another time.", 400

            # إدخال الموعد الجديد
            cursor.execute("""
                INSERT INTO appointment (patient_id, doctor_id, appointment_date, appointment_time, status)
                VALUES (%s, %s, %s, %s, %s)
            """, (patient_id, doctor_id, appointment_date, appointment_time, 'confirmed'))
            connection.commit()

        return "Appointment booked successfully!"
    
    except Exception as e:
        print("DB ERROR:", e)
        return "Database error", 500

#-----------------------------------------------------
@app.route("/doctor/patient_record/<int:patient_id>")
def doctor_view_patient_record(patient_id):
    if "doctor_id" not in session:
        return redirect("/login/doctor")

    doctor_id = session["doctor_id"]

    with connection.cursor() as cursor:
        # بيانات المريض
        cursor.execute("SELECT * FROM patient WHERE patient_id=%s", (patient_id,))
        patient = cursor.fetchone()

        # السجل الطبي للمريض
        cursor.execute("""
            SELECT h.health_id, h.blood_pressure, h.sugar_level, h.bmi, h.birth_year,
                   r.risk_level, r.percent, r.created_at
            FROM health_data h
            LEFT JOIN analysis_results r ON h.health_id = r.health_id
            WHERE h.patient_id=%s
            ORDER BY h.health_id DESC
        """, (patient_id,))
        records = cursor.fetchall()

        # بيانات الطبيب + قائمة المرضى + مواعيد زي صفحة doctor العادية
        cursor.execute("SELECT name, specialization FROM doctor WHERE doctor_id=%s", (doctor_id,))
        doctor = cursor.fetchone()

        cursor.execute("""
            SELECT DISTINCT p.patient_id, p.name
            FROM appointment a
            JOIN patient p ON a.patient_id = p.patient_id
            WHERE a.doctor_id=%s AND a.status='confirmed'
            ORDER BY p.name ASC
        """, (doctor_id,))
        patients = cursor.fetchall()

        cursor.execute("""
            SELECT a.appointment_id, a.appointment_date, a.appointment_time, a.status,
                   p.name AS patient_name
            FROM appointment a
            JOIN patient p ON a.patient_id = p.patient_id
            WHERE a.doctor_id=%s AND a.status='confirmed'
            ORDER BY a.appointment_date ASC, a.appointment_time ASC
        """, (doctor_id,))
        appointments = cursor.fetchall()

    # تمرير السجلات للمريض لنفس قالب doctor.html
    return render_template("doctor.html", doctor=doctor, patients=patients,
                           appointments=appointments, selected_patient=patient,
                           patient_records=records)

# --------------------- PREDICTION ---------------------
@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    X = np.array(data["inputs"]).reshape(1, -1)
    y_prob = model.predict_proba(X)[0][1]
    return jsonify({"prediction_probability": float(y_prob)})

if __name__ == "__main__":
    app.run(debug=True)
