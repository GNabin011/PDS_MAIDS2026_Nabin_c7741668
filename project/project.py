import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score
)

import warnings
warnings.filterwarnings('ignore')

df = pd.read_csv('Financial_Transactions.csv')

# Display first five records
print(df.head())

# Dataset information
print(df.info())

# Dataset dimensions
print("Dataset shape:", df.shape)

# Check missing values
print(df.isnull().sum())

# Transaction types
print(df['type'].value_counts())

# Fraudulent and legitimate transactions
print(df['isFraud'].value_counts())

# Statistical information
print(df.describe())

plt.figure(figsize=(8,5))

sns.countplot(data=df, x='type')

plt.title('Distribution of Transaction Types')
plt.xlabel('Transaction Type')
plt.ylabel('Number of Transactions')

plt.show()

plt.figure(figsize=(7,5))

sns.countplot(data=df, x='isFraud')

plt.title('Fraudulent vs Legitimate Transactions')
plt.xlabel('Transaction (0 = Legitimate, 1 = Fraud)')
plt.ylabel('Count')

plt.show()

# Remove unnecessary columns
df = df.drop(['nameOrig', 'nameDest'], axis=1)

# Convert transaction type into numerical columns
df = pd.get_dummies(
    df,
    columns=df.select_dtypes(include=['object', 'string']).columns,
    drop_first=True,
    dtype=int
)

# Check dataset
print(df.head())

X = df.drop(['isFraud'], axis=1)

y = df['isFraud']

print("Input features:", X.shape)
print("Target variable:", y.shape)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training data:", X_train.shape)
print("Testing data:", X_test.shape)

model = RandomForestClassifier(
    n_estimators=100,
    max_depth=15,
    random_state=42,
    class_weight='balanced_subsample',
    n_jobs=-1
)

# Train the model
model.fit(X_train, y_train)

print("Model training completed!")

y_pred = model.predict(X_test)

print("Predicted results:")
print(y_pred[:20])


print("Accuracy:",
      accuracy_score(y_test, y_pred))

print("Precision:",
      precision_score(y_test, y_pred, zero_division=0))

print("Recall:",
      recall_score(y_test, y_pred, zero_division=0))

print("F1 Score:",
      f1_score(y_test, y_pred, zero_division=0))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

cm = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(7,5))

sns.heatmap(
    cm,
    annot=True,
    fmt='d',
    cmap='Blues',
    xticklabels=['Legitimate', 'Fraud'],
    yticklabels=['Legitimate', 'Fraud']
)

plt.title('Fraud Detection Confusion Matrix')
plt.xlabel('Predicted')
plt.ylabel('Actual')

plt.show()

importance = pd.DataFrame({
    'Feature': X.columns,
    'Importance': model.feature_importances_
})

importance = importance.sort_values(
    by='Importance',
    ascending=False
)

plt.figure(figsize=(10,6))

sns.barplot(
    data=importance.head(10),
    x='Importance',
    y='Feature'
)

plt.title('Top 10 Important Features for Fraud Detection')

plt.show()

print(importance.head(10))

# Select one transaction from test data
sample = X_test.iloc[[0]]

prediction = model.predict(sample)

if prediction[0] == 1:
    print("WARNING: Fraudulent transaction detected!")
else:
    print("Transaction is legitimate.")

import pickle

with open('fraud_detection_model.pkl', 'wb') as file:
    pickle.dump(model, file)

print("Model saved successfully!")