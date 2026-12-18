
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import math

from sklearn.model_selection import train_test_split

data = pd.read_csv("housing.csv")

# 1. Separate features and target
X = data[["median_income"]]
Y = data["median_house_value"]

# 2. Split the dataset BEFORE standardization
X_train, X_test, y_train, y_test = train_test_split(
    X, Y, test_size=0.2, random_state=42
)

# 3. Standardize using ONLY training data
mean = X_train["median_income"].mean()
std = X_train["median_income"].std()

x_train = ((X_train["median_income"] - mean) / std).tolist()
x_test = ((X_test["median_income"] - mean) / std).tolist()

y_train = y_train.tolist()
y_test = y_test.tolist()


# 4. Loss function
def loss_function(m, b, x_list, y_list):
    total_error = 0
    n = len(x_list)

    for i in range(n):
        prediction = m * x_list[i] + b
        total_error += (y_list[i] - prediction) ** 2

    return total_error / n


# 5. Gradient descent
def gradient_descent(m_now, b_now, x_list, y_list, L):
    m_gradient = 0
    b_gradient = 0
    n = len(x_list)

    for i in range(n):
        x = x_list[i]
        y = y_list[i]

        error = y - (m_now * x + b_now)

        m_gradient += (-2/n) * x * error
        b_gradient += (-2/n) * error

    m = m_now - m_gradient * L
    b = b_now - b_gradient * L

    return m, b


# 6. Train the model
m = 0
b = 0

L = 0.01
epochs = 1000

for i in range(epochs):
    m, b = gradient_descent(m, b, x_train, y_train, L)

    if i % 100 == 0:
        print("Epoch:", i)
        print("Training Loss:", loss_function(m, b, x_train, y_train))


# 7. Evaluate on training data
train_mse = loss_function(m, b, x_train, y_train)
train_rmse = math.sqrt(train_mse)

# 8. Evaluate on unseen testing data
test_mse = loss_function(m, b, x_test, y_test)
test_rmse = math.sqrt(test_mse)




xaxis = np.linspace(
    data["median_income"].min(),
    data["median_income"].max(),
    100
)

x_scaled = (xaxis - mean) / std
yaxis = m * x_scaled + b
[]]
plt.scatter(data["median_income"], data["median_house_value"])
plt.plot(xaxis, yaxis, color="red")
plt.xlabel("Median Income")
plt.ylabel("Median House Value")
plt.show()
def predict_price(m, b, income, mean, std):
    scaled_income = (income - mean) / std
    return (scaled_income * m) + b

income = float(input("enter income: "))
price = predict_price(m, b, income, mean, std)

print("price:", price)