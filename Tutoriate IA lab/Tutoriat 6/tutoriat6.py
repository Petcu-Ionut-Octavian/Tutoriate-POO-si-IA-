# -*- coding: utf-8 -*-
"""
Created on Fri Dec  4 02:05:50 2026

@author: User
"""

import numpy as np
import matplotlib.pyplot as plt

from math import sqrt
from collections import Counter

from sklearn.model_selection import train_test_split, KFold
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline


# =====================================================
# 1. REGRESIE
# =====================================================

def exemplu_regresie():
    suprafata = 80  # mp
    pret_estimat = 3000 * suprafata

    print("Regresie:")
    print(f"Pentru {suprafata} mp estimăm prețul {pret_estimat} euro")


# exemplu_regresie()


# =====================================================
# 2. CLASIFICARE
# =====================================================

def exemplu_clasificare():
    greutate = 120

    if greutate < 150:
        fruct = "Banană"
    else:
        fruct = "Măr"

    print("Clasificare:")
    print("Fructul este:", fruct)


# exemplu_clasificare()


# =====================================================
# 3. DISTANȚA EUCLIDIANĂ
# =====================================================

def distanta_euclidiana(p1, p2):
    return sqrt(sum((a - b) ** 2 for a, b in zip(p1, p2)))


# print(distanta_euclidiana((1, 1), (4, 5)))


# =====================================================
# 4. DISTANȚA MANHATTAN
# =====================================================

def distanta_manhattan(p1, p2):
    return sum(abs(a - b) for a, b in zip(p1, p2))


# print(distanta_manhattan((1, 1), (4, 5)))


# =====================================================
# 5. SIMILARITATEA COSINUS
# =====================================================

def similaritate_cosinus(v1, v2):
    v1 = np.array(v1)
    v2 = np.array(v2)

    produs_scalar = np.dot(v1, v2)
    norme = np.linalg.norm(v1) * np.linalg.norm(v2)

    return produs_scalar / norme


# print(similaritate_cosinus([1, 2, 3], [2, 4, 6]))


# =====================================================
# 6. KNN CU 1 VECIN
# =====================================================

def knn_1_vecin():
    train = [
        ((100,), "Banană"),
        ((110,), "Banană"),
        ((220,), "Măr"),
        ((240,), "Măr")
    ]

    test = (105,)

    cel_mai_apropiat = None
    dist_min = float("inf")

    for punct, eticheta in train:
        d = distanta_euclidiana(test, punct)

        if d < dist_min:
            dist_min = d
            cel_mai_apropiat = eticheta

    print("Etichetă prezisă:", cel_mai_apropiat)


# knn_1_vecin()


# =====================================================
# 7. KNN CU VOT MAJORITAR
# =====================================================

def knn_vot_majoritar(k=3):
    train = [
        ((1, 1), "Roșu"),
        ((2, 3), "Albastru"),
        ((4, 2), "Roșu"),
        ((6, 5), "Albastru"),
        ((7, 3), "Albastru")
    ]

    punct_test = (5, 3)

    distante = []

    for punct, eticheta in train:
        d = distanta_manhattan(punct_test, punct)
        distante.append((d, eticheta))

    distante.sort()

    vecini = [eticheta for _, eticheta in distante[:k]]

    predictie = Counter(vecini).most_common(1)[0][0] 
    # primul element dintr-un tuplu dontr-0 lista 

    print("Vecinii cei mai apropiați:", vecini)
    print("Predicție:", predictie)


# knn_vot_majoritar()


# =====================================================
# 8. NORMALIZARE MIN-MAX
# =====================================================

def min_max_scaling(date):
    minim = min(date)
    maxim = max(date)

    return [(x - minim) / (maxim - minim) for x in date]


# print(min_max_scaling([2000, 5000, 8000, 11000, 14000]))


# =====================================================
# 9. STANDARDIZARE
# =====================================================

def standardizare(date):
    media = np.mean(date)
    std = np.std(date)

    return [(x - media) / std for x in date]


# print(standardizare([10, 20, 30, 40, 50]))


# =====================================================
# 10. EFECTUL NORMALIZĂRII
# =====================================================

def exemplu_normalizare():
    persoana1 = np.array([20, 2000])
    persoana2 = np.array([25, 15000])

    d_inainte = np.linalg.norm(persoana1 - persoana2)

    date = np.array([
        [20, 2000],
        [25, 15000]
    ])

    mins = date.min(axis=0)
    maxs = date.max(axis=0)

    date_norm = (date - mins) / (maxs - mins)

    d_dupa = np.linalg.norm(date_norm[0] - date_norm[1])

    print("Distanță înainte de normalizare :", d_inainte)
    print("Distanță după normalizare      :", d_dupa)


# exemplu_normalizare()


# =====================================================
# 11. UNDERFITTING ȘI OVERFITTING
# =====================================================

def exemplu_under_over_fitting(grad):
    np.random.seed(0)

    X = np.linspace(-3, 3, 10).reshape(-1, 1)

    # date cu zgomot
    y = X[:, 0]**2 + np.random.normal(0, 1, 10)

    model = make_pipeline(
        PolynomialFeatures(grad),
        LinearRegression()
    )

    model.fit(X, y)

    X_test = np.linspace(-3, 3, 500).reshape(-1, 1)
    y_pred = model.predict(X_test)

    # functia reala
    y_real = X_test[:, 0]**2

    plt.figure(figsize=(8, 5))

    plt.scatter(
        X,
        y,
        color="blue",
        label="Date observate"
    )

    plt.plot(
        X_test,
        y_real,
        color="green",
        linewidth=2,
        label="Funcția reală: $x^2$"
    )

    plt.plot(
        X_test,
        y_pred,
        color="red",
        linewidth=2,
        label=f"Model grad {grad}"
    )

    plt.title(f"Underfitting / Overfitting (grad={grad})")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.grid(True)
    plt.legend()

    plt.show()


# for k in range(15):
#     exemplu_under_over_fitting(k)


# =====================================================
# 12. TRAIN / TEST SPLIT
# =====================================================

def exemplu_train_test_split():
    X = np.arange(100).reshape(-1, 1)
    y = np.arange(100)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    print("Număr exemple TRAIN:", len(X_train))
    print("Număr exemple TEST :", len(X_test))


# exemplu_train_test_split()


# =====================================================
# 13. K-FOLD CROSS VALIDATION
# =====================================================

def exemplu_kfold():
    X = np.arange(10)

    kf = KFold(n_splits=5)

    for i, (train_idx, test_idx) in enumerate(kf.split(X), start=1):
        print(f"\nFold {i}")
        print("Train:", train_idx)
        print("Test :", test_idx)


# exemplu_kfold()


# =====================================================
# 14. RANDOM_STATE
# =====================================================

def exemplu_random_state():
    X = np.arange(10)

    train, test = train_test_split(
        X,
        test_size=0.3,
        random_state=42
    )

    print("Train:", train)
    print("Test :", test)


# exemplu_random_state()


# =====================================================
# 15. Standardizare
# =====================================================


def distributie_normala_si_standardizare():
    np.random.seed(42)

    date = np.random.normal(
        loc=100,
        scale=20,
        size=1000
    )

    media = np.mean(date)
    std = np.std(date)

    date_standardizate = (date - media) / std

    fig, ax = plt.subplots(1, 2, figsize=(12, 5))

    ax[0].hist(date, bins=30)
    ax[0].set_title("Date originale")

    ax[1].hist(date_standardizate, bins=30)
    ax[1].set_title("Date standardizate (z-score)")

    plt.show()

    print("Media inițială:", np.mean(date))
    print("Deviația inițială:", np.std(date))

    print()

    print("Media după standardizare:", np.mean(date_standardizate))
    print("Deviația după standardizare:", np.std(date_standardizate))


# distributie_normala_si_standardizare()





def comparatie_distributii():
    np.random.seed(42)

    date = np.random.normal(100, 20, 1000)

    date_norm = (date - np.min(date)) / (
        np.max(date) - np.min(date)
    )

    plt.hist(
        date,
        bins=30,
        alpha=0.6,
        label="Originale"
    )

    plt.hist(
        date_norm,
        bins=30,
        alpha=0.6,
        label="Normalizate"
    )

    plt.legend()
    plt.title("Distribuții înainte și după normalizare")
    plt.show()


# comparatie_distributii()