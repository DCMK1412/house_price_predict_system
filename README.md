# House Price Prediction System

A Machine Learning project that predicts house prices using the Ames Housing Dataset. The project covers the complete ML workflow from data exploration and preprocessing to model training, evaluation, and hyperparameter tuning.

## Project Overview

This project aims to estimate house prices based on property characteristics such as living area, overall quality, garage information, construction year, neighborhood, and other housing features.

The project includes:

* Exploratory Data Analysis (EDA)
* Missing Value Handling
* Feature Encoding
* Log Transformation
* Feature Scaling
* Model Training
* Hyperparameter Tuning
* Model Evaluation
* Cross Validation

---

## Dataset

* Dataset: Ames Housing Dataset
* Records: 2,930 houses
* Features: 80+ original features
* Target Variable: `SalePrice`

---

## Data Preprocessing

The following preprocessing steps were applied:

* Missing value handling
* One-Hot Encoding
* Log transformation of `SalePrice`
* Feature scaling for Ridge and Lasso models
* Train/Test split

---

## Models Evaluated

* Linear Regression
* Ridge Regression (L2)
* Lasso Regression (L1)
* Random Forest Regressor
* XGBoost Regressor

---

## Results

| Model                 |    Test R² |
| --------------------- | ---------: |
| Linear Regression     |     0.8483 |
| Ridge Regression      |     0.8734 |
| Lasso Regression      |     0.9112 |
| Random Forest (Tuned) |     0.9190 |
| XGBoost               |     0.9413 |
| XGBoost (Tuned)       | **0.9445** |

---

## Experiments and Observations

Applying StandardScaler before ordinary Linear Regression caused severe numerical instability due to extreme multicollinearity (condition number ≈ 1e27). Ridge Regression successfully mitigated this issue through L2 regularization

---

### Best Model

**XGBoost Regressor (Tuned)**

Performance:

* MAE: 0.0717
* RMSE: 0.1014
* R² Score: 0.9445

---

## Cross Validation

5-Fold Cross Validation Results:

* Mean R²: 0.9039
* Standard Deviation: 0.0131

---

## Feature Importance

Top influential features:

* Overall Quality
* Garage Capacity
* Ground Living Area
* Year Built
* Total Basement Area
* Fireplaces
* Full Bathrooms

---

## Visualizations

### Actual vs Predicted

Shows the relationship between actual and predicted house prices.

### Residual Plot

Used to analyze prediction errors and model behavior.

---

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Scikit-Learn
* XGBoost
* Joblib
* Jupyter Notebook

---

## API Deployment

The trained XGBoost model was deployed using FastAPI.

### Run API
uvicorn app:app --reload

## Example Request
{
  "Overall_Qual": 8,
  "Gr_Liv_Area": 2000,
  "Garage_Cars": 2,
  "Total_Bsmt_SF": 1000,
  "Year_Built": 2015
  ...
}

Response body

{
  "predicted_price": 137019.95
}

---

