# -*- coding: utf-8 -*-
"""
Created on Fri Nov 27 01:24:41 2026

@author: User
"""

import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline

# Date de exemplu
np.random.seed(42)

X = np.linspace(-3, 3, 30).reshape(-1, 1)
y = X[:, 0]**2 + np.random.normal(0, 1.5, len(X))

# Hiperparametrul: gradul polinomului
degree = 4

# Model de regresie polinomială
model = make_pipeline(
    PolynomialFeatures(degree=degree),
    LinearRegression()
)

model.fit(X, y)

x_test = 1.5
y_test_pred = model.predict([[x_test]])[0]

# Puncte pentru desenarea curbei
X_plot = np.linspace(-3, 3, 300).reshape(-1, 1)
y_pred = model.predict(X_plot)
print(f"Pentru X =  {x_test}, valoarea prezisa este y = {y_test_pred:.2f}")

# Afișare
plt.scatter(X, y, color="blue", label="Date")
plt.plot(X_plot, y_pred, color="red",
         label=f"Regresie polinomială (grad={degree})")

plt.xlabel("X")
plt.ylabel("y")
plt.title("Regresie polinomială")


plt.scatter(
    [x_test],
    [y_test_pred],
    color="green",
    s=80,
    zorder=5,
    label=f"Test ({x_test}, {y_test_pred:.2f})",
)

plt.legend()
plt.grid(True)
plt.show()



for degree in [1, 2, 4, 8]:
    model = make_pipeline(
        PolynomialFeatures(degree=degree),
        LinearRegression()
    )

    model.fit(X, y)

    y_pred = model.predict(X_plot)

    plt.figure(figsize=(6,4))
    plt.scatter(X, y)
    plt.plot(X_plot, y_pred, color="red")

    plt.title(f"Gradul polinomului = {degree}")
    plt.grid(True)
    plt.show()