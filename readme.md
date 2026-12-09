# AI & Data Science Lab Portfolio

## Author

Nabin Gautam
MSc Artificial Intelligence & Data Science

## Repository Overview

This repository contains weekly laboratory exercises, tutorials, case studies, and machine learning projects completed during my MSc Artificial Intelligence & Data Science programme.

The portfolio demonstrates practical experience in:

- Python Programming
- Data Exploration and Analysis
- Statistical Computing
- Data Cleaning and Preprocessing
- Data Visualisation
- Machine Learning
- Model Evaluation
- Model Persistence
- Neural Networks
- AI Application Development

## Technologies and Libraries

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- SciPy
- Scikit-Learn
- Pickle
- Gradio

## Repository Structure

```text
Week01 - Python Fundamentals and Data Exploration
Week02 - NumPy and Numerical Computing
Week03 - Pandas Data Analysis and Titanic Case Study
Week04 - Statistics, Correlation and Distributions
Week06 - File Handling and Automation
Week07 - Data Cleaning and Data Visualisation
Week08 - Machine Learning with Linear Regression
Week09 - Model Persistence using Pickle
Week10 - Neural Networks and Gradio Applications
```

## Week 1.1 – Python Fundamentals and Code Quality

Topics covered:

- Variables and Data Types
- Conditional Statements
- Loops
- Functions
- String Formatting
- Code Quality Improvement


Code Review Exercise:

```python
def calc(a, b):
    x = 0

    for i in a:
        if i > 10:
            x += i
        else:
            x -= 1

    if b:
        print("Result is:", x)

    return x
```

Learning Outcomes:

- Understanding Python syntax
- Writing readable code
- Function design and debugging

## Week 1.2 – Data Reading and Exploration

Dataset: Iris Dataset

```python
import seaborn as sns
iris = sns.load_dataset('iris')
```

Key Operations:

```python
print(iris.shape)
print(iris.head())
print(iris.info())
```

Filtering Example:

```python
iris[iris['species'] == 'setosa']
```

Skills Developed:

- Dataset exploration
- Data filtering
- Indexing and selection
- Missing value inspection

## Week 2 – NumPy Fundamentals

NumPy was used for numerical computing, matrix operations and data transformations.

Array Creation:

```python
import numpy as np

a = np.array([2, 3, 4])
```

Matrix Multiplication:

```python
A @ B
```

Statistical Functions:

```python
b.sum(axis=0)
b.min(axis=1)
b.cumsum(axis=1)
```

Learning Outcomes:

- Array manipulation
- Matrix algebra
- Vectorised computation
- Numerical analysis

## Week 3 – Pandas Data Analysis

Dataset: Tips Dataset

Loading Dataset:

```python
df = sns.load_dataset('tips')
```

Filtering:

```python
df[df['day'] == 'Sun']
```

Grouping and Aggregation:

```python
df.groupby('day')['tip'].mean()
```

Skills Developed:

- Data wrangling
- Filtering and querying
- GroupBy operations
- Aggregation techniques

## Week 3.2 – Titanic Survival Analysis

Dataset: Titanic Dataset

Example:

```python
df.groupby('sex')['survived'].mean()
```

Feature Engineering:

```python
df['age_group'] = np.where(
    df['age'] < 16,
    'child',
    'adult'
)
```

Key Findings:

- Females had higher survival rates.
- First-class passengers had better survival chances.
- Children showed improved survival outcomes.

## Week 4 – Statistics and Correlation Analysis

Topics Covered:

- Mean
- Median
- Mode
- Standard Deviation
- Skewness
- Correlation

Examples:

```python
df.mean()
df.median()
df.std()
df.skew()
```

Correlation Heatmap:

```python
sns.heatmap(correlation_matrix, annot=True)
```

Learning Outcomes:

- Statistical analysis
- Outlier investigation
- Correlation analysis

## Week 6 – File Handling and Automation

Reading Files:

```python
with open('MyFile1.txt', 'r') as f:
    data = f.read()
```

Writing Files:

```python
with open('MyFile1.txt', 'w') as f:
    f.write('Hello')
```

Exception Handling:

```python
try:
    df = pd.read_csv('data.csv')
except FileNotFoundError:
    print('File not found')
```

Skills Developed:

- File management
- Error handling
- Process automation

## Week 7 – Data Cleaning and Visualisation

Data Cleaning:

```python
df.fillna(df.mean())
df.drop_duplicates()
```

Visualisations Created:

```python
plt.plot(x, y)
plt.scatter(x, y)
plt.hist(x)
plt.pie(y)
```

Learning Outcomes:

- Data preparation
- Exploratory Data Analysis
- Data storytelling

## Week 8 – Machine Learning with Linear Regression

Workflow:

1. Load Dataset
2. Split Dataset
3. Train Model
4. Predict Results
5. Evaluate Performance

Training Example:

```python
from sklearn.linear_model import LinearRegression

model = LinearRegression()
model.fit(X_train, y_train)
```

Evaluation:

```python
mean_squared_error(y_test, predictions)
r2_score(y_test, predictions)
```

Skills Developed:

- Predictive modelling
- Model evaluation
- Machine learning workflow

## Week 9 – Model Persistence

Saving a Model:

```python
pickle.dump(model, open('finalized_model.sav', 'wb'))
```

Loading a Model:

```python
loaded_model = pickle.load(open('finalized_model.sav', 'rb'))
```

Learning Outcomes:

- Model persistence
- Deployment preparation
- Reusable machine learning models

## Week 10 – Neural Networks and Gradio

Neural Network Example:

```python
from sklearn.neural_network import MLPClassifier

model = MLPClassifier(max_iter=1000)
```

Gradio Interface:

```python
app = gr.Interface(
    fn=diabetes,
    inputs=['number'] * 8,
    outputs='text'
)
```

Skills Developed:

- Neural networks
- Classification models
- AI application development
- User interface deployment

## Datasets Used

- Iris Dataset
- Titanic Dataset
- Tips Dataset
- Flights Dataset
- Diabetes Dataset
- Air Quality UCI Dataset
- Weight Height Dataset

## Skills Matrix

Programming:
- Python

Data Analysis:
- NumPy
- Pandas

Visualisation:
- Matplotlib
- Seaborn

Machine Learning:
- Linear Regression
- Logistic Regression
- Neural Networks

Deployment:
- Pickle
- Gradio

## Conclusion

This repository documents my practical journey through the Programming in Data Science module. It highlights the progression from Python fundamentals and data analysis to machine learning, model persistence, neural networks, and AI application deployment.
