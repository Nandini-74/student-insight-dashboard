import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load class data
df = pd.read_csv("students.csv")

# User input
name = input("Enter your name: ")

math = int(input("Enter Math marks: "))
science = int(input("Enter Science marks: "))
english = int(input("Enter English marks: "))

# User average
your_average = np.mean([math, science, english])

# Add class averages
df["Average"] = df[["Math", "Science", "English"]].mean(axis=1)

# Add user temporarily
new_student = pd.DataFrame({
    "Name": [name],
    "Math": [math],
    "Science": [science],
    "English": [english],
    "Average": [your_average]
})

combined = pd.concat([df, new_student], ignore_index=True)

# Ranking
combined = combined.sort_values(by="Average", ascending=False)
combined["Rank"] = range(1, len(combined) + 1)

your_rank = combined.loc[
    combined["Name"] == name,
    "Rank"
].values[0]

print("\n----- REPORT -----")
print("Student:", name)
print("Your Average:", round(your_average, 2))
print("Your Rank:", your_rank, "/", len(combined))
# Strongest subject
subjects = ["Math", "Science", "English"]
your_marks = [math, science, english]

best_subject = subjects[your_marks.index(max(your_marks))]
print("Strongest Subject:", best_subject)

# Class averages
class_math = df["Math"].mean()
class_science = df["Science"].mean()
class_english = df["English"].mean()

class_marks = [class_math, class_science, class_english]

if your_average >= 90:
    grade = "A+"
elif your_average >= 80:
    grade = "A"
elif your_average >= 70:
    grade = "B"
elif your_average >= 60:
    grade = "C"
else:
    grade = "D"

print("Grade:", grade)

if your_average >= 90:
    print("Excellent Performance!")
elif your_average >= 80:
    print("Very Good Performance!")
elif your_average >= 70:
    print("Good Performance!")
else:
    print("Keep Practicing!")
    
# Graph
x = np.arange(len(subjects))

plt.figure(figsize=(8,5))

plt.bar(x - 0.2, class_marks, width=0.4, label="Class Average")
plt.bar(x + 0.2, your_marks, width=0.4, label=name)

plt.xticks(x, subjects)
plt.ylabel("Marks")
plt.title("Student Performance Comparison")
plt.legend()

plt.savefig("chart.png")
plt.show()