from flask import Flask, render_template, request, redirect, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)

# 🔐 Secret Key
app.secret_key = "lms_secret_key_123"

# MySQL Connection
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:shinde%40786@127.0.0.1:3306/lms_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Upload folder
UPLOAD_FOLDER = "static/student_images"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

db = SQLAlchemy(app)

# 👤 USER TABLE
class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)

# 📊 LOGIN LOG TABLE
class LoginLog(db.Model):
    __tablename__ = "login_log"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    login_time = db.Column(db.DateTime, default=datetime.now)
    logout_time = db.Column(db.DateTime, nullable=True)

# 🧑‍🎓 STUDENT TABLE (FIXED POSITION)
class Student(db.Model):
    __tablename__ = "students"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100))
    course = db.Column(db.String(100))
    marks = db.Column(db.Integer)
    status = db.Column(db.String(50))
    image = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=db.func.now())

# 🛠 DB CREATE
with app.app_context():
    db.create_all()
    print("🔥 Database Connected & Tables Ready")

# 🏠 HOME
@app.route("/")
def home():
    return redirect("/login")

# 📝 REGISTER
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        password = generate_password_hash(request.form.get("password"))

        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            return "User already exists ❌"

        user = User(name=name, email=email, password=password)
        db.session.add(user)
        db.session.commit()

        return redirect("/login")

    return render_template("register.html")

# 🔐 LOGIN
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password, password):

            session["user_id"] = user.id
            session["user_name"] = user.name

            log = LoginLog(user_id=user.id, login_time=datetime.now())
            db.session.add(log)
            db.session.commit()

            session["log_id"] = log.id

            return redirect("/dashboard")

        return "Invalid Email or Password ❌"

    return render_template("login.html")

# 📊 DASHBOARD
@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect("/login")

    return render_template("dashboard.html")

# 🚪 LOGOUT
@app.route("/logout")
def logout():
    log_id = session.get("log_id")

    if log_id:
        log = LoginLog.query.get(log_id)
        log.logout_time = datetime.now()
        db.session.commit()

    session.clear()
    return redirect("/login")

# 📊 LOGIN HISTORY
@app.route("/login-history")
def login_history():
    if "user_id" not in session:
        return redirect("/login")

    logs = db.session.query(LoginLog, User)\
        .join(User, LoginLog.user_id == User.id)\
        .all()

    return render_template("login_history.html", logs=logs)

# 🧑‍🎓 ADD STUDENT (IMAGE SUPPORT)
@app.route("/add-student", methods=["POST"])
def add_student():
    if "user_id" not in session:
        return redirect("/login")

    name = request.form.get("name")
    email = request.form.get("email")
    course = request.form.get("course")
    marks = request.form.get("marks")
    status = request.form.get("status")

    file = request.files["image"]
    filename = None

    if file:
        filename = secure_filename(file.filename)
        file.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))

    student = Student(
        name=name,
        email=email,
        course=course,
        marks=marks,
        status=status,
        image=filename
    )

    db.session.add(student)
    db.session.commit()

    return redirect("/students")

# 🧑‍🎓 STUDENTS PAGE
@app.route("/students")
def students():
    if "user_id" not in session:
        return redirect("/login")

    all_students = Student.query.all()
    return render_template("students.html", students=all_students)

# ▶ RUN
if __name__ == "__main__":
    app.run(debug=True)