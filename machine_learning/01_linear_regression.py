# Simple Linear Regression Example

import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

# Generate sample data
np.random.seed(0)
X = np.linspace(0, 10, 100).reshape(-1, 1)  # Features
y = 2 * X + 1 + np.random.normal(0, 1.5, (100, 1))  # Target variable with some noise

# Create and train the model
model = LinearRegression()
model.fit(X, y)

# Make predictions
y_pred = model.predict(X)

# Print model parameters
print("Model Parameters:")
print(f"Slope (coefficient): {model.coef_[0][0]:.2f}")
print(f"Intercept: {model.intercept_[0]:.2f}")

# Plotting
plt.scatter(X, y, color='blue', label='Data points')
plt.plot(X, y_pred, color='red', label='Linear regression')
plt.xlabel('X')
plt.ylabel('y')
plt.title('Simple Linear Regression Example')
plt.legend()
plt.show()

# Example prediction
test_value = 5
prediction = model.predict([[test_value]])
print(f"\nPrediction for X = {test_value}: {prediction[0][0]:.2f}")