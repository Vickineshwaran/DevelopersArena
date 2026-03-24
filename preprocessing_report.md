# Customer Churn Prediction - Preprocessing Report

## 📌 Overview
This project focuses on preprocessing customer data to prepare it for machine learning modeling.

---

## ⚙️ Steps Performed

### 1. Data Cleaning
- Removed unnecessary column: CustomerID

### 2. Encoding
- Label Encoding applied to Churn
- Boolean features converted to integers

### 3. Feature Scaling
- StandardScaler used for MonthlyCharges and Tenure
- MinMaxScaler applied to TotalCharges

### 4. Outlier Handling
- IQR method used to remove outliers

---

## 📊 Summary
- Dataset cleaned and transformed
- Ready for model training