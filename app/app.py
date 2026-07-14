from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load Model
with open("../models/random_forest_model.pkl", "rb") as f:
    model = pickle.load(f)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    gender = 1 if request.form["gender"] == "Male" else 0
    car = 1 if request.form["car_owner"] == "Yes" else 0
    property_owner = 1 if request.form["property_owner"] == "Yes" else 0

    children = int(request.form["children"])
    income = float(request.form["income"])

    income_type = int(request.form["income_type"])
    education = int(request.form["education"])
    family_status = int(request.form["family_status"])
    housing = int(request.form["housing_type"])

    age_days = int(request.form["age_days"])
    employment_days = int(request.form["employment_days"])

    occupation = int(request.form["occupation"])

    family_members = float(request.form["family_members"])
    months_balance = int(request.form["months_balance"])

    features = np.array([[

        100001,              # ID
        gender,
        car,
        property_owner,
        children,
        income,
        income_type,
        education,
        family_status,
        housing,
        age_days,
        employment_days,
        1,                   # FLAG_MOBIL
        0,                   # FLAG_WORK_PHONE
        0,                   # FLAG_PHONE
        0,                   # FLAG_EMAIL
        occupation,
        family_members,
        months_balance

    ]])

    prediction = model.predict(features)[0]

    if prediction == 1:
        result = "✅ Credit Card Approved"
    else:
        result = "❌ Credit Card Rejected"

    return render_template("index.html", prediction_text=result)


if __name__ == "__main__":
    app.run(debug=True)