import sqlite3

# Connect to database
conn = sqlite3.connect("attendance.db")
cursor = conn.cursor()

# =========================
# Attendance table
# =========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS attendance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    face_name TEXT,
    date TEXT,
    time TEXT,
    status TEXT
)
""")

# =========================
# Users table (Admin + Students)
# =========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT,
    role TEXT
)
""")

# =========================
# Insert default admin
# =========================
cursor.execute("""
INSERT OR IGNORE INTO users (username, password, role)
VALUES (?, ?, ?)
""", ("admin", "admin123", "admin"))

conn.commit()
conn.close()

print("Database created successfully with users & attendance tables")
