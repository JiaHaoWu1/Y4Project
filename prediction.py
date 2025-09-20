from sklearn.linear_model import LinearRegression
import numpy as np

def predict_temperature(X, y):
    model = LinearRegression()
    model.fit(X, y)
    predicted_temp = model.predict([[2025]])
    return predicted_temp
