
import sqlite3

conn = sqlite3.connect("database/academic.db")
cursor = conn.cursor()

# Calculate average marks
cursor.execute("SELECT AVG(marks) FROM students")
average = cursor.fetchone()[0]

# Find the topper
cursor.execute("""
SELECT name, department, marks
FROM students
ORDER BY marks DESC
LIMIT 1
""")

topper = cursor.fetchone()

print("\nACADEMIC PERFORMANCE ANALYSIS")
print("-----------------------------")

print("Average Marks:", round(average, 2))

print("Topper Name:", topper[0])
print("Department:", topper[1])
print("Topper Marks:", topper[2])

conn.close()
