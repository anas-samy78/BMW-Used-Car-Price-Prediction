# 🚗 BMW Used Car Price Prediction

## 📌 Project Overview
This project focuses on predicting the prices of used BMW cars using Machine Learning techniques.

The project covers the complete Machine Learning workflow, including data preprocessing, feature engineering, exploratory data analysis (EDA), model training, evaluation, and deployment.

The objective is to build an accurate price prediction model that helps estimate the market value of BMW vehicles based on their specifications.

---

## 🎯 Project Objectives
- Predict used BMW car prices accurately.
- Identify the most important features affecting car prices.
- Compare multiple Machine Learning algorithms.
- Select the best-performing model based on evaluation metrics.
- Deploy the trained model through an interactive web application.

---

## 📊 Dataset
The dataset contains detailed information about used BMW cars, including:

- Model
- Year
- Transmission
- Fuel Type
- Mileage
- Tax
- MPG
- Engine Size
- Price

The dataset was cleaned, encoded, and prepared before training.

---

## ⚙️ Machine Learning Workflow

1. Data Cleaning
2. Exploratory Data Analysis (EDA)
3. Feature Engineering
4. Feature Encoding
5. Train/Test Split
6. Model Training
7. Model Evaluation
8. Model Selection
9. Model Saving
10. Web Application Deployment

---

## 🤖 Machine Learning Models
Several regression models were trained and compared, including:

- Linear Regression
- Random Forest Regressor
- Gradient Boosting Regressor
- XGBoost Regressor

After evaluation, **XGBoost Regressor** achieved the best overall performance.

---

## 📈 Model Performance (Best Model)

**Model:** XGBoost Regressor

- **Train R²:** 0.9855
- **Test R²:** 0.9512
- **MAE:** 1581.32
- **MSE:** 5,926,315
- **Median Absolute Error:** 1065.66

The model demonstrates excellent generalization with high prediction accuracy on unseen data.

---

## 🔑 Feature Engineering

Additional features were created to improve model performance:

- Car Age
- Price per Mile
- Tax per MPG

These engineered features significantly improved prediction accuracy.

---

## 💻 Web Application

The trained model was deployed using **Streamlit**, allowing users to:

- Select BMW specifications
- Enter vehicle information
- Predict the estimated market price instantly

---

## 🛠️ Technologies Used

### Programming
- Python

### Data Processing
- Pandas
- NumPy

### Visualization
- Matplotlib
- Seaborn

### Machine Learning
- Scikit-learn
- XGBoost

### Deployment
- Streamlit

### Environment
- Jupyter Notebook
- VS Code

---

## 📂 Project Structure

```
BMW Used Car Price Prediction/
│
├── Data/
├── Notebook/
├── Models/
├── Streamlit App/
├── Images/
├── requirements.txt
├── README.md
└── BMW_Used_Car_Price_Prediction.pkl
```

---

## 🚀 Future Improvements

- Hyperparameter Optimization
- Cross Validation
- SHAP Feature Importance
- Real-time Data Collection
- Support for Additional Car Brands

---

## 👨‍💻 Author

Developed as part of my Machine Learning Portfolio to demonstrate an end-to-end regression project, from data preprocessing to deployment.
