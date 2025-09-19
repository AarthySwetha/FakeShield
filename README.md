# FakeShield
# 🛡️ FakeShield  
_A Machine Learning powered Fake News Detection Web App_

## 📌 Overview
FakeShield is a machine learning project designed to detect fake news articles.  
It uses **Natural Language Processing (NLP)** techniques and a **Passive-Aggressive Classifier** to classify news as **Real** or **Fake**.  

The project also includes a **Flask web app** for an interactive interface, where users can paste news text and instantly check if it’s fake.

---

## 🚀 Features
- 📰 **Detects Fake News** with high accuracy  
- ⚡ **Lightweight ML Model** (fast training & prediction)  
- 🌐 **Flask Web App** for easy use  
- 🎯 Ready-to-deploy on **Heroku, Render, or Railway**  
- 📊 Trained on real-world datasets like **WELFake**

---

## 🏗️ Tech Stack
- **Python 3**
- **pandas, scikit-learn** → data processing & ML model  
- **Flask** → web framework  
- **HTML (Jinja2 templates)** → frontend  

---

## 📂 Project Structure
FakeShield/
│
├── app.py # Flask web app
├── train_model.py # Script to train and save the ML model
├── train.csv # Sample training dataset
├── templates/
│ └── index.html # Frontend HTML
├── fakeshield_model.pkl # Saved model (generated after training)
├── requirements.txt # Dependencies
└── README.md # Project documentation

yaml
Copy code

---

## ⚡ Setup & Usage

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/<your-username>/FakeShield.git
cd FakeShield
2️⃣ Install Dependencies
bash
Copy code
pip install -r requirements.txt
3️⃣ Train the Model
bash
Copy code
python train_model.py
This will generate fakeshield_model.pkl.

4️⃣ Run the Web App
bash
Copy code
python app.py
App runs at 👉 http://127.0.0.1:5000

🧪 Example Usage
Paste a news headline/article into the web app input box, and FakeShield will instantly predict whether it is Real ✅ or Fake ❌.

📊 Dataset
WELFake Dataset

A smaller train.csv sample dataset is included for testing.

🚀 Deployment
You can deploy FakeShield on:

Heroku

Render

Railway

👩‍💻 Author
Aarthy Swetha M
🚀 Passionate about AI, ML, and building impactful projects

⭐ Contribute
If you’d like to improve FakeShield, feel free to fork the repo and submit a PR.
