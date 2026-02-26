# import cv2
# import face_recognition
# import pickle
# import datetime
# import sqlite3
# import sys
# import time
# import os

# # ==================================================
# # GET LOGGED-IN USER
# # ==================================================
# if len(sys.argv) < 2:
#     print("❌ Username not provided")
#     sys.exit(1)

# logged_in_user = sys.argv[1]

# # ==================================================
# # LOAD FACE DATA
# # ==================================================
# if not os.path.exists("face_data.pkl"):
#     print("❌ face_data.pkl not found. Train model first.")
#     sys.exit(1)

# with open("face_data.pkl", "rb") as f:
#     known_encodings, known_names = pickle.load(f)

# # ==================================================
# # DATABASE CONNECTION
# # ==================================================
# conn = sqlite3.connect("attendance.db")
# cursor = conn.cursor()

# today = datetime.date.today().strftime("%d-%m-%Y")

# # ==================================================
# # CHECK IF ATTENDANCE ALREADY MARKED
# # ==================================================
# cursor.execute("""
#     SELECT 1 FROM attendance
#     WHERE username=? AND date=?
# """, (logged_in_user, today))

# if cursor.fetchone():
#     print("ℹ Attendance already marked for today")
#     conn.close()
#     sys.exit(0)

# # ==================================================
# # CAMERA INITIALIZATION
# # ==================================================
# cap = cv2.VideoCapture(0)
# if not cap.isOpened():
#     print("❌ Cannot access camera")
#     conn.close()
#     sys.exit(1)

# print("📷 Camera started. Looking for face...")

# attendance_marked = False
# start_time = time.time()
# MAX_RUNTIME = 30  # seconds

# try:
#     while True:
#         # Stop camera after timeout
#         if time.time() - start_time > MAX_RUNTIME:
#             print("⏰ Face not detected within time limit")
#             break

#         ret, frame = cap.read()
#         if not ret:
#             print("❌ Failed to grab frame")
#             break

#         rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

#         face_locations = face_recognition.face_locations(rgb_frame)
#         face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

#         for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):

#             # Compute distances instead of first True match
#             distances = face_recognition.face_distance(
#                 known_encodings, face_encoding
#             )

#             best_match_index = distances.argmin()
#             confidence = distances[best_match_index]

#             name = "Unknown"

#             if confidence < 0.5:
#                 name = known_names[best_match_index]

#                 # ✅ Match login user with face
#                 if name == logged_in_user and not attendance_marked:
#                     now = datetime.datetime.now()
#                     time_now = now.strftime("%H:%M:%S")

#                     cursor.execute("""
#                         INSERT INTO attendance
#                         (username, face_name, date, time, status)
#                         VALUES (?, ?, ?, ?, ?)
#                     """, (
#                         logged_in_user,
#                         name,
#                         today,
#                         time_now,
#                         "Present"
#                     ))

#                     conn.commit()
#                     attendance_marked = True

#                     print(f"✅ Attendance marked for {name}")
#                     raise StopIteration

#             # Draw face box
#             cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
#             cv2.putText(
#                 frame,
#                 name,
#                 (left, top - 10),
#                 cv2.FONT_HERSHEY_SIMPLEX,
#                 0.9,
#                 (0, 255, 0),
#                 2
#             )

#         cv2.imshow("Smart Attendance System", frame)

#         if cv2.waitKey(1) & 0xFF == ord("q"):
#             print("❌ User terminated camera")
#             break

# except StopIteration:
#     pass

# finally:
#     cap.release()
#     cv2.destroyAllWindows()
#     conn.close()
#     print("🔒 Camera closed, resources released")


# import cv2
# import face_recognition
# import pickle
# import sys
# import time
# import os
# from db import get_connection

# # ==================================================
# # GET LOGGED-IN USER ID
# # ==================================================
# if len(sys.argv) < 2:
#     print("❌ User ID not provided")
#     sys.exit(1)

# user_id = int(sys.argv[1])
# print("🔥 attendance.py started for user_id:", user_id)

# # ==================================================
# # LOAD FACE DATA
# # ==================================================
# if not os.path.exists("face_data.pkl"):
#     print("❌ face_data.pkl not found. Train model first.")
#     sys.exit(1)

# with open("face_data.pkl", "rb") as f:
#     known_encodings, known_names = pickle.load(f)

# print("📦 Loaded face data for users:", known_names)

# # ==================================================
# # DATABASE CONNECTION (MySQL)
# # ==================================================
# conn = get_connection()
# cursor = conn.cursor(dictionary=True)

# # ==================================================
# # CHECK IF ATTENDANCE ALREADY MARKED TODAY
# # ==================================================
# cursor.execute(
#     "SELECT 1 FROM attendance WHERE user_id=%s AND date=CURDATE()",
#     (user_id,)
# )

# if cursor.fetchone():
#     print("ℹ Attendance already marked for today")
#     cursor.close()
#     conn.close()
#     sys.exit(0)

# # ==================================================
# # GET USERNAME FROM DB
# # ==================================================
# cursor.execute("SELECT username FROM users WHERE id=%s", (user_id,))
# user = cursor.fetchone()

# if not user:
#     print("❌ Invalid user ID")
#     cursor.close()
#     conn.close()
#     sys.exit(1)

# # 🔧 NORMALIZE username
# logged_in_username = user["username"].strip().lower()
# print("👤 Logged-in username:", logged_in_username)

# # ==================================================
# # CAMERA INITIALIZATION
# # ==================================================
# cap = cv2.VideoCapture(0)
# if not cap.isOpened():
#     print("❌ Cannot access camera")
#     cursor.close()
#     conn.close()
#     sys.exit(1)

# print("📷 Camera started. Looking for face...")

# attendance_marked = False
# start_time = time.time()
# MAX_RUNTIME = 30  # seconds

# try:
#     while True:
#         if time.time() - start_time > MAX_RUNTIME:
#             print("⏰ Face not detected within time limit")
#             break

#         ret, frame = cap.read()
#         if not ret:
#             print("❌ Failed to grab frame")
#             break

#         rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

#         face_locations = face_recognition.face_locations(rgb_frame)
#         face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

#         for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):

#             distances = face_recognition.face_distance(known_encodings, face_encoding)
#             best_match_index = distances.argmin()
#             confidence = distances[best_match_index]

#             name = "Unknown"

#             if confidence < 0.5:
#                 # 🔧 NORMALIZE face label
#                 name = known_names[best_match_index].strip().lower()
#                 print("👁 Detected face:", name, "| confidence:", confidence)

#                 # ✅ SAFE MATCH
#                 if name == logged_in_username and not attendance_marked:
#                     print("✅ Face matched. Inserting attendance...")

#                     cursor.execute(
#                         """
#                         INSERT INTO attendance (user_id, date, time, status)
#                         VALUES (%s, CURDATE(), CURTIME(), 'present')
#                         """,
#                         (user_id,)
#                     )

#                     conn.commit()
#                     attendance_marked = True
#                     print("🎉 Attendance successfully marked")
#                     raise StopIteration

#             # Draw face box
#             cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
#             cv2.putText(
#                 frame,
#                 name,
#                 (left, top - 10),
#                 cv2.FONT_HERSHEY_SIMPLEX,
#                 0.9,
#                 (0, 255, 0),
#                 2
#             )

#         cv2.imshow("Smart Attendance System", frame)

#         if cv2.waitKey(1) & 0xFF == ord("q"):
#             print("❌ Camera closed by user")
#             break

# except StopIteration:
#     pass

# finally:
#     cap.release()
#     cv2.destroyAllWindows()
#     cursor.close()
#     conn.close()
#     print("🔒 Camera closed, resources released")

# import cv2
# import face_recognition
# import pickle
# import sys
# import time
# import os
# from db import get_connection

# # ==================================================
# # GET LOGGED-IN USER ID
# # ==================================================
# if len(sys.argv) < 2:
#     print("❌ User ID not provided")
#     sys.exit(1)

# user_id = int(sys.argv[1])
# print("🔥 attendance.py started for user_id:", user_id)

# # ==================================================
# # LOAD FACE DATA
# # ==================================================
# if not os.path.exists("face_data.pkl"):
#     print("❌ face_data.pkl not found. Train model first.")
#     sys.exit(1)

# with open("face_data.pkl", "rb") as f:
#     known_encodings, known_names = pickle.load(f)

# print("📦 Loaded face data for users:", known_names)

# # ==================================================
# # DATABASE CONNECTION (MySQL)
# # ==================================================
# conn = get_connection()
# cursor = conn.cursor(dictionary=True)

# # ==================================================
# # CHECK IF ATTENDANCE ALREADY MARKED TODAY
# # ==================================================
# cursor.execute(
#     "SELECT 1 FROM attendance WHERE user_id=%s AND date=CURDATE()",
#     (user_id,)
# )

# if cursor.fetchone():
#     print("ℹ Attendance already marked for today")
#     cursor.close()
#     conn.close()
#     sys.exit(0)

# # ==================================================
# # GET USERNAME FROM DB
# # ==================================================
# cursor.execute("SELECT username FROM users WHERE id=%s", (user_id,))
# user = cursor.fetchone()

# if not user:
#     print("❌ Invalid user ID")
#     cursor.close()
#     conn.close()
#     sys.exit(1)

# logged_in_username = user["username"].strip().lower()
# print("👤 Logged-in username:", logged_in_username)

# # ==================================================
# # CAMERA INITIALIZATION
# # ==================================================
# cap = cv2.VideoCapture(0)
# if not cap.isOpened():
#     print("❌ Cannot access camera")
#     cursor.close()
#     conn.close()
#     sys.exit(1)

# print("📷 Camera started. Looking for face...")

# attendance_marked = False
# start_time = time.time()
# MAX_RUNTIME = 30  # seconds

# try:
#     while True:
#         if time.time() - start_time > MAX_RUNTIME:
#             print("⏰ Face not detected within time limit")
#             break

#         ret, frame = cap.read()
#         if not ret:
#             print("❌ Failed to grab frame")
#             break

#         rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

#         face_locations = face_recognition.face_locations(rgb_frame)
#         face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

#         for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):

#             distances = face_recognition.face_distance(known_encodings, face_encoding)
#             best_match_index = distances.argmin()
#             confidence = distances[best_match_index]

#             display_name = "Unknown"

#             if confidence < 0.5:
#                 detected_name = known_names[best_match_index].strip().lower()
#                 print("👁 Detected face:", detected_name, "| confidence:", confidence)

#                 # Show name only if it matches logged-in user
#                 if detected_name == logged_in_username:
#                     display_name = user["username"]

#                     if not attendance_marked:
#                         print("✅ Face matched. Inserting attendance...")

#                         cursor.execute(
#                             """
#                             INSERT INTO attendance (user_id, date, time, status)
#                             VALUES (%s, CURDATE(), CURTIME(), 'present')
#                             """,
#                             (user_id,)
#                         )
#                         conn.commit()
#                         attendance_marked = True

#                         # Visual confirmation
#                         cv2.putText(
#                             frame,
#                             "Attendance Marked",
#                             (40, 50),
#                             cv2.FONT_HERSHEY_SIMPLEX,
#                             1,
#                             (0, 255, 0),
#                             3
#                         )

#                         cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 3)
#                         cv2.putText(
#                             frame,
#                             display_name,
#                             (left, top - 10),
#                             cv2.FONT_HERSHEY_SIMPLEX,
#                             0.9,
#                             (0, 255, 0),
#                             2
#                         )

#                         cv2.imshow("Smart Attendance System", frame)
#                         cv2.waitKey(2000)  # ⏸ show result for 2 seconds
#                         raise StopIteration

#             # Draw face box (always visible)
#             cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
#             cv2.putText(
#                 frame,
#                 display_name,
#                 (left, top - 10),
#                 cv2.FONT_HERSHEY_SIMPLEX,
#                 0.9,
#                 (0, 255, 0),
#                 2
#             )

#         cv2.imshow("Smart Attendance System", frame)

#         if cv2.waitKey(1) & 0xFF == ord("q"):
#             print("❌ Camera closed by user")
#             break

# except StopIteration:
#     pass

# finally:
#     cap.release()
#     cv2.destroyAllWindows()
#     cursor.close()
#     conn.close()
#     print("🔒 Camera closed, resources released")

import cv2
import face_recognition
import pickle
import sys
import time
import os
from db import get_connection
from blink_detector import detect_blink   # 🔥 NEW IMPORT

# ==================================================
# GET LOGGED-IN USER ID
# ==================================================
if len(sys.argv) < 2:
    print("❌ User ID not provided")
    sys.exit(1)

user_id = int(sys.argv[1])
print("🔥 attendance.py started for user_id:", user_id)

# ==================================================
# LOAD FACE DATA
# ==================================================
if not os.path.exists("face_data.pkl"):
    print("❌ face_data.pkl not found. Train model first.")
    sys.exit(1)

with open("face_data.pkl", "rb") as f:
    known_encodings, known_names = pickle.load(f)

print("📦 Loaded face data for users:", known_names)

# ==================================================
# DATABASE CONNECTION (MySQL)
# ==================================================
conn = get_connection()
cursor = conn.cursor(dictionary=True)

# ==================================================
# CHECK IF ATTENDANCE ALREADY MARKED TODAY
# ==================================================
cursor.execute(
    "SELECT 1 FROM attendance WHERE user_id=%s AND date=CURDATE()",
    (user_id,)
)

if cursor.fetchone():
    print("ℹ Attendance already marked for today")
    cursor.close()
    conn.close()
    sys.exit(0)

# ==================================================
# GET USERNAME FROM DB
# ==================================================
cursor.execute("SELECT username FROM users WHERE id=%s", (user_id,))
user = cursor.fetchone()

if not user:
    print("❌ Invalid user ID")
    cursor.close()
    conn.close()
    sys.exit(1)

logged_in_username = user["username"].strip().lower()
print("👤 Logged-in username:", logged_in_username)

# ==================================================
# CAMERA INITIALIZATION
# ==================================================
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("❌ Cannot access camera")
    cursor.close()
    conn.close()
    sys.exit(1)

print("📷 Camera started. Looking for face...")

attendance_marked = False
start_time = time.time()
MAX_RUNTIME = 30  # seconds

try:
    while True:
        if time.time() - start_time > MAX_RUNTIME:
            print("⏰ Face not detected within time limit")
            break

        ret, frame = cap.read()
        if not ret:
            print("❌ Failed to grab frame")
            break

        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        face_locations = face_recognition.face_locations(rgb_frame)
        face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

        for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):

            distances = face_recognition.face_distance(known_encodings, face_encoding)
            best_match_index = distances.argmin()
            confidence = distances[best_match_index]

            display_name = "Unknown"

            if confidence < 0.5:
                detected_name = known_names[best_match_index].strip().lower()
                print("👁 Detected face:", detected_name, "| confidence:", confidence)

                if detected_name == logged_in_username and not attendance_marked:
                    display_name = user["username"]

                    # 🔥 BLINK VERIFICATION STEP
                    print("👁 Face matched. Please blink to confirm...")

                    blink_ok = detect_blink(cap)

                    if not blink_ok:
                        print("❌ Blink not detected. Attendance denied.")

                        cv2.putText(
                            frame,
                            "Blink not detected",
                            (40, 50),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            1,
                            (0, 0, 255),
                            3
                        )
                        cv2.imshow("Smart Attendance System", frame)
                        cv2.waitKey(2000)
                        raise StopIteration

                    # ✅ BLINK CONFIRMED → MARK ATTENDANCE
                    print("✅ Blink detected. Marking attendance...")

                    cursor.execute(
                        """
                        INSERT INTO attendance (user_id, date, time, status)
                        VALUES (%s, CURDATE(), CURTIME(), 'present')
                        """,
                        (user_id,)
                    )
                    conn.commit()
                    attendance_marked = True

                    cv2.putText(
                        frame,
                        "Attendance Marked",
                        (40, 50),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,
                        (0, 255, 0),
                        3
                    )

                    cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 3)
                    cv2.putText(
                        frame,
                        display_name,
                        (left, top - 10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.9,
                        (0, 255, 0),
                        2
                    )

                    cv2.imshow("Smart Attendance System", frame)
                    cv2.waitKey(2000)
                    raise StopIteration

            # Draw face box (always visible)
            cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
            cv2.putText(
                frame,
                display_name,
                (left, top - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.9,
                (0, 255, 0),
                2
            )

        cv2.imshow("Smart Attendance System", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            print("❌ Camera closed by user")
            break

except StopIteration:
    pass

finally:
    cap.release()
    cv2.destroyAllWindows()
    cursor.close()
    conn.close()
    print("🔒 Camera closed, resources released")
