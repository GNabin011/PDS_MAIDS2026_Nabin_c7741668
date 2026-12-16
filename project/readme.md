# Mobile Money Fraud Detection Using Machine Learning

**Author:** Nabin Gautam

## 1. Project Overview

The **Mobile Money Fraud Detection System** is a machine learning project designed to identify fraudulent and genuine financial transactions. The system uses a **Random Forest Classifier** to analyse transaction data and predict whether a transaction is legitimate or potentially fraudulent.

With the increasing use of digital financial services, fraudulent transactions have become a major concern for financial institutions and customers. This project aims to support fraud detection by identifying suspicious transaction patterns and helping reduce potential financial losses.

## 2. Project Objectives

The main objectives of this project are:

- Analyse financial transaction data to identify fraud patterns.
- Develop a machine learning model to classify genuine and fraudulent transactions.
- Apply data preprocessing and feature engineering techniques.
- Evaluate model performance using appropriate classification metrics.
- Build an interactive interface using Gradio to demonstrate fraud predictions.

## 3. Dataset Description

The project uses the `Financial_Transactions.csv` dataset.

**Dataset Information:**

- Total records: 24,192
- Total columns: 11
- Genuine transactions: 15,979
- Fraudulent transactions: 8,213
- Target variable: `isFraud`

The dataset contains different types of financial transactions:

- CASH-IN
- CASH-OUT
- DEBIT
- PAYMENT
- TRANSFER

The target variable is defined as:

| Value | Description |
|---|---|
| 0 | Genuine transaction |
| 1 | Fraudulent transaction |

## 4. Technologies and Libraries

The project uses the following technologies and Python libraries:

- **Python 3** – Main programming language.
- **NumPy** – Numerical operations and data processing.
- **Pandas** – Dataset loading and manipulation.
- **Matplotlib** – Data visualisation.
- **Seaborn** – Statistical data visualisation.
- **Scikit-learn** – Machine learning model development and evaluation.
- **Pickle** – Saving and loading the trained model.
- **Gradio** – Developing an interactive user interface.

## 5. Project Methodology

The project follows these steps:

### Step 1: Data Loading

The financial transaction dataset is loaded using Pandas. The dataset is inspected to understand its structure, columns, data types, and overall characteristics.

### Step 2: Exploratory Data Analysis (EDA)

Exploratory Data Analysis is performed to understand the dataset and identify patterns.

The analysis includes:

- Checking the number of records and columns.
- Identifying missing values.
- Examining data types.
- Analysing genuine and fraudulent transaction distributions.
- Exploring transaction types and amounts.

### Step 3: Data Preprocessing

The dataset is prepared for machine learning by applying preprocessing techniques:

- Handling missing values where necessary.
- Encoding categorical variables.
- Converting transaction types into numerical features using one-hot encoding.
- Removing unnecessary columns.
- Creating an `Amount Category` feature to group transaction amounts.

### Step 4: Feature Selection

The model uses transaction-related features to identify suspicious activities.

Selected features include:

- `step`
- `type`
- `amount`
- `Amount Category`

The target variable is `isFraud`.

### Step 5: Train-Test Split

The dataset is divided into two subsets:

- **80% Training Data** – Used to train the machine learning model.
- **20% Testing Data** – Used to evaluate the model's performance.

Stratified splitting is applied to maintain the proportion of genuine and fraudulent transactions in both datasets.

### Step 6: Model Development

A **Random Forest Classifier** is used to predict fraudulent transactions.

Model configuration:

- Algorithm: Random Forest Classifier
- Number of estimators: 200
- Class weight: Balanced
- Random state: Fixed for reproducibility

The model uses multiple decision trees and combines their predictions to produce the final classification.

### Step 7: Model Evaluation

The trained model is evaluated using the following performance metrics:

- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC
- PR-AUC

Recall is particularly important in fraud detection because failing to identify fraudulent transactions can result in financial losses.

## 6. Data Visualisation

The project includes several visualisations to understand the model and dataset:

1. **Fraud vs Genuine Distribution** – Displays the distribution of fraudulent and genuine transactions.
2. **Confusion Matrix** – Shows correct and incorrect model predictions.
3. **ROC Curve** – Evaluates the model's ability to distinguish between genuine and fraudulent transactions.
4. **Precision-Recall Curve** – Examines the relationship between precision and recall.
5. **Feature Importance** – Identifies which features contribute most to fraud predictions.

## 7. Installation and Setup

### Prerequisites

Make sure Python 3 is installed on your computer.

### Step 1: Clone the Repository

```bash
git clone https://github.com/bibekpandey3334/PDS_MAIDS2026_Bibek_c7719064.git
```

### Step 2: Navigate to the Project Folder

```bash
cd PDS_MAIDS2026_Bibek_c7719064
```

### Step 3: Install Required Libraries

```bash
pip install numpy pandas matplotlib seaborn scikit-learn gradio
```

### Step 4: Run the Project

Open the project in VS Code or Jupyter Notebook and execute the Python files or notebook in the correct order.

## 8. Expected Outcomes

The expected outcome is a machine learning system capable of classifying financial transactions into two categories:

- **Genuine:** The transaction is predicted to be legitimate.
- **Fraudulent:** The transaction is predicted to be suspicious.

The project demonstrates how machine learning can support financial fraud detection by analysing transaction patterns and identifying potentially fraudulent activities.

## 9. Future Improvements

Possible improvements include:

- Experimenting with other machine learning algorithms such as Logistic Regression, Decision Tree, and XGBoost.
- Applying advanced feature engineering techniques.
- Improving fraud detection recall while maintaining good precision.
- Testing the model with larger and more diverse datasets.
- Enhancing the Gradio interface for better user interaction.
- Exploring real-time transaction monitoring.


*This project was developed for academic and learning purposes to demonstrate the application of machine learning techniques in financial fraud detection.*