from flask import Flask, render_template, request
import pickle
import json
import os

app = Flask(__name__)

# =========================
# Load Model & Vectorizer
# =========================
if not os.path.exists("model.pkl") or not os.path.exists("vectorizer.pkl"):
    raise FileNotFoundError("Model or Vectorizer file not found. Train the model first.")

with open("model.pkl", "rb") as f:
    model = pickle.load(f)

with open("vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

# =========================
# Load Schemes JSON
# =========================
if not os.path.exists("schemes.json"):
    raise FileNotFoundError("schemes.json file not found.")

with open("schemes.json", "r", encoding="utf-8") as f:
    schemes = json.load(f)

# =========================
# Home Route
# =========================
@app.route("/")
def home():
    return render_template("index.html")

# =========================
# Prediction Route
# =========================
@app.route("/predict", methods=["POST"])
def predict():
    full_name = request.form.get("full_name")
    age = request.form.get("age")
    gender = request.form.get("gender")
    state = request.form.get("state")
    category = request.form.get("category")
    occupation = request.form.get("occupation")

# Basic validation
    if not all([full_name, age, gender, state, category, occupation]):
        return render_template("index.html", error="Please fill all personal details")

    
    user_input = request.form.get("message")
    income_range = request.form.get("income_range")

    if not user_input:
        return render_template("index.html", error="Please enter your query")

    if not income_range:
        return render_template("index.html", error="Please select income range")

    # Extract max income from range
    try:
        min_income, max_income = income_range.split("-")
        income = int(max_income)
    except:
        return render_template("index.html", error="Invalid income range")

    # Vectorize input
    vector = vectorizer.transform([user_input])

    # Predict category
    prediction = model.predict(vector)[0]

    # Get probability confidence
    probabilities = model.predict_proba(vector)
    confidence = float(round(max(probabilities[0]) * 100, 2))

    # Get scheme list
    scheme_list = schemes.get(prediction)

    if not scheme_list:
        return render_template("index.html", error="No scheme found for this category")

    eligible_schemes = []
    non_eligible_schemes = []

    # Income eligibility check
    for scheme in scheme_list:
        if income <= scheme.get("income_limit", 0):
            eligible_schemes.append(scheme)
        else:
            non_eligible_schemes.append(scheme)

    return render_template(
    "index.html",
    result=prediction,
    confidence=confidence,
    eligible_schemes=eligible_schemes,
    non_eligible_schemes=non_eligible_schemes,
    user={
        "name": full_name,
        "age": age,
        "gender": gender,
        "state": state,
        "category": category,
        "occupation": occupation
    }
)

    

# =========================
# Run App
# =========================
if __name__ == "__main__":
    app.run(debug=True)
