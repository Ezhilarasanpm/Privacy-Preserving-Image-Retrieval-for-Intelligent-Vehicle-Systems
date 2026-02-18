from flask import Flask, render_template, request, send_file
import os

app = Flask(__name__)

ACCESS_KEY = "12345"
CASE_FOLDER = "cases"

@app.route("/", methods=["GET", "POST"])
def home():

    # Get all case folders
    if os.path.exists(CASE_FOLDER):
        cases = os.listdir(CASE_FOLDER)
    else:
        cases = []

    # Calculate statistics
    total_cases = len(cases)
    latest_case = sorted(cases)[-1] if cases else "No cases"

    if request.method == "POST":
        password = request.form.get("password")

        if password == ACCESS_KEY:
            return render_template("index.html",
                                   cases=cases,
                                   authorized=True,
                                   total_cases=total_cases,
                                   latest_case=latest_case)
        else:
            return render_template("index.html",
                                   error="Invalid Access Key")

    return render_template("index.html")

@app.route("/view/<case_id>")
def view_case(case_id):
    return send_file(os.path.join(CASE_FOLDER, case_id, "decrypted.jpg"))

@app.route("/download/<case_id>")
def download_case(case_id):
    return send_file(os.path.join(CASE_FOLDER, case_id, "decrypted.jpg"),
                     as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
