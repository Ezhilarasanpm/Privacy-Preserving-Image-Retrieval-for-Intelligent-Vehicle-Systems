import smtplib
from email.mime.text import MIMEText
from datetime import datetime

def send_email(case_id):

    # 🔹 STEP 1: ENTER YOUR REAL DETAILS HERE
    sender_email = "pmezhilarasan7@gmail.com"          # ← PUT YOUR REAL EMAIL
    receiver_email = "ezhilpm3@gmail.com"    # ← PUT POLICE EMAIL OR YOUR SECOND EMAIL
    app_password = "ajmmwtgyciqhfnli"    # ← PUT GMAIL APP PASSWORD HERE

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    subject = "🚨 Vehicle Incident Alert"
    body = f"""
    New Incident Detected!

    Case ID: {case_id}
    Time: {timestamp}

    Please check the system immediately.
    """

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = receiver_email

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, app_password)
        server.send_message(msg)
        server.quit()

        print("✅ Real Email Notification Sent Successfully!")

    except Exception as e:
        print("❌ Email sending failed:", e)
