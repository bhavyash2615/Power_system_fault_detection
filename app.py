from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from utils import predict

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def prediction():

    data = request.get_json()

    print("Received:", data)

    values = [
        int(data["fault_id"]),
        data["location"],
        float(data["voltage"]),
        float(data["current"]),
        float(data["power_load"]),
        float(data["temperature"]),
        float(data["wind_speed"]),
        data["weather"],
        data["maintenance"],
        data["health"],
        float(data["duration"]),
        float(data["downtime"])
    ]

    result = predict(values)

    print(result)

    prediction = result["predictions"][0]["values"][0][0]
    probs = result["predictions"][0]["values"][0][1]

    return jsonify({
        "predicted_fault": prediction,
        "confidence": {
            "Line Breakage": round(probs[0]*100,2),
            "Overheating": round(probs[1]*100,2),
            "Transformer Failure": round(probs[2]*100,2)
        }
    })

if __name__ == "__main__":
    app.run(debug=True)