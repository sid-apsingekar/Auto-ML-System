# AutoML Web Application

A web-based Automated Machine Learning (AutoML) platform that enables users to upload datasets, automatically preprocess data, train multiple machine learning models, compare their performance, and select the best-performing model through an intuitive web interface.

## Overview

This project automates the end-to-end machine learning workflow, reducing the manual effort required to prepare data, train models, and evaluate results.

The application automatically performs:

* Data Cleaning
* Feature Encoding
* Feature Scaling
* Problem Type Detection
* Model Training
* Model Evaluation
* Best Model Selection
* Model Persistence

## Features

### Dataset Upload

* Upload CSV datasets directly through the web interface.

### Automated Data Preprocessing

The system automatically:

* Removes duplicate records
* Handles missing values

  * Numerical features → Median Imputation
  * Categorical features → Mode Imputation

### Feature Engineering

* One-Hot Encoding for categorical variables
* Standard Scaling for numerical features

### Automatic Problem Detection

The application identifies whether the target variable represents:

* Classification
* Regression

### Model Training

#### Classification Models

* Logistic Regression
* Random Forest Classifier

#### Regression Models

* Linear Regression
* Random Forest Regressor

### Model Evaluation & Comparison

#### Classification

* F1 Score

#### Regression

* Root Mean Squared Error (RMSE)

The highest-performing model is automatically selected.

### Model Persistence

* Saves the best model using Joblib for future inference and deployment.

---

## Workflow

```text
Dataset Upload
      │
      ▼
Data Cleaning
      │
      ▼
Feature Engineering
      │
      ▼
Problem Type Detection
      │
      ▼
Model Training
      │
      ▼
Model Evaluation
      │
      ▼
Model Comparison
      │
      ▼
Best Model Selection
      │
      ▼
Model Saving
```

## Project Structure

```text
automl-web-app/
│
├── backend/
│   ├── app.py
│   └── pipeline.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── models/
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Tech Stack

### Backend

* Python
* Flask
* Pandas
* Scikit-Learn

### Frontend

* HTML
* CSS
* JavaScript

### Machine Learning

* Logistic Regression
* Linear Regression
* Random Forest

### Model Persistence

* Joblib

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/automl-web-app.git
cd automl-web-app
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

Start the Flask server:

```bash
python app.py
```

Open the application in your browser and upload a CSV dataset to begin training.

## Example Output

```text
Problem Type : Classification
Best Model   : RandomForestClassifier
Metric       : F1 Score
Score        : 0.95
```

## Future Enhancements

* Cross-Validation Support
* Feature Importance Visualization
* Prediction API Endpoint
* Advanced Data Preprocessing Options
* Docker Containerization
* Cloud Deployment

## License

This project is intended for educational and portfolio purposes.
