import pickle
import numpy as np
import os

# ---------------- LOAD MODEL ----------------
model_path = os.path.join(
    os.path.dirname(__file__),
    "..",
    "models",
    "trained_model.pkl"
)

model_path = os.path.abspath(model_path)

with open(model_path, "rb") as f:
    model = pickle.load(f)

print("MODEL TYPE:", type(model))   # DEBUG

# ---------------- PREDICT FUNCTION ----------------
def predict_student(values):
    data = np.array(values).reshape(1, -1)
    prediction = model.predict(data)[0]
    return prediction