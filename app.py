from flask import Flask, render_template, request
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    result = None

    if request.method == "POST":

        # User input
        name = request.form["name"]
        math = int(request.form["math"])
        science = int(request.form["science"])
        english = int(request.form["english"])

        # Load dataset
        df = pd.read_csv("students.csv")

        # Calculate user average
        your_average = np.mean([math, science, english])

        # Calculate class averages
        df["Average"] = df[["Math", "Science", "English"]].mean(axis=1)

        # Add current student
        new_student = pd.DataFrame({
            "Name": [name],
            "Math": [math],
            "Science": [science],
            "English": [english],
            "Average": [your_average]
        })

        combined = pd.concat(
            [df, new_student],
            ignore_index=True
        )

        # Ranking
        combined = combined.sort_values(
            by="Average",
            ascending=False
        )

        combined["Rank"] = range(
            1,
            len(combined) + 1
        )

        rank = combined.loc[
            combined["Name"] == name,
            "Rank"
        ].values[0]

        # Grade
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

        # Graph data
        subjects = ["Math", "Science", "English"]

        your_marks = [
            math,
            science,
            english
        ]

        class_marks = [
            df["Math"].mean(),
            df["Science"].mean(),
            df["English"].mean()
        ]

        plt.figure(figsize=(6,4))

        x = np.arange(len(subjects))

        plt.bar(
            x - 0.2,
            class_marks,
            width=0.4,
            label="Class Average"
        )

        plt.bar(
            x + 0.2,
            your_marks,
            width=0.4,
            label=name
        )

        plt.xticks(x, subjects)

        plt.ylabel("Marks")

        plt.title("Performance Comparison")

        plt.legend()

        plt.savefig("static/chart.png")

        plt.close()
        result = {
             "name": name,
             "average": round(your_average, 2),
             "rank": int(rank),
             "grade": grade,
             "graph": "chart.png"
        }

    return render_template(
        "index.html",
        result=result
    )

if __name__ == "__main__":
    app.run(debug=True)