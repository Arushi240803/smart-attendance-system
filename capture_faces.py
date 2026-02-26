import cv2
import os
import sys

# Get student name from argument
if len(sys.argv) > 1:
    student_name = sys.argv[1]
else:
    student_name = input("Enter student name: ")  # fallback

save_path = f"dataset/{student_name}"
os.makedirs(save_path, exist_ok=True)

cap = cv2.VideoCapture(0)
count = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    cv2.imshow("Capture Faces - Press S to Save, Q to Quit", frame)
    key = cv2.waitKey(1)

    if key == ord('s'):
        img_path = f"{save_path}/{count}.jpg"
        cv2.imwrite(img_path, frame)
        print(f"Saved {img_path}")
        count += 1
    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
