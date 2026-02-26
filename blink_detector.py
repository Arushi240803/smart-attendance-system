import cv2
import mediapipe as mp
import numpy as np

mp_face_mesh = mp.solutions.face_mesh

LEFT_EYE = [33, 160, 158, 133, 153, 144]
RIGHT_EYE = [362, 385, 387, 263, 373, 380]

def eye_aspect_ratio(eye):
    A = np.linalg.norm(eye[1] - eye[5])
    B = np.linalg.norm(eye[2] - eye[4])
    C = np.linalg.norm(eye[0] - eye[3])
    return (A + B) / (2.0 * C)

def detect_blink(cap, timeout=10):
    start_time = cv2.getTickCount()
    closed_frames = 0

    with mp_face_mesh.FaceMesh(refine_landmarks=True) as face_mesh:
        while True:
            ret, frame = cap.read()
            if not ret:
                return False

            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = face_mesh.process(rgb)

            if results.multi_face_landmarks:
                landmarks = results.multi_face_landmarks[0].landmark
                h, w, _ = frame.shape

                left_eye = np.array([(int(landmarks[i].x * w), int(landmarks[i].y * h)) for i in LEFT_EYE])
                right_eye = np.array([(int(landmarks[i].x * w), int(landmarks[i].y * h)) for i in RIGHT_EYE])

                ear = (eye_aspect_ratio(left_eye) + eye_aspect_ratio(right_eye)) / 2

                if ear < 0.2:
                    closed_frames += 1
                else:
                    if closed_frames >= 3:
                        return True
                    closed_frames = 0

                cv2.putText(
                    frame,
                    "Please blink to confirm attendance",
                    (30, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 0, 255),
                    2
                )

            cv2.imshow("Blink Verification", frame)

            if cv2.waitKey(1) & 0xFF == 27:
                return False

            elapsed = (cv2.getTickCount() - start_time) / cv2.getTickFrequency()
            if elapsed > timeout:
                return False
