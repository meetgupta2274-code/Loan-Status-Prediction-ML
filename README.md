# Loan Status Prediction - Machine Learning

A Machine Learning project that predicts whether a loan application will be approved or rejected based on applicant information such as income, credit history, loan amount, and other financial attributes.

The project uses a **Support Vector Machine (SVM) classifier** trained on a cleaned and preprocessed loan dataset. The trained model is serialized using **Pickle** and deployed through both a **command-line prediction script** and an **interactive Streamlit web application**.

---

# Project Overview

Loan approval prediction is a common problem in the banking and financial industry. Financial institutions analyze applicant information to determine the risk of approving loans.

This project demonstrates an **end-to-end machine learning pipeline**, including:

- Data preprocessing
- Categorical encoding
- Model training
- Model evaluation
- Model serialization
- Deployment with Streamlit

---

# Dataset

The dataset contains applicant financial and demographic information including:

- Gender
- Marital Status
- Dependents
- Education
- Self Employment
- Applicant Income
- Coapplicant Income
- Loan Amount
- Loan Amount Term
- Credit History
- Property Area
- Loan Status (Target Variable)

Target variable:


Loan_Status
0 → Loan Rejected
1 → Loan Approved


---

# Machine Learning Algorithm

This project uses:

**Support Vector Machine (SVM)**

Why SVM?

- Works well for classification tasks
- Effective for medium sized datasets
- Handles high dimensional feature spaces
- Provides strong generalization

Model performance:


Training Accuracy : ~79%
Testing Accuracy : ~83%


---

# Project Structure


Loan-Status-Prediction-ML
│
├── dataset
│ └── loan_data.csv
│
├── models
│ └── loan_model.pkl
│
├── notebook
│ └── Loan_Status_Prediction_ML.ipynb
│
├── src
│ ├── train_model.py
│ ├── predict.py
│ └── app.py
│
├── requirements.txt
├── README.md
└── .gitignore


---

# Installation

Clone the repository


git clone https://github.com/meetgupta2274-code/Loan-Status-Prediction-ML.git

cd Loan-Status-Prediction-ML


Create virtual environment


python -m venv myenv


Activate environment

Windows


myenv\Scripts\activate


Install dependencies


pip install -r requirements.txt


---

# Train the Model

Run the training script:


python src/train_model.py


This will:

- Train the SVM classifier
- Evaluate model performance
- Save the trained model inside:


models/loan_model.pkl


---

# Run Prediction Script

You can test predictions directly using:


python src/predict.py


---

# Run the Streamlit Web Application

Launch the interactive prediction interface:


streamlit run src/app.py


Then open in your browser:


http://localhost:8501


Users can enter applicant information and get a **loan approval prediction instantly**.

---

# Technologies Used

- Python
- Pandas
- NumPy
- Scikit-Learn
- Streamlit
- Pickle

---

# Key Features

- End-to-end ML pipeline
- Data preprocessing and encoding
- Support Vector Machine classifier
- Model serialization with Pickle
- Command-line prediction script
- Interactive Streamlit web interface

---

# Future Improvements

Possible improvements include:

- Hyperparameter tuning
- Feature engineering
- Cross validation
- Model comparison (Random Forest, XGBoost)
- Deployment on cloud platforms

---

# Author

Meet Gupta  
B.Tech Artificial Intelligence & Machine Learning  
Mumbai University