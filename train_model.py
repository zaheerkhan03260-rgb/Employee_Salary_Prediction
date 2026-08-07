import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
import joblib


# Read Dataset
df = pd.read_csv("data/employee_data.csv")

# Understand Dataset
print(df)

print("\nFirst 5 Rows")
print(df.head())

print("\nDataset Information")
print(df.info())

print("\nStatistical Summary")
print(df.describe())

# Features (Input)
X = df[["Age", "Education", "Experience", "Job_Level"]]

# Target (Output)
y = df["Salary"]

print("\nFeatures:")
print(X.head())

print("\nTarget:")
print(y.head())

# Convert Text into Numbers
X = pd.get_dummies(X, columns=["Education", "Job_Level"])

print("\nEncoded Features:")
print(X.head())

# Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTraining Data:", len(X_train))
print("Testing Data:", len(X_test))
 

# Create Model
model = LinearRegression()

# Train Model
model.fit(X_train, y_train)

print("\nModel trained successfully!")

 

# Prediction
predictions = model.predict(X_test)

print("\nPredicted Salaries:")
print(predictions[:5])

print("\nActual Salaries:")
print(y_test.values[:5])

# MAE
mae = mean_absolute_error(y_test, predictions)

print("\nMean Absolute Error:", mae)

# Save Model
joblib.dump(model, "model/model.pkl")

print("\nModel saved successfully!")