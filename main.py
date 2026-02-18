import cv2
import os
from datetime import datetime

from event_detection import detect_event
from encryption import encrypt_image, decrypt_image
from feature_extraction import extract_features
from notification import send_email


def start_camera_detection():

    cap = cv2.VideoCapture(0)

    print("📷 Camera Started... Show accident image to camera.")

    while True:
        ret, frame = cap.read()

        if not ret:
            print("Failed to access camera")
            break

        cv2.imshow("Live Camera - Press Q to Quit", frame)

        # Save temporary frame for detection
        temp_path = "temp_frame.jpg"
        cv2.imwrite(temp_path, frame)

        event = detect_event(temp_path)

        if event:
            print("🚨 Accident Detected!")

            case_id = "CASE_" + datetime.now().strftime("%Y%m%d_%H%M%S")
            case_folder = os.path.join("cases", case_id)
            os.makedirs(case_folder, exist_ok=True)

            encrypted_file = os.path.join(case_folder, "encrypted.bin")
            decrypted_image = os.path.join(case_folder, "decrypted.jpg")
            feature_file = os.path.join(case_folder, "feature.npy")

            key = encrypt_image(temp_path, encrypted_file)
            decrypt_image(encrypted_file, decrypted_image, key)
            extract_features(temp_path, feature_file)
            send_email(case_id)

            print("✅ Case Created:", case_id)
            break

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    start_camera_detection()
