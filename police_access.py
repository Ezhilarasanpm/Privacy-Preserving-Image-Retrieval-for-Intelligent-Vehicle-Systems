from flask import Flask, render_template, request, redirect, session
import sqlite3
import boto3

app = Flask(__name__)
app.secret_key = "supersecretkey"

# -----------------------------
# AWS CONFIG (same region you used)
# -----------------------------
BUCKET_NAME = "privacy-project-accident-images"   # 🔴 CHANGE THIS
REGION = "eu-north-1"

s3 = boto3.client(
    "s3",
    region_name=REGION,
    aws_access_key_id="your_aws_access_key_id",
    aws_secret_access_key="your_aws_secret_access_key "
)
# -----------------------------
# DATABASE FUNCTION
# -----------------------------
def get_cases():
    conn = sqlite3.connect("cases.db")
    cursor = conn.cursor()

    cursor.execute("SELECT case_id FROM cases ORDER BY timestamp DESC")
    rows = cursor.fetchall()

    conn.close()

    return [row[0] for row in rows]


# -----------------------------
# GENERATE SECURE S3 LINK
# -----------------------------
def generate_s3_url(object_key):
    url = s3.generate_presigned_url(
        'get_object',
        Params={'Bucket': BUCKET_NAME, 'Key': object_key},
        ExpiresIn=3600
    )
    return url


# -----------------------------
# LOGIN PAGE
# -----------------------------
@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":
        password = request.form["password"]

        if password == "police123":   # 🔐 your access key
            session["authorized"] = True
            return redirect("/dashboard")
        else:
            return render_template("index.html", error="Invalid Access Key")

    return render_template("index.html")


# -----------------------------
# DASHBOARD
# -----------------------------
@app.route("/dashboard")
def dashboard():

    if not session.get("authorized"):
        return redirect("/")

    cases = get_cases()

    total_cases = len(cases)
    latest_case = cases[0] if cases else "No Cases"

    return render_template(
        "index.html",
        authorized=True,
        cases=cases,
        total_cases=total_cases,
        latest_case=latest_case
    )


# -----------------------------
# VIEW FILE FROM S3
# -----------------------------
@app.route("/view/<case_id>")
def view_case(case_id):

    if not session.get("authorized"):
        return redirect("/")

    s3_key = f"{case_id}/original.jpg"

    url = generate_s3_url(s3_key)

    return redirect(url)


# -----------------------------
# DOWNLOAD ORIGINAL IMAGE
# -----------------------------
@app.route("/download/<case_id>")
def download_case(case_id):

    if not session.get("authorized"):
        return redirect("/")

    s3_key = f"{case_id}/original.jpg"

    url = generate_s3_url(s3_key)

    return redirect(url)


# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)
