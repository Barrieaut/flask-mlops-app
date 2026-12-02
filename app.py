from flask import Flask, request, jsonify
import numpy as np
from sklearn.linear_model import LinearRegression

app = Flask(__name__)

# Simple model predicting y = 2x + 1
X_train = np.array([[1], [2], [3], [4], [5]])
y_train = np.array([3, 5, 7, 9, 11])
model = LinearRegression().fit(X_train, y_train)


@app.route("/")
def home():
    return "<h3>MLOps Flask Prediction Service - Version 2.0 (Updated via CI/CD!)</h3>"


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(force=True)
    features = np.array(data["features"]).reshape(-1, 1)
    prediction = model.predict(features).tolist()
    return jsonify({"prediction": prediction})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
