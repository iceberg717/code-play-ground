import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

def sigmoid(z):
    return 1.0/(1.0+np.exp(-z))


def calculate_gradient(theta,X,Y):
    m = Y.size
    return (X.T@(sigmoid(X@theta)-Y))/m

def gradient_descent(X,Y,alpha=0.1,it = 1000,tolerence=1e-7):
    X_b =np.c_[np.ones((X.shape[0],1)),X]
    theta = np.zeros(X_b.shape[1])
    
    for i in range(it):
        grad = calculate_gradient(theta,X_b,Y)
        theta -= alpha*grad
        
        if np.linalg.norm(grad) < tolerence:
            break

    return theta

def predict_probability(X,theta):
    X_b = np.c_[np.ones((X.shape[0],1)),X]
    return sigmoid(X_b@theta)

def predict(X,theta,threshold=0.5):
    return (predict_probability(X,theta) >= threshold).astype(int)

X,Y =load_breast_cancer(return_X_y=True)
X_train,X_test,Y_train,Y_test = train_test_split(X,Y,test_size=0.2)

scaler =StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

theta_hat = gradient_descent(X_train_scaled,Y_train,alpha=0.1)

Y_pred_trian =predict(X_train_scaled,theta_hat)
Y_pred_test =predict(X_test_scaled,theta_hat)

train_acc = accuracy_score(Y_train,Y_pred_trian)
test_acc =accuracy_score(Y_test,Y_pred_test)

print(train_acc)
print(test_acc)