import face_recognition
import os
import pickle

DATASET_DIR = "dataset"

known_encodings = []
known_names = []

print("Training started...")

for student_name in os.listdir(DATASET_DIR):
    student_folder = os.path.join(DATASET_DIR, student_name)

    if not os.path.isdir(student_folder):
        continue

    for image_name in os.listdir(student_folder):
        image_path = os.path.join(student_folder, image_name)

        image = face_recognition.load_image_file(image_path)
        face_locations = face_recognition.face_locations(image)

        if len(face_locations) != 1:
            continue  # skip bad images

        encoding = face_recognition.face_encodings(image)[0]

        known_encodings.append(encoding)
        known_names.append(student_name)

print("Training completed.")

# Save encodings
with open("face_data.pkl", "wb") as f:
    pickle.dump((known_encodings, known_names), f)

print("Encodings saved to face_data.pkl")
