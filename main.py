import cv2
import os
import sqlite3
from datetime import datetime

from event_detection import detect_event
from encryption import encrypt_image
from feature_extraction import extract_features
from notification import send_email
from cloud_storage import upload_file_to_s3


# -------------------------------
# DATABASE SETUP (VERY IMPORTANT)
# -------------------------------
DB_NAME = "cases.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS cases (
        case_id TEXT PRIMARY KEY,
        timestamp TEXT,
        s3_path TEXT,
        status TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()


def save_case_to_db(case_id, s3_path):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO cases (case_id, timestamp, s3_path, status)
    VALUES (?, ?, ?, ?)
    """, (
        case_id,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        s3_path,
        "NEW"
    ))

    conn.commit()
    conn.close()

    print("✅ Case saved to database")


# -------------------------------
# CAMERA DETECTION
# -------------------------------
def start_camera_detection():

    cap = cv2.VideoCapture(0)
    print("📷 Camera Started... Show accident image to camera.")

    while True:
        ret, frame = cap.read()

        if not ret:
            print("❌ Camera access failed.")
            break

        cv2.imshow("Live Camera - Press Q to Quit", frame)

        temp_path = "temp_frame.jpg"
        cv2.imwrite(temp_path, frame)

        # Detect Event
        event = detect_event(temp_path)

        if event:
            print("🚨 Accident Detected!")

            # Generate Case ID
            case_id = "CASE_" + datetime.now().strftime("%Y%m%d_%H%M%S")

            encrypted_file = "encrypted.bin"
            feature_file = "feature.npy"

            # -------------------------------
            # Encrypt Image
            # -------------------------------
            encrypt_image(temp_path, encrypted_file)

            # -------------------------------
            # Extract Features
            # -------------------------------
            extract_features(temp_path, feature_file)

            # -------------------------------
            # Upload Files to AWS S3
            # -------------------------------
            upload_file_to_s3(temp_path, f"{case_id}/original.jpg")
            upload_file_to_s3(encrypted_file, f"{case_id}/encrypted.bin")
            upload_file_to_s3(feature_file, f"{case_id}/feature.npy")

            print("✅ Files uploaded to S3")

            # -------------------------------
            # SAVE CASE FOR POLICE PORTAL
            # -------------------------------
            save_case_to_db(case_id, f"{case_id}/")

            # -------------------------------
            # Send Email Alert
            # -------------------------------
            send_email(case_id)

            print("✅ Email Sent")
            print("✅ Case Successfully Created:", case_id)

            break

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    start_camera_detection()
