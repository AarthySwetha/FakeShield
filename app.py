# app.py
from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

# Load trained model & vectorizer
model = pickle.load(open("fakeshield_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():
    text = request.form['news']
    vectorized_text = vectorizer.transform([text])
    prediction = model.predict(vectorized_text)[0]
    result = "📰 Real News" if prediction == 0 else "🚨 Fake News"
    return render_template("index.html", prediction=result, news=text)

if __name__ == "__main__":
    app.run(debug=True)
