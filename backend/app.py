from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle

# -----------------------------
# App Setup
# -----------------------------
app = Flask(__name__)
CORS(app)

# Load trained ML model
model = pickle.load(open("model.pkl", "rb"))


# -----------------------------
# Home Route
# -----------------------------
@app.route("/")
def home():
    return "JiviCare AI Backend Running ✅"


# -----------------------------
# Text → Features (Preprocessing)
# -----------------------------
def preprocess(text):

    text = text.lower()

    # Convert symptoms into numerical features
    features = [[
        1 if "fever" in text else 0,
        1 if "cough" in text else 0,
        1 if "headache" in text else 0,
        1 if "fatigue" in text else 0,
        1 if "thirst" in text else 0,
        1 if "chest" in text else 0
    ]]

    return features


# -----------------------------
# Prediction Route
# -----------------------------
@app.route("/predict", methods=["POST"])
def predict():

    try:
        data = request.json

        if not data:
            return jsonify({"error": "No input received"}), 400

        symptom = data.get("symptom", "")

        # Convert text to model input
        features = preprocess(symptom)

        # Predict disease
        disease = model.predict(features)[0]

        # Dummy risk score (can improve later)
        risk = 60

        return jsonify({
            "disease": disease,
            "risk": risk
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


# -----------------------------
# Run Server
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)