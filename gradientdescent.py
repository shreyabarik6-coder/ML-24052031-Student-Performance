import numpy as np
import matplotlib.pyplot as plt

# Dataset
x = np.array([1, 2, 3])
y = np.array([3, 5, 7])

# Learning rate
alpha = 0.1

# Initial weights
w0 = 0
w1 = 0

cost_history = []

# Gradient Descent
for i in range(50):

    y_pred = w0 + w1 * x

    error = y_pred - y

    # Calculate cost
    cost = np.sum(error ** 2) / (2 * len(x))
    cost_history.append(cost)

    # Calculate gradients
    dw0 = np.sum(error) / len(x)
    dw1 = np.sum(error * x) / len(x)

    # Update weights
    w0 = w0 - alpha * dw0
    w1 = w1 - alpha * dw1

# Final weights and cost
print("Final w0:", w0)
print("Final w1:", w1)
print("Final Cost:", cost_history[-1])

# Plot 1: Cost Graph
plt.figure(figsize=(8, 5))
plt.plot(cost_history, marker='o', markersize=3)
plt.xlabel("Iterations")
plt.ylabel("Cost")
plt.title("Cost vs Iterations")
plt.grid(False)
plt.show()

# Plot 2: Regression Line
plt.figure(figsize=(8, 5))
plt.scatter(x, y, label="Actual Data")
plt.plot(x, w0 + w1*x, label="Regression Line")
plt.xlabel("X")
plt.ylabel("Y")
plt.title("Linear Regression using Gradient Descent")
plt.legend()
plt.grid(False)
plt.show()