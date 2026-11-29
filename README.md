
# AI Academic Performance System

A Flask web app that predicts a student's marks using a Machine Learning model.

## Features
- Predicts marks from attendance, assignment marks, internal marks and study hours
- Linear Regression model trained with scikit-learn
- Saves every prediction in a SQLite database
- Prediction history page

## Tech Stack
Python, Flask, scikit-learn, pandas, NumPy, SQLite, HTML/CSS

## How to Run
1. Create and activate a virtual environment
2. Install requirements: `pip install -r requirements.txt`
3. Train the model: `python models/train_model.py`
4. Start the app: `python app.py`
5. Open http://127.0.0.1:5000

## Author
Vishalini