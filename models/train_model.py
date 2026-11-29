
import pandas as pd
import joblib
from pathlib import Path
from sklearn.linear_model import LinearRegression
# Project folder path
BASE_DIR = Path(__file__).resolve().parent.parent

# Load student dataset
data = pd.read_csv(BASE_DIR / "dataset" / "students.csv")

# Select input features
X = data[[
    "attendance",
    "assignment_marks",
    "internal_marks",
    "study_hours"
]]

# Target variable
y = data["marks"]

# Create Machine Learning model
model = LinearRegression()

# Train the model
model.fit(X, y)

# Save the trained model
joblib.dump(model, BASE_DIR / "models" / "academic_model.pkl")

print("Machine Learning Model Trained Successfully!")
print("Model saved successfully!")
