# 💼 Employee Salary Prediction

A beginner-friendly Machine Learning project that predicts an employee's estimated salary based on their age, education, years of experience, and job level.

## 📌 Project Overview

This project uses Machine Learning to estimate an employee's salary from basic professional and educational information.

The project includes a Python Machine Learning model and a simple Streamlit web application where users can enter employee details and get an estimated salary.

## 🚀 Features

- 💰 Employee salary prediction
- 📊 Linear Regression model
- 🔢 One-Hot Encoding for categorical data
- 🧪 Training and testing dataset
- 📈 Model evaluation using Mean Absolute Error (MAE)
- 🌐 Simple Streamlit web application
- 💾 Saved Machine Learning model using Joblib

## 📊 Input Features

The model uses four input features:

- **Age** — Employee's age
- **Education** — Education level
- **Experience** — Years of professional experience
- **Job Level** — Entry, Mid, or Senior

## 🎯 Target

The target variable is:

- **Salary** — Estimated employee salary

## 🤖 Machine Learning Process

The project follows these steps:

1. Load the employee dataset
2. Understand and explore the data
3. Separate features and target
4. Convert categorical data using One-Hot Encoding
5. Split the dataset into training and testing data
6. Train a Linear Regression model
7. Make salary predictions
8. Evaluate the model using MAE
9. Save the trained model
10. Use the model in a Streamlit application

## 📈 Model Evaluation

The model is evaluated using **Mean Absolute Error (MAE)**.

MAE measures the average difference between the actual salary and the predicted salary.

A lower MAE means the predictions are closer to the actual salary values.

## 🛠️ Technologies Used

- Python
- Pandas
- Scikit-learn
- Streamlit
- Joblib

## 📂 Project Structure

```text
04_Employee_Salary_Prediction
│
├── data
│   └── employee_data.csv
│
├── models
│   └── model.pkl
│
├── app.py
├── train_model.py
├── README.md
├── requirements.txt
└── .gitignore
🌐 Application

The Streamlit application allows users to enter:

Age
Education
Years of Experience
Job Level

After clicking the Predict Salary button, the trained Machine Learning model generates an estimated salary.

Example
Age: 28
Education: Masters
Experience: 5 Years
Job Level: Mid

Estimated Salary: Rs. 90,000+

The exact prediction depends on the trained model and input values.

▶️ How to Run
Step 1: Install Required Libraries
pip install -r requirements.txt
Step 2: Run the Application
streamlit run app.py

The application will open in your browser.

📚 What I Learned

Through this project, I learned:

How to work with categorical data
One-Hot Encoding
Train/Test Split
Linear Regression
Model Prediction
Mean Absolute Error
Saving and loading ML models
Building a basic Streamlit application

👨‍💻 Author

Zaheer Khan

GitHub: https://github.com/zaheerkhan03260-rgb

⭐ Project Status

Completed

This project is part of my Machine Learning learning journey, where I am building projects step-by-step from beginner to advanced level.