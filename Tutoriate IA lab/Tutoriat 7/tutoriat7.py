import numpy as np


# ========================================================
# EXEMPLUL 1 - REGRESIE LINIARĂ
# ========================================================

def ex1_regresie_liniara():

    x = np.array([1, 2, 3, 4])
    y = np.array([3, 5, 7, 9])

    y_pred = 2 * x + 1

    print("y real:", y)
    print("y prezis:", y_pred)

    # Întrebare:
    # Ce relație există între y și x? w,b=?

# ex1_regresie_liniara()


# ========================================================
# EXEMPLUL 2 - FUNCȚIA COST (SSE)
# ========================================================

def ex2_functie_cost():

    x = np.array([1, 2, 3])
    y = np.array([3, 5, 7])

    w = 2
    b = 0

    y_pred = w * x + b

    sse = np.sum((y - y_pred) ** 2)

    print("Predicții:", y_pred)
    print("SSE =", sse)

    # Întrebare:
    # De ce SSE nu este 0?

# ex2_functie_cost()


# ========================================================
# EXEMPLUL 3 - REGRESIE MULTIPLĂ
# ========================================================

def ex3_regresie_multipla():

    experienta = 5
    certificari = 3

    salariu = (
        1500
        + 500 * experienta
        + 200 * certificari
    )

    print(
        "Salariu estimat:",
        salariu
    )

    # Întrebare:
    # Ce se întâmplă dacă
    # dublăm numărul certificărilor? Dar experienta?

# ex3_regresie_multipla()


# ========================================================
# EXEMPLUL 4 - FUNCȚIA COST ȘI DERIVATA
# ========================================================

def ex4_loss_si_derivata():

    x = np.array([1, 2, 3])
    y = np.array([3, 5, 7])

    w = 2

    J = np.sum((y - w * x) ** 2)

    derivata = (
        -2 *
        np.sum(
            x * (y - w * x)
        )
    )

    print("J(w) =", J)
    print("dJ/dw =", derivata)

    # Întrebare:
    # Este derivata pozitivă
    # sau negativă?

# ex4_loss_si_derivata()


# ========================================================
# EXEMPLUL 5 - CARACTERISTICI POLINOMIALE
# ========================================================

def ex5_caracteristici_polinomiale():

    x = 3

    print("x =", x)
    print("x^2 =", x ** 2)
    print("x^3 =", x ** 3)
    print("x^4 =", x ** 4)

    # Întrebare:
    # Câte caracteristici avem
    # după transformare?

# ex5_caracteristici_polinomiale()


# ========================================================
# EXEMPLUL 6 - FORMA ÎNCHISĂ
# ========================================================

def ex6_closed_form():

    X = np.array([
        [1, 1],
        [1, 2],
        [1, 3],
        [1, 4]
    ])

    y = np.array([
        3,
        5,
        7,
        9
    ])

    w = (
        np.linalg.inv(
            X.T @ X
        )
        @ X.T
        @ y
    )

    print("Parametri:")
    print(w)

    # Întrebare:
    # Care este panta?
    # Care este termenul liber?

# ex6_closed_form()


# ========================================================
# EXEMPLUL 7 - PREDICȚIE
# ========================================================

def ex7_predictie():

    w = 2
    b = 1

    x_nou = 10

    y_pred = w * x_nou + b

    print(
        "Predicție:",
        y_pred
    )

    # Întrebare:
    # Care este valoarea reală
    # estimată de model?

# ex7_predictie()


# ========================================================
# EXEMPLUL 8 - OVERFITTING
# ========================================================

def ex8_overfitting():

    grade = [1, 2, 3, 5, 10]

    eroare_train = [
        15,
        10,
        7,
        2,
        0.1
    ]

    eroare_test = [
        18,
        12,
        8,
        6,
        25
    ]

    print(
        "Grad | Train | Test"
    )

    for g, e1, e2 in zip(
        grade,
        eroare_train,
        eroare_test
    ):

        print(
            g,
            "|",
            e1,
            "|",
            e2
        )

    # Întrebare:
    # Care model are overfitting?

# ex8_overfitting()


# ========================================================
# EXEMPLUL 9 - REGULARIZARE
# ========================================================

def ex9_regularizare():

    eroare = 10

    w = np.array([
        5,
        4,
        3
    ])

    lambda_ = 0.5

    cost_fara_regularizare = eroare

    penalizare = (
        lambda_
        * np.sum(w ** 2)
    )

    cost_cu_regularizare = (
        eroare
        + penalizare
    )

    print(
        "Cost fără regularizare:",
        cost_fara_regularizare
    )

    print(
        "Cost cu regularizare:",
        cost_cu_regularizare
    )

    # Întrebare:
    # De ce este costul
    # mai mare după regularizare?

# ex9_regularizare()


# ========================================================
# EXEMPLUL 10 - EFECTUL LUI LAMBDA
# ========================================================

def ex10_lambda():

    eroare = 5

    w = np.array([
        4,
        3,
        2
    ])

    cost_fara_regularizare = eroare

    print(
        "Cost fără regularizare:",
        cost_fara_regularizare
    )

    for lambda_ in [
        0.1,
        1,
        10
    ]:

        cost_cu_regularizare = (
            eroare
            + lambda_
            * np.sum(w ** 2)
        )

        print(
            "lambda =",
            lambda_,
            "| cost =",
            cost_cu_regularizare
        )

    # Întrebare:
    # Ce se întâmplă cu costul
    # când lambda crește?

# ex10_lambda()