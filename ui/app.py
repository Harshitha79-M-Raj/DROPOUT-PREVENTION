import tkinter as tk
from tkinter import messagebox
import sys
import os
import matplotlib.pyplot as plt

# FIX PATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.predict import predict_student
from utils.recommendation import get_recommendation
from utils.explain import get_explanation

# ----------- SIMULATION -----------
def simulate_improvement(values):
    original_score = predict_student(values)
    improved = values.copy()
    improved[1] = min(100, values[1] + 20)
    new_score = predict_student(improved)

    if new_score > original_score:
        return f"If attendance increases to {improved[1]}%, score may improve to {new_score:.2f}"
    return "No significant improvement detected"


# ----------- FEATURE IMPACT -----------
def get_feature_impact(study, attendance, sleep):
    impact = []

    if attendance < 70:
        impact.append("Attendance has strong negative impact")
    if study < 5:
        impact.append("Low study hours reduce performance")
    if sleep < 6:
        impact.append("Poor sleep affects concentration")

    if not impact:
        impact.append("All factors are balanced")

    return "\n".join(impact)


# ----------- GRAPH -----------
def show_graph(study, attendance, sleep):
    labels = ["Study", "Attendance", "Sleep"]
    values = [study, attendance, sleep]

    plt.figure()
    plt.bar(labels, values)
    plt.title("Student Performance Factors")
    plt.show()


# ----------- RISK METER -----------
def update_meter(score):
    meter_canvas.delete("all")

    meter_canvas.create_rectangle(10, 30, 290, 60, fill="#ddd")

    width = (score / 100) * 280

    if score >= 65:
        color = "#2ecc71"
    elif score >= 60:
        color = "#f39c12"
    else:
        color = "#e74c3c"

    meter_canvas.create_rectangle(10, 30, 10 + width, 60, fill=color)

    x = 10 + width
    meter_canvas.create_line(x, 20, x, 70, width=3)

    meter_canvas.create_text(10, 80, text="Low", anchor="w")
    meter_canvas.create_text(150, 80, text="Moderate")
    meter_canvas.create_text(290, 80, text="High", anchor="e")


# ---------------- PREDICT ----------------
def predict():
    try:
        values = []

        for field in inputs:
            val = field.get().strip()

            if val == "":
                messagebox.showerror("Error", "All fields required!")
                return

            values.append(float(val))

        study_hours, attendance_val, previous, sleep_hours, tutoring_sessions = values

        predicted_score = predict_student(values)

        simulation = simulate_improvement(values)
        impact = get_feature_impact(study_hours, attendance_val, sleep_hours)

        recommendation = get_recommendation(
            predicted_score, attendance_val, study_hours, sleep_hours, tutoring_sessions
        )

        explanation = get_explanation(
            predicted_score, attendance_val, study_hours, sleep_hours, tutoring_sessions
        )

        if predicted_score >= 65:
            risk, color, icon = "Low Risk", "#2ecc71", "🟢"
        elif predicted_score >= 60:
            risk, color, icon = "Moderate Risk", "#f39c12", "🟡"
        else:
            risk, color, icon = "High Risk", "#e74c3c", "🔴"

        result_card.config(bg=color)

        result_label.config(
            bg=color,
            text=f"{icon} {risk}\nScore: {predicted_score:.2f}"
        )

        explanation_label.config(text=f"{explanation}\n\nImpact:\n{impact}")
        recommendation_label.config(text=f"{recommendation}\n\nSimulation:\n{simulation}")

        update_meter(predicted_score)

    except Exception as e:
        print("ERROR:", e)
        messagebox.showerror("Error", "Something went wrong!")


# ---------------- LIVE SLIDER ----------------
def live_predict(event=None):
    try:
        values = [
            study_scale.get(),
            attendance_scale.get(),
            previous_scale.get(),
            sleep_scale.get(),
            tutoring_scale.get()
        ]

        predicted_score = predict_student(values)

        if predicted_score >= 65:
            risk, color, icon = "Low Risk", "#2ecc71", "🟢"
        elif predicted_score >= 60:
            risk, color, icon = "Moderate Risk", "#f39c12", "🟡"
        else:
            risk, color, icon = "High Risk", "#e74c3c", "🔴"

        result_card.config(bg=color)

        result_label.config(
            bg=color,
            text=f"{icon} {risk}\nScore: {predicted_score:.2f}"
        )

        update_meter(predicted_score)

    except:
        pass


# ---------------- RESET ----------------
def reset():
    for field in inputs:
        field.delete(0, tk.END)

    result_card.config(bg="white")
    result_label.config(text="", bg="white")
    explanation_label.config(text="")
    recommendation_label.config(text="")
    meter_canvas.delete("all")


# ---------------- UI ----------------
root = tk.Tk()
root.title("Student Risk Dashboard")
root.geometry("1100x650")
root.configure(bg="#f4f6f9")

# LEFT PANEL
left = tk.Frame(root, bg="#34495e", width=280)
left.pack(side="left", fill="y")

def create_input(label):
    tk.Label(left, text=label, bg="#34495e", fg="white").pack(anchor="w", padx=20)
    entry = tk.Entry(left)
    entry.pack(padx=20, pady=5, fill="x")
    return entry

study = create_input("Study Hours")
attendance = create_input("Attendance (%)")
previous = create_input("Previous Scores")
sleep = create_input("Sleep Hours")
tutoring = create_input("Tutoring Sessions")

inputs = [study, attendance, previous, sleep, tutoring]

tk.Button(left, text="Predict", command=predict).pack(pady=10)
tk.Button(left, text="Reset", command=reset).pack(pady=5)

# RIGHT PANEL
right = tk.Frame(root, bg="#f4f6f9")
right.pack(side="right", expand=True, fill="both")

# RESULT
result_card = tk.Frame(right, bg="white")
result_card.pack(pady=20)

result_label = tk.Label(result_card, text="Result", font=("Arial", 18))
result_label.pack()

# METER
meter_canvas = tk.Canvas(right, width=300, height=100, bg="#f4f6f9", highlightthickness=0)
meter_canvas.pack()

# EXPLANATION
explanation_label = tk.Label(right, text="", bg="#f4f6f9")
explanation_label.pack()

# RECOMMENDATION
recommendation_label = tk.Label(right, text="", bg="#f4f6f9")
recommendation_label.pack()

root.mainloop()