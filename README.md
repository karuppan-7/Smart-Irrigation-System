# 🌱 AI Smart Irrigation System

An AI-powered irrigation prediction system developed using **Python**, **Flask**, and **Machine Learning**.

---

## 📌 Features

- Predict irrigation requirements using AI
- Soil moisture analysis
- Temperature monitoring
- Humidity monitoring
- Rainfall analysis
- Crop selection
- Soil type selection
- SQLite prediction history
- Responsive web interface

---

## 🛠 Technologies

- Python
- Flask
- HTML
- CSS
- JavaScript
- SQLite
- Scikit-learn
- Pandas
- Joblib

---

## 📂 Project Structure

```
AI-Smart-Irrigation/
│
├── app.py
├── config.py
├── model.py
├── predictor.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── static/
│   ├── style.css
│   └── script.js
│
├── dataset/
│   └── irrigation.csv
│
├── models/
│   └── irrigation_model.pkl
│
└── database/
    └── irrigation.db
```

---

## ⚙ Installation

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

### Windows

```bash
venv\Scripts\activate
```

### Linux/macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Train the model:

```bash
python model.py
```

Run the application:

```bash
python app.py
```

Open:

```
http://127.0.0.1:5000
```

---

## 📊 Model

Current Model:

- Decision Tree Classifier

Future Improvements:

- Random Forest
- XGBoost
- LightGBM
- Deep Learning Model

---

## 👨‍💻 Author

AI Portfolio Project