# # from flask import Flask, render_template, redirect, url_for, request, session, flash
# # import subprocess
# # import sqlite3
# # import datetime

# # app = Flask(__name__)
# # app.secret_key = "smart_attendance_secret"

# # DB_FILE = "attendance.db"

# # # =========================================================
# # # DATABASE HELPERS
# # # =========================================================

# # def get_user(username, password, role):
# #     conn = sqlite3.connect(DB_FILE)
# #     cursor = conn.cursor()

# #     cursor.execute(
# #         "SELECT * FROM users WHERE username=? AND password=? AND role=?",
# #         (username, password, role)
# #     )
# #     user = cursor.fetchone()

# #     conn.close()
# #     return user


# # def add_student_user(username):
# #     conn = sqlite3.connect(DB_FILE)
# #     cursor = conn.cursor()

# #     try:
# #         cursor.execute(
# #             "INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
# #             (username, "student123", "student")
# #         )
# #         conn.commit()
# #     except sqlite3.IntegrityError:
# #         pass

# #     conn.close()


# # def get_all_attendance():
# #     conn = sqlite3.connect(DB_FILE)
# #     cursor = conn.cursor()

# #     cursor.execute("""
# #         SELECT username, date, time, status
# #         FROM attendance
# #         ORDER BY date DESC, time DESC
# #     """)
# #     records = cursor.fetchall()

# #     conn.close()
# #     return records


# # def has_marked_today(username):
# #     conn = sqlite3.connect(DB_FILE)
# #     cursor = conn.cursor()

# #     today = datetime.date.today().strftime("%d-%m-%Y")

# #     cursor.execute("""
# #         SELECT 1 FROM attendance
# #         WHERE username=? AND date=?
# #     """, (username, today))

# #     result = cursor.fetchone()
# #     conn.close()

# #     return result is not None


# # # =========================================================
# # # HOME PAGE
# # # =========================================================

# # @app.route("/")
# # def home():
# #     return render_template("index.html")


# # # =========================================================
# # # ======================= USER SIDE =======================
# # # =========================================================

# # @app.route("/user/login", methods=["GET", "POST"])
# # def user_login():
# #     if request.method == "POST":
# #         username = request.form["username"].strip()
# #         password = request.form["password"].strip()

# #         user = get_user(username, password, "student")

# #         if user:
# #             session.clear()
# #             session["user"] = username

# #             # Check DB attendance status
# #             session["attendance_marked"] = has_marked_today(username)

# #             return redirect(url_for("user_dashboard"))
# #         else:
# #             flash("Invalid username or password", "error")
# #             return redirect(url_for("user_login"))

# #     return render_template("user_login.html")


# # @app.route("/user/dashboard")
# # def user_dashboard():
# #     if "user" not in session:
# #         return redirect(url_for("user_login"))

# #     return render_template(
# #         "user_dashboard.html",
# #         attendance_marked=session.get("attendance_marked", False)
# #     )


# # # 🔥 AUTO CAMERA START (NO BUTTON CLICK REQUIRED)
# # @app.route("/user/start_camera", methods=["POST"])
# # def start_camera():
# #     if "user" not in session:
# #         return "Unauthorized", 401

# #     username = session["user"]

# #     if has_marked_today(username):
# #         return "Attendance already marked", 200

# #     subprocess.Popen(["python", "attendance.py", username])
# #     session["attendance_marked"] = True

# #     return "Camera started", 200


# # # =========================================================
# # # ======================= ADMIN SIDE ======================
# # # =========================================================

# # @app.route("/admin/login", methods=["GET", "POST"])
# # def admin_login():
# #     if request.method == "POST":
# #         username = request.form["username"].strip()
# #         password = request.form["password"].strip()

# #         admin = get_user(username, password, "admin")

# #         if admin:
# #             session.clear()
# #             session["admin"] = username
# #             return redirect(url_for("dashboard"))
# #         else:
# #             return render_template("admin_login.html", error="Invalid admin credentials")

# #     return render_template("admin_login.html")


# # @app.route("/dashboard")
# # def dashboard():
# #     if "admin" not in session:
# #         return redirect(url_for("admin_login"))

# #     return render_template("admin_dashboard.html")


# # @app.route("/admin/attendance")
# # def admin_attendance():
# #     if "admin" not in session:
# #         return redirect(url_for("admin_login"))

# #     records = get_all_attendance()
# #     return render_template("view_attendance.html", records=records)


# # @app.route("/register", methods=["GET", "POST"])
# # def register():
# #     if "admin" not in session:
# #         return redirect(url_for("admin_login"))

# #     if request.method == "POST":
# #         student_name = request.form["name"].strip()

# #         add_student_user(student_name)

# #         subprocess.Popen(["python", "capture_faces.py", student_name])

# #         flash(
# #             f"Student registered successfully. "
# #             f"Username: {student_name} | Password: student123",
# #             "success"
# #         )
# #         return redirect(url_for("dashboard"))

# #     return render_template("register.html")


# # @app.route("/train")
# # def train():
# #     if "admin" not in session:
# #         return redirect(url_for("admin_login"))

# #     subprocess.Popen(["python", "train_faces.py"])
# #     flash("Face model trained successfully", "success")
# #     return redirect(url_for("dashboard"))


# # # =========================================================
# # # LOGOUT
# # # =========================================================

# # @app.route("/logout")
# # def logout():
# #     session.clear()
# #     return redirect(url_for("home"))


# # # =========================================================
# # # RUN SERVER
# # # =========================================================

# # if __name__ == "__main__":
# #     app.run(debug=True)

# from flask import Flask, render_template, redirect, url_for, request, session, flash
# import subprocess
# import datetime
# from db import get_connection

# app = Flask(__name__)
# app.secret_key = "smart_attendance_secret"

# # =========================================================
# # DATABASE HELPERS (MySQL)
# # =========================================================

# def get_user(username, password, role):
#     conn = get_connection()
#     cursor = conn.cursor(dictionary=True)

#     cursor.execute(
#         "SELECT * FROM users WHERE username=%s AND password=%s AND role=%s",
#         (username, password, role)
#     )
#     user = cursor.fetchone()

#     cursor.close()
#     conn.close()
#     return user


# def add_student_user(username):
#     conn = get_connection()
#     cursor = conn.cursor()

#     try:
#         cursor.execute(
#             "INSERT INTO users (username, password, role) VALUES (%s, %s, %s)",
#             (username, "student123", "student")
#         )
#         conn.commit()
#     except Exception:
#         pass

#     cursor.close()
#     conn.close()


# def get_all_attendance():
#     conn = get_connection()
#     cursor = conn.cursor(dictionary=True)

#     cursor.execute("""
#         SELECT u.username, a.date, a.time, a.status
#         FROM attendance a
#         JOIN users u ON a.user_id = u.id
#         ORDER BY a.date DESC, a.time DESC
#     """)
#     records = cursor.fetchall()

#     cursor.close()
#     conn.close()
#     return records


# def has_marked_today(user_id):
#     conn = get_connection()
#     cursor = conn.cursor()

#     cursor.execute("""
#         SELECT 1 FROM attendance
#         WHERE user_id=%s AND date=CURDATE()
#     """, (user_id,))

#     result = cursor.fetchone()

#     cursor.close()
#     conn.close()
#     return result is not None


# # =========================================================
# # HOME PAGE
# # =========================================================

# @app.route("/")
# def home():
#     return render_template("index.html")


# # =========================================================
# # ======================= USER SIDE =======================
# # =========================================================

# @app.route("/user/login", methods=["GET", "POST"])
# def user_login():
#     if request.method == "POST":
#         username = request.form["username"].strip()
#         password = request.form["password"].strip()

#         user = get_user(username, password, "student")

#         if user:
#             session.clear()
#             session["user_id"] = user["id"]
#             session["username"] = user["username"]

#             session["attendance_marked"] = has_marked_today(user["id"])

#             return redirect(url_for("user_dashboard"))
#         else:
#             flash("Invalid username or password", "error")
#             return redirect(url_for("user_login"))

#     return render_template("user_login.html")


# @app.route("/user/dashboard")
# def user_dashboard():
#     if "user_id" not in session:
#         return redirect(url_for("user_login"))

#     return render_template(
#         "user_dashboard.html",
#         attendance_marked=session.get("attendance_marked", False)
#     )


# # 🔥 AUTO CAMERA START
# @app.route("/user/start_camera", methods=["POST"])
# def start_camera():
#     if "user_id" not in session:
#         return "Unauthorized", 401

#     user_id = session["user_id"]
#     username = session["username"]

#     if has_marked_today(user_id):
#         return "Attendance already marked", 200

#     subprocess.Popen(["python", "attendance.py", str(user_id)])
#     session["attendance_marked"] = True

#     return "Camera started", 200


# # =========================================================
# # ======================= ADMIN SIDE ======================
# # =========================================================

# @app.route("/admin/login", methods=["GET", "POST"])
# def admin_login():
#     if request.method == "POST":
#         username = request.form["username"].strip()
#         password = request.form["password"].strip()

#         admin = get_user(username, password, "admin")

#         if admin:
#             session.clear()
#             session["admin"] = admin["username"]
#             return redirect(url_for("dashboard"))
#         else:
#             return render_template("admin_login.html", error="Invalid admin credentials")

#     return render_template("admin_login.html")


# @app.route("/dashboard")
# def dashboard():
#     if "admin" not in session:
#         return redirect(url_for("admin_login"))

#     return render_template("admin_dashboard.html")


# @app.route("/admin/attendance")
# def admin_attendance():
#     if "admin" not in session:
#         return redirect(url_for("admin_login"))

#     records = get_all_attendance()
#     return render_template("view_attendance.html", records=records)


# @app.route("/register", methods=["GET", "POST"])
# def register():
#     if "admin" not in session:
#         return redirect(url_for("admin_login"))

#     if request.method == "POST":
#         student_name = request.form["name"].strip()

#         add_student_user(student_name)

#         subprocess.Popen(["python", "capture_faces.py", student_name])

#         flash(
#             f"Student registered successfully. "
#             f"Username: {student_name} | Password: student123",
#             "success"
#         )
#         return redirect(url_for("dashboard"))

#     return render_template("register.html")


# @app.route("/train")
# def train():
#     if "admin" not in session:
#         return redirect(url_for("admin_login"))

#     subprocess.Popen(["python", "train_faces.py"])
#     flash("Face model trained successfully", "success")
#     return redirect(url_for("dashboard"))


# # =========================================================
# # LOGOUT
# # =========================================================

# @app.route("/logout")
# def logout():
#     session.clear()
#     return redirect(url_for("home"))


# # =========================================================
# # RUN SERVER
# # =========================================================

# if __name__ == "__main__":
#     app.run(debug=True)

# from flask import Flask, render_template, redirect, url_for, request, session, flash
# import subprocess
# from db import get_connection

# app = Flask(__name__)
# app.secret_key = "smart_attendance_secret"

# # =========================================================
# # DATABASE HELPERS (MySQL)
# # =========================================================

# def get_user(username, password, role):
#     conn = get_connection()
#     cursor = conn.cursor(dictionary=True)

#     cursor.execute(
#         "SELECT * FROM users WHERE username=%s AND password=%s AND role=%s",
#         (username, password, role)
#     )
#     user = cursor.fetchone()

#     cursor.close()
#     conn.close()
#     return user


# def add_student_user(username):
#     conn = get_connection()
#     cursor = conn.cursor()

#     try:
#         cursor.execute(
#             "INSERT INTO users (username, password, role) VALUES (%s, %s, %s)",
#             (username, "student123", "student")
#         )
#         conn.commit()
#     except Exception:
#         pass

#     cursor.close()
#     conn.close()


# # 🔥 FIXED FUNCTION (MAIN ISSUE)
# def get_all_attendance():
#     conn = get_connection()
#     cursor = conn.cursor(dictionary=True)

#     cursor.execute("""
#         SELECT 
#             COALESCE(u.username, 'Unknown') AS username,
#             a.date,
#             a.time,
#             a.status
#         FROM attendance a
#         LEFT JOIN users u ON a.user_id = u.id
#         ORDER BY a.date DESC, a.time DESC
#     """)
#     records = cursor.fetchall()

#     cursor.close()
#     conn.close()
#     return records


# def has_marked_today(user_id):
#     conn = get_connection()
#     cursor = conn.cursor()

#     cursor.execute(
#         "SELECT 1 FROM attendance WHERE user_id=%s AND date=CURDATE()",
#         (user_id,)
#     )
#     result = cursor.fetchone()

#     cursor.close()
#     conn.close()
#     return result is not None


# # =========================================================
# # HOME PAGE
# # =========================================================

# @app.route("/")
# def home():
#     return render_template("index.html")


# # =========================================================
# # ======================= USER SIDE =======================
# # =========================================================

# @app.route("/user/login", methods=["GET", "POST"])
# def user_login():
#     if request.method == "POST":
#         username = request.form["username"].strip()
#         password = request.form["password"].strip()

#         user = get_user(username, password, "student")

#         if user:
#             session.clear()
#             session["user_id"] = user["id"]
#             session["username"] = user["username"]
#             session["attendance_marked"] = has_marked_today(user["id"])

#             return redirect(url_for("user_dashboard"))
#         else:
#             flash("Invalid username or password", "error")
#             return redirect(url_for("user_login"))

#     return render_template("user_login.html")


# @app.route("/user/dashboard")
# def user_dashboard():
#     if "user_id" not in session:
#         return redirect(url_for("user_login"))

#     return render_template(
#         "user_dashboard.html",
#         attendance_marked=session.get("attendance_marked", False)
#     )


# @app.route("/user/start_camera", methods=["POST"])
# def start_camera():
#     if "user_id" not in session:
#         return "Unauthorized", 401

#     user_id = session["user_id"]

#     if has_marked_today(user_id):
#         return "Attendance already marked", 200

#     subprocess.Popen(["python", "attendance.py", str(user_id)])
#     session["attendance_marked"] = True

#     return "Camera started", 200


# # =========================================================
# # ======================= ADMIN SIDE ======================
# # =========================================================

# @app.route("/admin/login", methods=["GET", "POST"])
# def admin_login():
#     if request.method == "POST":
#         username = request.form["username"].strip()
#         password = request.form["password"].strip()

#         admin = get_user(username, password, "admin")

#         if admin:
#             session.clear()
#             session["admin"] = admin["username"]
#             return redirect(url_for("dashboard"))
#         else:
#             return render_template("admin_login.html", error="Invalid admin credentials")

#     return render_template("admin_login.html")


# @app.route("/dashboard")
# def dashboard():
#     if "admin" not in session:
#         return redirect(url_for("admin_login"))

#     return render_template("admin_dashboard.html")


# @app.route("/admin/attendance")
# def admin_attendance():
#     if "admin" not in session:
#         return redirect(url_for("admin_login"))

#     records = get_all_attendance()
#     return render_template("view_attendance.html", records=records)


# @app.route("/register", methods=["GET", "POST"])
# def register():
#     if "admin" not in session:
#         return redirect(url_for("admin_login"))

#     if request.method == "POST":
#         student_name = request.form["name"].strip()

#         add_student_user(student_name)
#         subprocess.Popen(["python", "capture_faces.py", student_name])

#         flash(
#             f"Student registered successfully. "
#             f"Username: {student_name} | Password: student123",
#             "success"
#         )
#         return redirect(url_for("dashboard"))

#     return render_template("register.html")


# @app.route("/train")
# def train():
#     if "admin" not in session:
#         return redirect(url_for("admin_login"))

#     subprocess.Popen(["python", "train_faces.py"])
#     flash("Face model trained successfully", "success")
#     return redirect(url_for("dashboard"))


# # =========================================================
# # LOGOUT
# # =========================================================

# @app.route("/logout")
# def logout():
#     session.clear()
#     return redirect(url_for("home"))


# # =========================================================
# # RUN SERVER
# # =========================================================

# if __name__ == "__main__":
#     app.run(debug=True)


# from flask import Flask, render_template, redirect, url_for, request, session, flash
# import subprocess
# from db import get_connection

# app = Flask(__name__)
# app.secret_key = "smart_attendance_secret"

# # =========================================================
# # DATABASE HELPERS (MySQL)
# # =========================================================

# def get_user(username, password, role):
#     conn = get_connection()
#     cursor = conn.cursor(dictionary=True)

#     cursor.execute(
#         "SELECT * FROM users WHERE username=%s AND password=%s AND role=%s",
#         (username, password, role)
#     )
#     user = cursor.fetchone()

#     cursor.close()
#     conn.close()
#     return user


# def add_student_user(username):
#     conn = get_connection()
#     cursor = conn.cursor()

#     try:
#         cursor.execute(
#             "INSERT INTO users (username, password, role) VALUES (%s, %s, %s)",
#             (username, "student123", "student")
#         )
#         conn.commit()
#     except Exception:
#         pass

#     cursor.close()
#     conn.close()


# def get_all_attendance():
#     conn = get_connection()
#     cursor = conn.cursor(dictionary=True)

#     cursor.execute("""
#         SELECT 
#             COALESCE(u.username, 'Unknown') AS username,
#             a.date,
#             a.time,
#             a.status
#         FROM attendance a
#         LEFT JOIN users u ON a.user_id = u.id
#         ORDER BY a.date DESC, a.time DESC
#     """)
#     records = cursor.fetchall()

#     cursor.close()
#     conn.close()
#     return records


# def has_marked_today(user_id):
#     conn = get_connection()
#     cursor = conn.cursor(buffered=True)  # ✅ FIX IS HERE

#     cursor.execute(
#         "SELECT 1 FROM attendance WHERE user_id=%s AND date=CURDATE()",
#         (user_id,)
#     )

#     result = cursor.fetchone()

#     cursor.close()
#     conn.close()
#     return result is not None



# # =========================================================
# # HOME PAGE
# # =========================================================

# @app.route("/")
# def home():
#     return render_template("index.html")


# # =========================================================
# # ======================= USER SIDE =======================
# # =========================================================

# @app.route("/user/login", methods=["GET", "POST"])
# def user_login():
#     if request.method == "POST":
#         username = request.form["username"].strip()
#         password = request.form["password"].strip()

#         user = get_user(username, password, "student")

#         if user:
#             session.clear()
#             session["user_id"] = user["id"]
#             session["username"] = user["username"]

#             return redirect(url_for("user_dashboard"))
#         else:
#             flash("Invalid username or password", "error")
#             return redirect(url_for("user_login"))

#     return render_template("user_login.html")


# @app.route("/user/dashboard")
# def user_dashboard():
#     if "user_id" not in session:
#         return redirect(url_for("user_login"))

#     # 🔥 ALWAYS CHECK DB (single source of truth)
#     attendance_marked = has_marked_today(session["user_id"])

#     return render_template(
#         "user_dashboard.html",
#         attendance_marked=attendance_marked
#     )


# @app.route("/user/start_camera", methods=["POST"])
# def start_camera():
#     if "user_id" not in session:
#         return "Unauthorized", 401

#     user_id = session["user_id"]

#     if has_marked_today(user_id):
#         return "Attendance already marked", 200

#     # 🔥 DO NOT set attendance in session
#     subprocess.Popen(["python", "attendance.py", str(user_id)])

#     return "Camera started", 200


# # =========================================================
# # ======================= ADMIN SIDE ======================
# # =========================================================

# @app.route("/admin/login", methods=["GET", "POST"])
# def admin_login():
#     if request.method == "POST":
#         username = request.form["username"].strip()
#         password = request.form["password"].strip()

#         admin = get_user(username, password, "admin")

#         if admin:
#             session.clear()
#             session["admin"] = admin["username"]
#             return redirect(url_for("dashboard"))
#         else:
#             return render_template("admin_login.html", error="Invalid admin credentials")

#     return render_template("admin_login.html")


# @app.route("/dashboard")
# def dashboard():
#     if "admin" not in session:
#         return redirect(url_for("admin_login"))

#     return render_template("admin_dashboard.html")


# @app.route("/admin/attendance")
# def admin_attendance():
#     if "admin" not in session:
#         return redirect(url_for("admin_login"))

#     records = get_all_attendance()
#     return render_template("view_attendance.html", records=records)


# @app.route("/register", methods=["GET", "POST"])
# def register():
#     if "admin" not in session:
#         return redirect(url_for("admin_login"))

#     if request.method == "POST":
#         student_name = request.form["name"].strip()

#         add_student_user(student_name)
#         subprocess.Popen(["python", "capture_faces.py", student_name])

#         flash(
#             f"Student registered successfully. "
#             f"Username: {student_name} | Password: student123",
#             "success"
#         )
#         return redirect(url_for("dashboard"))

#     return render_template("register.html")


# @app.route("/train")
# def train():
#     if "admin" not in session:
#         return redirect(url_for("admin_login"))

#     subprocess.Popen(["python", "train_faces.py"])
#     flash("Face model trained successfully", "success")
#     return redirect(url_for("dashboard"))


# # =========================================================
# # LOGOUT
# # =========================================================

# @app.route("/logout")
# def logout():
#     session.clear()
#     return redirect(url_for("home"))


# # =========================================================
# # RUN SERVER
# # =========================================================

# if __name__ == "__main__":
#     app.run(debug=True)

from flask import Flask, render_template, redirect, url_for, request, session, flash, jsonify
import subprocess
from db import get_connection

app = Flask(__name__)
app.secret_key = "smart_attendance_secret"

# =========================================================
# DATABASE HELPERS (MySQL)
# =========================================================

def get_user(username, password, role):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM users WHERE username=%s AND password=%s AND role=%s",
        (username, password, role)
    )
    user = cursor.fetchone()

    cursor.close()
    conn.close()
    return user


def add_student_user(username):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO users (username, password, role) VALUES (%s, %s, %s)",
            (username, "student123", "student")
        )
        conn.commit()
    except Exception:
        pass

    cursor.close()
    conn.close()


def get_all_attendance():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT 
            COALESCE(u.username, 'Unknown') AS username,
            a.date,
            a.time,
            a.status
        FROM attendance a
        LEFT JOIN users u ON a.user_id = u.id
        ORDER BY a.date DESC, a.time DESC
    """)
    records = cursor.fetchall()

    cursor.close()
    conn.close()
    return records


def has_marked_today(user_id):
    conn = get_connection()
    cursor = conn.cursor(buffered=True)  # IMPORTANT

    cursor.execute(
        "SELECT 1 FROM attendance WHERE user_id=%s AND date=CURDATE()",
        (user_id,)
    )

    result = cursor.fetchone()

    cursor.close()
    conn.close()
    return result is not None


# =========================================================
# HOME PAGE
# =========================================================

@app.route("/")
def home():
    return render_template("index.html")


# =========================================================
# ======================= USER SIDE =======================
# =========================================================

@app.route("/user/login", methods=["GET", "POST"])
def user_login():
    if request.method == "POST":
        username = request.form["username"].strip()
        password = request.form["password"].strip()

        user = get_user(username, password, "student")

        if user:
            session.clear()
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            return redirect(url_for("user_dashboard"))
        else:
            flash("Invalid username or password", "error")
            return redirect(url_for("user_login"))

    return render_template("user_login.html")


@app.route("/user/dashboard")
def user_dashboard():
    if "user_id" not in session:
        return redirect(url_for("user_login"))

    attendance_marked = has_marked_today(session["user_id"])

    return render_template(
        "user_dashboard.html",
        attendance_marked=attendance_marked
    )


@app.route("/user/start_camera", methods=["POST"])
def start_camera():
    if "user_id" not in session:
        return "Unauthorized", 401

    user_id = session["user_id"]

    if has_marked_today(user_id):
        return "Attendance already marked", 200

    subprocess.Popen(["python", "attendance.py", str(user_id)])
    return "Camera started", 200


# ✅ NEW ROUTE — THIS IS THE KEY FIX
@app.route("/user/check_attendance")
def check_attendance():
    if "user_id" not in session:
        return jsonify({"marked": False})

    marked = has_marked_today(session["user_id"])
    return jsonify({"marked": marked})


# =========================================================
# ======================= ADMIN SIDE ======================
# =========================================================

@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        username = request.form["username"].strip()
        password = request.form["password"].strip()

        admin = get_user(username, password, "admin")

        if admin:
            session.clear()
            session["admin"] = admin["username"]
            return redirect(url_for("dashboard"))
        else:
            return render_template("admin_login.html", error="Invalid admin credentials")

    return render_template("admin_login.html")


@app.route("/dashboard")
def dashboard():
    if "admin" not in session:
        return redirect(url_for("admin_login"))

    return render_template("admin_dashboard.html")


@app.route("/admin/attendance")
def admin_attendance():
    if "admin" not in session:
        return redirect(url_for("admin_login"))

    records = get_all_attendance()
    return render_template("view_attendance.html", records=records)


@app.route("/register", methods=["GET", "POST"])
def register():
    if "admin" not in session:
        return redirect(url_for("admin_login"))

    if request.method == "POST":
        student_name = request.form["name"].strip()

        add_student_user(student_name)
        subprocess.Popen(["python", "capture_faces.py", student_name])

        flash(
            f"Student registered successfully. "
            f"Username: {student_name} | Password: student123",
            "success"
        )
        return redirect(url_for("dashboard"))

    return render_template("register.html")


@app.route("/train")
def train():
    if "admin" not in session:
        return redirect(url_for("admin_login"))

    subprocess.Popen(["python", "train_faces.py"])
    flash("Face model trained successfully", "success")
    return redirect(url_for("dashboard"))


# =========================================================
# LOGOUT
# =========================================================

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))


# =========================================================
# RUN SERVER
# =========================================================

if __name__ == "__main__":
    app.run(debug=True)
