# -*- coding: utf-8 -*-
"""
Created on Fri Dec 18 03:06:56 2026

@author: User
"""

import numpy as np
from sklearn.linear_model import Perceptron


# ========================================================
# EXEMPLUL 1 - PERCEPTRON MANUAL
# FARA BIBLIOTECI EXTERNE
# ========================================================

def ex1_perceptron_manual():

    x = [1, 0]
    w = [2, -1]
    b = -1

    z = w[0] * x[0] + w[1] * x[1] + b

    predictie = 1 if z > 0 else 0

    print("Intrare:", x)
    print("Ponderi:", w)
    print("Bias:", b)
    print("Suma ponderata:", z)
    print("Predictie:", predictie)

    # Intrebari:
    # 1. Ce reprezinta suma ponderata?
    # 2. De ce predictia este 1?
    # 3. Ce se intampla daca modificam bias-ul la -3?


# ex1_perceptron_manual()


# ========================================================
# EXEMPLUL 2 - ACTUALIZAREA PONDERILOR
# FARA BIBLIOTECI EXTERNE
# ========================================================

def ex2_actualizare_ponderi():

    x = [1, 0, 1]
    w = [0.5, -1, 0.5]

    b = -1
    eta = 0.5
    y_real = 1

    z = sum(w[i] * x[i] for i in range(len(x))) + b

    y_pred = 1 if z > 0 else 0

    eroare = y_real - y_pred

    print("Ponderi initiale:", w)
    print("Bias initial:", b)
    print("Predictie:", y_pred)
    print("Eroare:", eroare)

    for i in range(len(w)):
        w[i] += eta * eroare * x[i]

    b += eta * eroare

    print("Ponderi noi:", w)
    print("Bias nou:", b)

    # Intrebari:
    # 1. De ce actualizam ponderile?
    # 2. Ce se intampla daca eroarea este 0?
    # 3. De ce ponderea pentru x[1] nu se modifica?


# ex2_actualizare_ponderi()


# ========================================================
# EXEMPLUL 3 - ANTRENAREA MANUALA A PERCEPTRONULUI
# FARA BIBLIOTECI EXTERNE
# ========================================================

def antreneaza_perceptron(X, y, eta=1, max_epoci=20):

    nr_caracteristici = len(X[0])

    w = [0.0] * nr_caracteristici
    b = 0.0

    for epoca in range(max_epoci):

        erori = 0

        print(f"\nEPOCA {epoca + 1}")

        for x, eticheta in zip(X, y):

            z = sum(
                w[i] * x[i]
                for i in range(nr_caracteristici)
            ) + b

            predictie = 1 if z > 0 else 0

            eroare = eticheta - predictie

            if eroare != 0:

                erori += 1

                for i in range(nr_caracteristici):
                    w[i] += eta * eroare * x[i]

                b += eta * eroare

            print(
                f"x={x}, "
                f"y={eticheta}, "
                f"pred={predictie}, "
                f"eroare={eroare}, "
                f"w={w}, "
                f"b={b}"
            )

        if erori == 0:
            print("\nConvergenta!")
            break

    return w, b


def ex3_antrenare_and():

    X = [
        [0, 0],
        [0, 1],
        [1, 0],
        [1, 1]
    ]

    y = [0, 0, 0, 1]

    w, b = antreneaza_perceptron(X, y)

    print("\nPonderi finale:", w)
    print("Bias final:", b)

    # Intrebari:
    # 1. Cate epoci sunt necesare?
    # 2. De ce unele exemple nu modifica ponderile?
    # 3. Cum verificam daca modelul a invatat AND?


# ex3_antrenare_and()


# ========================================================
# EXEMPLUL 4 - ANTRENAREA FUNCTIEI OR
# ========================================================

def ex4_antrenare_or():

    X = [
        [0, 0],
        [0, 1],
        [1, 0],
        [1, 1]
    ]

    y = [0, 1, 1, 1]

    w, b = antreneaza_perceptron(X, y)

    print("\nPonderi finale:", w)
    print("Bias final:", b)

    # Intrebari:
    # 1. Care este diferenta fata de AND?
    # 2. Ce ponderi obtinem?
    # 3. Sunt ponderile finale unice?


# ex4_antrenare_or()


# ========================================================
# EXEMPLUL 5 - ANTRENAREA FUNCTIEI NOR
# ========================================================

def ex5_antrenare_nor():

    X = [
        [0, 0],
        [0, 1],
        [1, 0],
        [1, 1]
    ]

    y = [1, 0, 0, 0]

    w, b = antreneaza_perceptron(X, y)

    print("\nPonderi finale:", w)
    print("Bias final:", b)

    # Intrebari:
    # 1. De ce NOR este liniar separabil?
    # 2. Ce semn au ponderile finale?
    # 3. Cum arata frontiera de decizie?


# ex5_antrenare_nor()


# ========================================================
# EXEMPLUL 6 - ANTRENAREA FUNCTIEI NAND
# ========================================================

def ex6_antrenare_nand():

    X = [
        [0, 0],
        [0, 1],
        [1, 0],
        [1, 1]
    ]

    y = [1, 1, 1, 0]

    w, b = antreneaza_perceptron(X, y)

    print("\nPonderi finale:", w)
    print("Bias final:", b)

    # Intrebari:
    # 1. Cum difera NAND de AND?
    # 2. De ce ponderile sunt negative?
    # 3. Putem construi NAND cu un singur perceptron?


# ex6_antrenare_nand()


# ========================================================
# EXEMPLUL 7 - XOR CU UN SINGUR PERCEPTRON
# ========================================================

def ex7_xor_simplu():

    X = [
        [0, 0],
        [0, 1],
        [1, 0],
        [1, 1]
    ]

    y = [0, 1, 1, 0]

    w, b = antreneaza_perceptron(
        X,
        y,
        max_epoci=10
    )

    print("\nPonderi finale:", w)
    print("Bias final:", b)

    print("\nVerificare:")

    for x, eticheta in zip(X, y):

        z = sum(
            w[i] * x[i]
            for i in range(len(w))
        ) + b

        predictie = 1 if z > 0 else 0

        print(
            f"x={x}, "
            f"real={eticheta}, "
            f"prezis={predictie}"
        )

    # Intrebari:
    # 1. De ce nu converge perceptronul?
    # 2. Este XOR liniar separabil?
    # 3. Cum putem rezolva problema?


# ex7_xor_simplu()


# ========================================================
# EXEMPLUL 8 - XOR CU TREI PERCEPTRONI
# FARA BIBLIOTECI EXTERNE
# ========================================================

def activare(z):
    return 1 if z > 0 else 0


def perceptron(x1, x2, w1, w2, b):

    z = w1 * x1 + w2 * x2 + b

    return activare(z)


def ex8_xor_trei_perceptroni():

    X = [
        [0, 0],
        [0, 1],
        [1, 0],
        [1, 1]
    ]

    print("x1 x2 | OR NAND | XOR")

    for x1, x2 in X:

        h1 = perceptron(
            x1, x2,
            1, 1, 0
        )

        h2 = perceptron(
            x1, x2,
            -1, -1, 2
        )

        rezultat = perceptron(
            h1, h2,
            1, 1, -1
        )

        print(
            x1, x2,
            "|", h1, h2,
            "|", rezultat
        )

    # Intrebari:
    # 1. Ce calculeaza primul perceptron?
    # 2. Ce calculeaza al doilea?
    # 3. De ce avem nevoie de un nivel intermediar?
    # 4. Ponderile au fost invatate sau alese manual?


# ex8_xor_trei_perceptroni()


# ========================================================
# EXEMPLUL 9 - PERCEPTRON CU NUMPY
# ========================================================

def ex9_perceptron_numpy():

    X = np.array([
        [0, 0],
        [0, 1],
        [1, 0],
        [1, 1]
    ])

    w = np.array([1, 1])
    b = 0

    z = X @ w + b

    predictii = (z > 0).astype(int)

    print("Sume ponderate:", z)
    print("Predictii:", predictii)

    # Intrebari:
    # 1. Ce face operatorul @?
    # 2. Ce face astype(int)?
    # 3. Ce functie logica este reprezentata?


# ex9_perceptron_numpy()


# ========================================================
# EXEMPLUL 10 - PERCEPTRON CU SCIKIT-LEARN
# ========================================================

def ex10_perceptron_sklearn():

    X = np.array([
        [0, 0],
        [0, 1],
        [1, 0],
        [1, 1]
    ])

    y = np.array([0, 1, 1, 1])

    model = Perceptron(
        max_iter=1000,     # Numarul maxim de epoci (parcurgeri ale datelor de antrenare)
        tol=1e-3,         # Pragul de toleranta pentru oprirea anticipata daca modelul nu se mai imbunatateste
        random_state=42   # Seed pentru reproductibilitate (aceleasi rezultate la rulari repetate)
    )

    model.fit(X, y)

    predictii = model.predict(X)

    print("Ponderi:", model.coef_)
    print("Bias:", model.intercept_)
    print("Predictii:", predictii)
    print("Acuratete:", model.score(X, y))

    # Intrebari:
    # 1. Ce face model.fit()?
    # 2. Ce reprezinta coef_?
    # 3. Ce reprezinta intercept_?
    # 4. Ce face model.predict()?
    # 5. De ce acuratetea pe train nu este
    #    suficienta pentru evaluarea modelului?


# ex10_perceptron_sklearn()


# ========================================================
# EXEMPLUL 11 - XOR CU SCIKIT-LEARN
# ========================================================

def ex11_xor_sklearn():

    X = np.array([
        [0, 0],
        [0, 1],
        [1, 0],
        [1, 1]
    ])

    y = np.array([0, 1, 1, 0])

    model = Perceptron(
        max_iter=1000,
        tol=1e-3,
        random_state=42
    )

    model.fit(X, y)

    predictii = model.predict(X)

    print("Predictii:", predictii)
    print("Etichete reale:", y)
    print("Acuratete:", model.score(X, y))

    # Intrebari:
    # 1. De ce modelul nu poate invata perfect XOR?
    # 2. Ar ajuta mai multe epoci?
    # 3. Ce tip de retea ar putea invata XOR?


# ex11_xor_sklearn()




# ========================================================
# MENIU INTERACTIV - TUTORIAT PERCEPTRON
# ========================================================

exercitii = {
    1: ("Perceptron manual", ex1_perceptron_manual),
    2: ("Actualizarea ponderilor", ex2_actualizare_ponderi),
    3: ("Antrenarea functiei AND", ex3_antrenare_and),
    4: ("Antrenarea functiei OR", ex4_antrenare_or),
    5: ("Antrenarea functiei NOR", ex5_antrenare_nor),
    6: ("Antrenarea functiei NAND", ex6_antrenare_nand),
    7: ("XOR cu un singur perceptron", ex7_xor_simplu),
    8: ("XOR cu trei perceptroni", ex8_xor_trei_perceptroni),
    9: ("Perceptron cu NumPy", ex9_perceptron_numpy),
    10: ("Perceptron cu scikit-learn", ex10_perceptron_sklearn),
    11: ("XOR cu scikit-learn", ex11_xor_sklearn)
}

while True:

    print("\n" + "=" * 45)
    print("       TUTORIAT IA - PERCEPTRON")
    print("=" * 45)

    for nr, (nume, functie) in exercitii.items():
        print(f"{nr:2}. {nume}")

    print(" 0. Iesire")
    print("=" * 45)

    optiune = input("Ce exercitiu vrei sa rulezi? ").strip()

    if optiune == "0":
        print("Program incheiat.")
        break

    if not optiune.isdigit():
        print("Introdu un numar valid!")
        continue

    nr = int(optiune)

    if nr not in exercitii:
        print("Exercitiu inexistent!")
        continue

    nume, functie = exercitii[nr]

    print("\n" + "=" * 45)
    print(f"EXERCITIUL {nr}: {nume}")
    print("=" * 45 + "\n")

    functie()

    print("\n" + "=" * 45)
    print("EXERCITIU FINALIZAT")
    print("=" * 45)