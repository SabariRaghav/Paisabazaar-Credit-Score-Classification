# Paisabazaar Credit Score Classification Using Machine Learning

## 1. Project Overview

This project focuses on analyzing customer financial information and developing a Machine Learning classification model to predict customer credit scores.

The objective is to classify customers into three credit score categories:

- Good
- Standard
- Poor

The project uses exploratory data analysis, feature engineering, data preprocessing and multiple Machine Learning algorithms to identify the best-performing classification model.

## 2. Business Objective

The main objective is to understand the financial factors associated with customer credit scores and build a predictive model that can classify customers based on their financial information.

This project demonstrates how Machine Learning can support credit risk assessment and data-driven financial analysis.

## 3. Dataset Description

- Total Records: 100,000
- Total Original Columns: 28
- Unique Customers: 12,500
- Target Variable: `Credit_Score`
- Problem Type: Multiclass Classification

### Target Classes

- Good
- Standard
- Poor

## 4. Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- LightGBM
- SHAP
- Joblib
- Jupyter Notebook

## 5. Project Workflow

### Phase 1: Project Understanding
- Understanding the business problem.
- Defining project objectives.
- Understanding dataset structure.

### Phase 2: Data Exploration
- Dataset dimensions and data types.
- Statistical summaries.
- Unique values and categorical distributions.

### Phase 3: Data Cleaning
- Missing-value analysis.
- Duplicate detection.
- Categorical data cleaning.
- Outlier analysis.

### Phase 4: Exploratory Data Analysis
- Univariate analysis.
- Bivariate analysis.
- Correlation analysis.
- Identifying financial patterns and insights.

### Phase 5: Feature Engineering
- Extracting individual loan categories.
- Creating additional features.
- Encoding categorical variables.
- Preparing model input features.

### Phase 6: Model Development
The following Machine Learning algorithms were trained and evaluated:

- Logistic Regression
- Decision Tree
- Random Forest
- LightGBM

A customer-wise train-test split was used to prevent records belonging to the same customer from appearing in both training and testing datasets.

### Phase 7: Model Evaluation
Models were evaluated using:

- Accuracy
- Precision
- Recall
- Macro F1-score
- Confusion Matrix
- Classification Report

### Phase 8: Model Explainability
- Feature Importance Analysis.
- SHAP Summary Analysis.
- Understanding the contribution of features to model predictions.

### Phase 9: Model Saving
The final trained LightGBM model was saved using Joblib for future loading and reuse.

## 6. Model Performance Comparison

The following results were obtained on the test dataset:

| Model | Accuracy | Precision | Recall | Macro F1 |
|---|---:|---:|---:|---:|
| LightGBM | 0.6888 | 0.6705 | 0.7244 | 0.6822 |
| Random Forest | 0.6828 | 0.6686 | 0.7257 | 0.6773 |
| Logistic Regression | 0.6647 | 0.6469 | 0.6993 | 0.6569 |
| Decision Tree | 0.6493 | 0.6303 | 0.6723 | 0.6391 |

### Best Performing Model

LightGBM was selected as the final model because it achieved the highest accuracy, precision and Macro F1-score among the four evaluated algorithms.

Random Forest achieved slightly higher recall.

## 7. Model Explainability

Feature importance and SHAP analysis were used to understand which financial attributes influenced the model's predictions.

These techniques help interpret model behaviour but do not establish causal relationships between financial attributes and credit scores.

## 8. Project Folder Structure

```text
Paisabazaar_Project/
│
├── data/
├── docs/
├── models/
│   └── credit_score_lightgbm.pkl
├── notebooks/
│   └── 01_data_understanding.ipynb
├── reports/
│   ├── figures/
│   ├── Paisabazaar_Credit_Score_Report.pdf
│   └── Paisabazaar_Credit_Score_Presentation.pptx
├── src/
│   └── test_saved_model.py
├── README.md
├── requirements.txt
└── .gitignore
```

## 9. Installation and Execution

### Step 1: Clone the repository

```bash
git clone <your-github-repository-url>
```

### Step 2: Navigate to the project directory

```bash
cd Paisabazaar_Project
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the virtual environment

Windows PowerShell:

```bash
.venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Open Jupyter Notebook

```bash
jupyter notebook
```

Open the notebook inside the `notebooks` folder and execute the cells in order.

### Step 7: Verify the saved model

```bash
python src/test_saved_model.py
```

Note: The saved model expects input data that has already undergone the same feature engineering and preprocessing used during model training.

## 10. Final Conclusion

This project demonstrates the application of Machine Learning techniques to multiclass credit score classification.

After comparing four Machine Learning algorithms, LightGBM achieved the best overall performance based on accuracy, precision and Macro F1-score.

The project also uses feature importance and SHAP analysis to improve model interpretability.

Future improvements may include hyperparameter tuning, additional feature engineering and deployment through a user-friendly application.

---

**Project:** Paisabazaar Credit Score Classification Using Machine Learning

**Domain:** Data Science and Machine Learning

**Problem Type:** Multiclass Classification