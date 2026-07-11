#  Power System Fault Detection and Classification using IBM Watson Studio
## 🌐 Live Demo

**Application:** [https://power-system-fault-detection.onrender.com](https://power-system-fault-detection.onrender.com)

> The application is deployed on Render and uses an IBM Watson Machine Learning model hosted on IBM Cloud for real-time predictions.
## 📌 Overview

Power System Fault Detection and Classification is a machine learning-based web application that predicts the type of fault occurring in a power distribution system using operational and environmental parameters.

The machine learning model was developed using **IBM Watson Studio AutoAI** and deployed through **IBM Watson Machine Learning** on IBM Cloud. A Flask backend communicates with the deployed model through REST APIs, while an interactive HTML/CSS/JavaScript frontend allows users to perform real-time fault prediction.

---

# 🚀 Features

- Predicts power system fault types
- IBM Watson Studio AutoAI model
- IBM Watson Machine Learning Deployment
- REST API integration
- Interactive Web Interface
- Real-time prediction
- Confidence score visualization
- Responsive UI
- Dark/Light Mode

---

# 🏗️ System Architecture

```
                 User
                  │
                  ▼
     HTML + CSS + JavaScript
                  │
                  ▼
           Flask Backend
                  │
                  ▼
IBM Watson Machine Learning API
                  │
                  ▼
        Prediction Response
                  │
                  ▼
      Display Prediction Result
```

---

# 🧠 Machine Learning Workflow

1. Dataset Collection
2. Data Upload to IBM Watson Studio
3. AutoAI Experiment
4. Model Training
5. Pipeline Selection
6. Model Deployment
7. REST API Generation
8. Backend Integration
9. Frontend Integration
10. Real-time Prediction

---

# ☁ IBM Cloud Services Used

- IBM Watson Studio
- IBM Watson Machine Learning
- IBM Cloud Object Storage
- IBM Cloud Lite

---

# 📂 Dataset

Dataset Source:

https://www.kaggle.com/datasets/ziya07/power-system-faults-dataset

Dataset includes:

- Fault ID
- Fault Type
- Fault Location
- Voltage
- Current
- Power Load
- Temperature
- Wind Speed
- Weather Condition
- Maintenance Status
- Component Health
- Duration of Fault
- Downtime

---

# 🎯 Prediction Classes

The trained model predicts one of the following fault types:

- Line Breakage
- Transformer Failure
- Overheating

---

# 🛠️ Technologies Used

## Frontend

- HTML5
- CSS3
- JavaScript

## Backend

- Python
- Flask
- Flask-CORS
- Requests
- Python-dotenv

## Machine Learning

- IBM Watson Studio AutoAI
- IBM Watson Machine Learning

---

# 📁 Project Structure

```
Power_system_fault_detection/
│
├── app.py
├── utils.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
│
├── templates/
│   └── index.html
│
├── static/
    ├── style.css
    └── script.js

```

---

# ⚙ Installation

## Clone Repository

```bash
git clone https://github.com/bhavyash2615/Power_system_fault_detection.git

cd Power_system_fault_detection
```

---

## Create Virtual Environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux/Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env` file.

```
IBM_API_KEY=YOUR_API_KEY

DEPLOYMENT_URL=YOUR_PUBLIC_DEPLOYMENT_URL
```

---

## Run the Application

```bash
python app.py
```

Open browser:

```
http://127.0.0.1:5000
```

---

# 📊 Input Parameters

| Feature | Description |
|----------|-------------|
| Fault ID | Unique fault identifier |
| Fault Location | Latitude and Longitude |
| Voltage | Voltage reading |
| Current | Current reading |
| Power Load | Load on power system |
| Temperature | Ambient temperature |
| Wind Speed | Wind speed |
| Weather Condition | Weather status |
| Maintenance Status | Maintenance history |
| Component Health | Health of component |
| Duration of Fault | Fault duration |
| Downtime | System downtime |

---

# 📈 Output

The application returns

- Predicted Fault Type
- Confidence Scores

Example:

```
Predicted Fault

Transformer Failure

Confidence

Line Breakage          24%

Overheating            31%

Transformer Failure    45%
```

---

## ☁ Deployment

The complete application is deployed on **Render**.

### Deployment Platform

- Render (Frontend + Flask Backend)
- IBM Watson Machine Learning (Model Hosting)

### Live Application

[https://Power-system-fault-detection.onrender.com](https://power-system-fault-detection.onrender.com)

---

# 🔗 IBM Watson Machine Learning API

The backend communicates with IBM Cloud using:

- IAM Authentication
- Bearer Token
- REST Prediction API

Request Flow

```
Frontend

↓

Flask Backend

↓

IBM IAM Authentication

↓

Access Token

↓

IBM ML Deployment

↓

Prediction

↓

Frontend
```

---

# 📌 Future Improvements

- Batch Prediction using CSV upload
- Fault Severity Estimation
- Real-time Sensor Integration
- Power Grid Dashboard
- IoT Device Integration
- Explainable AI (XAI)
- Predictive Maintenance Alerts

---

# 👨‍💻 Author

**Bhavya Sharma**

B.Tech Student at Bharati Vidyapeeth's College of Engineering, New Delhi

Machine Learning | Artificial Intelligence

---

# 📜 License

This project is developed for educational and academic purposes.

---

# 🙏 Acknowledgements

- IBM Watson Studio
- IBM Cloud
- IBM Watson Machine Learning
- Kaggle Dataset
- Flask Community
