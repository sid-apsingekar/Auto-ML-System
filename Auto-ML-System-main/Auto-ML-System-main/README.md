AutoML Web Application

A web-based Automated Machine Learning (AutoML) system that allows users to upload datasets, automatically preprocess the data, train multiple machine learning models, compare their performance, and select the best-performing model.

The system provides a simple web interface where users can upload a dataset, select the target column, and receive the best model along with evaluation metrics.

Project Overview

This project demonstrates a complete machine learning pipeline integrated with a web interface.

The system automatically performs:

Data cleaning

Feature encoding

Feature scaling

Problem type detection (classification or regression)

Model training

Model comparison

Best model selection

Model saving

All processes run automatically after a dataset is uploaded.

Features
Dataset Upload

Users can upload CSV datasets through the web interface.

Automatic Data Cleaning

The system automatically:

Removes duplicate rows

Handles missing values

Numeric → median

Categorical → mode

Automatic Feature Engineering

The pipeline performs:

One-Hot Encoding for categorical variables

Standard Scaling for numeric features

Problem Type Detection

The system detects whether the problem is:

Classification

Regression

based on the target column.

Multiple Model Training

For Classification:

Logistic Regression

Random Forest Classifier

For Regression:

Linear Regression

Random Forest Regressor

Model Comparison

Models are evaluated and compared using appropriate metrics:

Classification:

F1 Score

Regression:

RMSE (Root Mean Squared Error)

The system automatically selects the best-performing model.

Model Persistence

The best model is saved locally using joblib, allowing it to be reused later.

System Architecture

User Workflow

Upload Dataset
      │
      ▼
Data Cleaning
      │
      ▼
Feature Encoding
      │
      ▼
Feature Scaling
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
Best Model Selection
      │
      ▼
Model Saved + Results Displayed
Project Structure
automl-web-app/
│
├── backend/
│   ├── app.py
│   ├── pipeline.py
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
Technologies Used

Backend:

Python

Flask

Scikit-learn

Pandas

Frontend:

HTML

CSS

JavaScript

Machine Learning:

Logistic Regression

Linear Regression

Random Forest

Model Persistence:

Joblib

Installation

Clone the repository:

git clone https://github.com/YOUR_USERNAME/automl-web-app.git
cd automl-web-app

Install dependencies:

pip install -r requirements.txt
Running the Application

Start the Flask server:

python app.py

Open the application in your browser and upload a CSV dataset.

Example Output

After training, the system returns:

Problem Type: Classification
Best Model: RandomForestClassifier
Evaluation Metric: F1 Score
Score: 0.95
Future Improvements

Potential upgrades for this system include:

Cross-validation for more robust evaluation

Feature importance visualization

Model prediction endpoint

Advanced preprocessing options

Docker deployment
