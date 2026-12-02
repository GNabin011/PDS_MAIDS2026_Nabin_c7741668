

import gradio as gr
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
import warnings
warnings.filterwarnings("ignore")
data = pd.read_csv("diabetes(1).csv")

print (data.head())

x = data.drop(['Outcome'], axis=1)
y = data['Outcome']

x_train, x_test, y_train, y_test = train_test_split(x, y)
scaler = StandardScaler()
x_train_scaled = scaler.fit_transform(x_train)
x_test_scaled = scaler.transform(x_test)
model = MLPClassifier(max_iter=1000, alpha=1)
model.fit(x_train, y_train)
print("model Accuracy on training set: ", model.score(x_test, y_test))
print("model Accuracy on test set: ", model.score(x_test, y_test))
print(data.columns)
def diabetes(Pregnancies, Gulcose, BloodPressure, SkinThickness, Insulin, BMI, Diabetes, Age):
    x = np.array([Pregnancies, Gulcose, BloodPressure, SkinThickness, Insulin, BMI, Diabetes, Age])
    prediction = model.predict(x.reshape(1, -1))
    return prediction

outputs = gr.Textbox()
app = gr.Interface(fn=diabetes,
inputs=['number','number','number','number','number','number','number','number'],
outputs=outputs,description="This is a diabetes model")

app.launch(share=True)