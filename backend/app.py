from flask import Flask, request, jsonify
import pickle
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Load model and vectorizer
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

with open("vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    review = data.get("review", "")
    if not review:
        return jsonify({"sentiment": "No input provided", "confidence": 0}), 400

    vect = vectorizer.transform([review])
    prediction = model.predict(vect)[0]
    probs = model.predict_proba(vect)[0]  # [prob_negative, prob_positive]
    confidence = round(float(max(probs)) * 100, 2)  # in %
    
    label = "positive" if prediction == 1 else "negative"
    return jsonify({"sentiment": label, "confidence": confidence})

if __name__ == "__main__":
    app.run(debug=True)