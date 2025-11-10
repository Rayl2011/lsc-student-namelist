import os, json
import firebase_admin
from firebase_admin import credentials, firestore
from flask import Flask, render_template, request

app = Flask(__name__)

# Detect environment (local vs Cloudflare)
if os.path.exists("student-namelist-firebase-adminsdk-fbsvc-c8907ca615.json"):
    cred = credentials.Certificate("student-namelist-firebase-adminsdk-fbsvc-c8907ca615.json")
else:
    cred_dict = json.loads(os.environ["FIREBASE_KEY"])
    cred = credentials.Certificate(cred_dict)

firebase_admin.initialize_app(cred)
db = firestore.client()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/search", methods=["POST"])
def search():
    search_type = request.form["type"]
    keyword = request.form["keyword"].strip()
    results = []

    if search_type == "email":
        query = db.collection("students").where("Email", "==", keyword).get()
    else:
        query = db.collection("students").where("ClassNumber", "==", keyword).get()

    for doc in query:
        results.append(doc.to_dict())

    return render_template("result.html", results=results)

if __name__ == "__main__":
    app.run(debug=True)
