from flask import Flask, render_template, request
from model import predict_disease

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():
    fever = int(request.form['fever'])
    cough = int(request.form['cough'])
    headache = int(request.form['headache'])
    fatigue = int(request.form['fatigue'])

    symptoms = [fever, cough, headache, fatigue]
    result = predict_disease(symptoms)

    return render_template("index.html", prediction=result)

if __name__ == "__main__":
    import os

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))