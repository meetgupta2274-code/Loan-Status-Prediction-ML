import numpy as np
import pickle

# Load trained model
model = pickle.load(open("models/loan_model.pkl", "rb"))

# Hardcoded input sample
input_data = (1, 1, 0, 1, 0, 4583, 1508, 128, 360, 1, 2)

input_array = np.asarray(input_data).reshape(1, -1)

prediction = model.predict(input_array)

if prediction[0] == 1:
    print("Prediction: Loan Approved")
else:
    print("Prediction: Loan Not Approved")