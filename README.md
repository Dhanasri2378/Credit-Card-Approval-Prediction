# Credit Card Approval Prediction using Machine Learning

## Project Overview

The Credit Card Approval Prediction project is a Machine Learning application developed to predict whether a customer's credit card application will be approved or rejected based on customer information. The project uses a Random Forest Classifier for prediction and a Flask web application to provide a simple and user-friendly interface for real-time predictions.

---

## Objectives

- Predict credit card approval status using Machine Learning.
- Perform data preprocessing and feature engineering.
- Train a Random Forest Classification model.
- Develop a Flask web application for user interaction.
- Display instant prediction results.

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Flask
- HTML5
- CSS3
- Jupyter Notebook
- Pickle

---

## Machine Learning Algorithm

**Random Forest Classifier**

The Random Forest algorithm is used to classify whether a credit card application is approved or rejected based on customer information.

---

## Project Workflow

1. Data Collection
2. Data Cleaning
3. Exploratory Data Analysis (EDA)
4. Data Preprocessing
5. Feature Encoding
6. Train-Test Split
7. Random Forest Model Training
8. Model Evaluation
9. Save Trained Model
10. Flask Web Application
11. User Prediction

---

## Project Structure

```text
APSHE Project/
│
├── app/
│   ├── app.py
│   ├── templates/
│   │   └── index.html
│   └── static/
│       └── style.css
│
├── models/
│   ├── random_forest_model.pkl
│   ├── feature_name.pkl
│   ├── label_encoders.pkl
│   └── encoded_dataset.csv
│
├── Data/
│   ├── application_record.csv
│   └── credit_record.csv
│
├── notebooks/
│   └── Credit_Card_Approval_Prediction.ipynb
│
├── requirements.txt
└── README.md
```

---

## Features

- Customer information input form
- Random Forest prediction model
- Real-time approval prediction
- User-friendly web interface
- Fast and accurate prediction

---

## Input Features

- Gender
- Annual Income
- Number of Children
- Family Members
- Car Ownership
- Property Ownership
- Income Type
- Education Level
- Family Status
- Housing Type
- Occupation
- Days Birth
- Days Employed
- Months Balance

---

## Output

- ✅ Credit Card Approved
- ❌ Credit Card Rejected

---

## How to Run the Project

### Step 1

Install the required libraries.

```bash
pip install -r requirements.txt
```

### Step 2

Go to the app folder.

```bash
cd app
```

### Step 3

Run the Flask application.

```bash
python app.py
```

### Step 4

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## Future Enhancements

- Improve model accuracy
- Deploy the application on cloud platforms
- Connect to a database
- Add user authentication
- Store prediction history
- Build a responsive dashboard

---

## Author

**Gunupudi Dhanasri**

B.Tech - Computer Science and Engineering (Data Science)

SASI Institute of Technology & Engineering

---

## License

This project is developed for academic and educational purposes.