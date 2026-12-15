import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("data.csv")

def loss_functions(m,b,points):
    total_error = 0
    for i in range(len(points)):
        x = points.iloc[i].studytime
        y = points.iloc[i].marks
        total_error += (y-((m*x)+b))**2
    return total_error / float(len(points))

x_data = data["studytime"].tolist()
y_data = data["marks"].tolist()

def gradient_descent(m_now, b_now, x_list, y_list, L):
    m_gradient = 0
    b_gradient = 0
    n = len(x_list)
    for i in range(n):
        x = x_list[i]
        y = y_list[i]
        m_gradient += -(2 / n) * x * (y - ((m_now * x) + b_now))
        b_gradient += -(2 / n) * (y - ((m_now * x) + b_now))
    m = m_now - m_gradient * L
    b = b_now - b_gradient * L
    return m, b

m = 0
b = 0
L = 0.001
epochs = 10000

for i in range(epochs):
    if i%10 == 0:
        print(f"Epoch :{i}")
    m,b = gradient_descent(m,b,x_data,y_data,L)

print(m,b)

plt.scatter(data.studytime,data.marks,color="black")
plt.plot(list(range(0,10)),[(m*x)+b for x in range(0,10)],color="red")
plt.show()
def predict_marks(hours,m,b):
    return (m*hours)+b
study_hours = float(input("enter study hours:"))
prediction = predict_marks(study_hours,m,b)
print(f"predicted marks={prediction:.2f}")