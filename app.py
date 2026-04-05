from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

model = joblib.load("model.pkl")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    temperature = float(request.form['temperature'])
    humidity = float(request.form['humidity'])
    rainfall = float(request.form['rainfall'])

    prediction = model.predict([[temperature, humidity, rainfall]])

    if prediction[0] == 1:
        result = "Irrigation Required"
    else:
        result = "No Irrigation Needed"

    return render_template('index.html', prediction_text=result)

import os

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))