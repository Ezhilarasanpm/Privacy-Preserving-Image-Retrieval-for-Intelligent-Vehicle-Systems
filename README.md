## 📌 Project Overview

This project implements a **real-time AI-powered accident detection and secure evidence management system** using live camera input. When an accident-related image is shown to the laptop camera, the system automatically detects the event, generates a unique case ID, encrypts the captured evidence, uploads it to AWS S3 cloud storage, and sends an email notification to the concerned authority. The police access portal retrieves stored evidence directly from the cloud.

---

## 🎯 Key Features

* 📷 Real-time camera-based accident detection
* 🤖 AI-based detection using YOLO
* 🔐 Secure image encryption using AES-GCM
* 🧠 Feature extraction using ResNet-50
* ☁️ Cloud storage integration with AWS S3
* 📧 Automated email notification system
* 🚔 Web-based police access dashboard
* 🆔 Automatic case ID and timestamp generation

---

## 🏗 System Architecture

1. Live camera captures video feed
2. YOLO model detects accident-related event
3. System captures frame and generates Case ID
4. Image is encrypted using AES-GCM
5. Features are extracted using ResNet-50
6. Evidence uploaded to AWS S3
7. Email notification sent to authority
8. Police dashboard fetches images from S3

---

## 🛠 Technologies Used

* Python 3.12
* OpenCV
* YOLO (Ultralytics)
* ResNet-50 (TorchVision)
* AES-GCM (Cryptography Library)
* AWS S3 (Cloud Storage)
* Flask (Web Portal)
* SMTP (Email Notification)
* Git & GitHub

---

## ☁️ Cloud Integration

The system integrates with Amazon S3 for secure cloud storage of:

* Original captured image
* Encrypted evidence file
* Extracted feature vector

This ensures scalability, centralized storage, and secure evidence handling.

---

## 📂 Project Structure

```
Privacy_Project/
│
├── main.py
├── cloud_storage.py
├── notification.py
├── event_detection.py
├── encryption.py
├── feature_extraction.py
├── police_access.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🔐 Security Features

* AES-GCM encryption for data confidentiality
* Cloud-based secure storage
* Controlled police access portal
* Automated alert mechanism

---

## ▶️ How to Run the Project

### 1️⃣ Install dependencies

```
pip install -r requirements.txt
```

### 2️⃣ Configure AWS

```
aws configure
```

Enter:

* AWS Access Key
* AWS Secret Key
* Region

### 3️⃣ Run the system

```
python main.py
```

### 4️⃣ Run Police Dashboard

```
python police_access.py
```

Open in browser:

```
http://127.0.0.1:5000
```

---

## 📧 Email Notification Setup

Enable 2-Step Verification in Gmail and generate an App Password.
Add the app password inside `notification.py`.

---

## 📊 Results

The system successfully demonstrated:

* Real-time accident detection
* Automatic case generation
* Secure encrypted evidence storage
* Cloud-based retrieval
* Automated alert notification

The system ensures reliability, privacy preservation, and scalability for intelligent accident evidence management.

---

## 🔮 Future Enhancements

* GPS-based accident location tagging
* Multi-camera surveillance integration
* Database-based case indexing
* Role-based authentication system
* Secure pre-signed S3 URL access
* Deployment on AWS EC2 for production

---

## 👨‍💻 Author

Ezhilarasan PM
Final Year Project
Department of Computer Science

---

# 🔥 Optional (Add Badges at Top)

If you want it to look more professional, add this at top of README:

```
![Python](https://img.shields.io/badge/Python-3.12-blue)
![AWS](https://img.shields.io/badge/AWS-S3-orange)
![AI](https://img.shields.io/badge/AI-YOLO-green)
![License](https://img.shields.io/badge/License-Academic-lightgrey)
```

---

Your GitHub will now look professional and industry-level 💪

---
