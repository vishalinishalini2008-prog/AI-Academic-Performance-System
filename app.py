from flask import Flask, request, render_template_string
import joblib
import numpy as np
import sqlite3
from pathlib import Path

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
model = joblib.load(BASE_DIR / "models" / "academic_model.pkl")
DB_PATH = BASE_DIR / "database" / "academic.db"


# ---------- Database ----------
def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            attendance REAL,
            assignment_marks REAL,
            internal_marks REAL,
            study_hours REAL,
            predicted_marks REAL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()


init_db()


# ---------- Design (CSS) ----------
STYLE = """
<style>
    body { font-family: Arial, sans-serif; background: #eef2f7; margin: 0; padding: 30px; }
    .card { max-width: 480px; margin: auto; background: white; padding: 30px;
            border-radius: 12px; box-shadow: 0 4px 15px rgba(0,0,0,0.1); }
    h1 { text-align: center; color: #2c3e50; font-size: 24px; }
    label { display: block; margin-top: 14px; font-weight: bold; color: #34495e; }
    input { width: 100%; padding: 10px; margin-top: 5px; border: 1px solid #ccc;
            border-radius: 6px; box-sizing: border-box; }
    button { width: 100%; margin-top: 22px; padding: 12px; background: #3b82f6;
             color: white; border: none; border-radius: 6px; font-size: 16px; cursor: pointer; }
    button:hover { background: #2563eb; }
    .result { margin-top: 22px; padding: 15px; background: #e8f8f0; border-radius: 8px;
              text-align: center; font-size: 20px; color: #1e8449; font-weight: bold; }
    .error { margin-top: 15px; color: #c0392b; text-align: center; }
    a { display: block; text-align: center; margin-top: 18px; color: #3b82f6; text-decoration: none; }
    table { width: 100%; border-collapse: collapse; margin-top: 15px; font-size: 14px; }
    th, td { padding: 8px; border-bottom: 1px solid #ddd; text-align: center; }
    th { background: #3b82f6; color: white; }
</style>
"""

HOME_HTML = STYLE + """
<div class="card">
    <h1>AI Academic Performance System</h1>
    <form method="POST">
        <label>Student Name</label>
        <input type="text" name="name" required>

        <label>Attendance (%)</label>
        <input type="number" step="any" name="attendance" min="0" max="100" required>

        <label>Assignment Marks</label>
        <input type="number" step="any" name="assignment_marks" min="0" required>

        <label>Internal Marks</label>
        <input type="number" step="any" name="internal_marks" min="0" required>

        <label>Study Hours</label>
        <input type="number" step="any" name="study_hours" min="0" required>

        <button type="submit">Predict Performance</button>
    </form>

    {% if error %}
    <div class="error">{{ error }}</div>
    {% endif %}

    {% if result is not none %}
    <div class="result">{{ name }} - Predicted Marks: {{ result }}</div>
    {% endif %}

    <a href="/history">View Prediction History</a>
</div>
"""

HISTORY_HTML = STYLE + """
<div class="card" style="max-width: 900px;">
    <h1>Prediction History</h1>
    <table>
        <tr>
            <th>Name</th><th>Attendance</th><th>Assignment</th>
            <th>Internal</th><th>Study Hrs</th><th>Predicted</th><th>Date</th>
        </tr>
        {% for r in rows %}
        <tr>
            <td>{{ r[0] }}</td><td>{{ r[1] }}</td><td>{{ r[2] }}</td>
            <td>{{ r[3] }}</td><td>{{ r[4] }}</td><td>{{ r[5] }}</td><td>{{ r[6] }}</td>
        </tr>
        {% endfor %}
    </table>
    <a href="/">Back to Home</a>
</div>
"""


# ---------- Routes ----------
@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    name = ""
    error = None

    if request.method == "POST":
        try:
            name = request.form["name"].strip().title()
            attendance = float(request.form["attendance"])
            assignment = float(request.form["assignment_marks"])
            internal = float(request.form["internal_marks"])
            hours = float(request.form["study_hours"])

            data = np.array([[attendance, assignment, internal, hours]])
            prediction = model.predict(data)
            result = round(float(prediction[0]), 2)

            conn = sqlite3.connect(DB_PATH)
            conn.execute(
                "INSERT INTO predictions (name, attendance, assignment_marks, "
                "internal_marks, study_hours, predicted_marks) VALUES (?,?,?,?,?,?)",
                (name, attendance, assignment, internal, hours, result),
            )
            conn.commit()
            conn.close()
        except ValueError:
            error = "Please enter valid numbers."

    return render_template_string(HOME_HTML, result=result, name=name, error=error)


@app.route("/history")
def history():
    conn = sqlite3.connect(DB_PATH)
    rows = conn.execute(
        "SELECT name, attendance, assignment_marks, internal_marks, "
        "study_hours, predicted_marks, created_at FROM predictions ORDER BY id DESC"
    ).fetchall()
    conn.close()
    return render_template_string(HISTORY_HTML, rows=rows)


if __name__ == "__main__":
    app.run(debug=True)