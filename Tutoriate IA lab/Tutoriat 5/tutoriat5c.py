# -*- coding: utf-8 -*-
"""
Created on Fri Nov 27 09:58:56 2026

@author: User
"""

import matplotlib.pyplot as plt
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import ConfusionMatrixDisplay, confusion_matrix
from sklearn.model_selection import train_test_split

# 1. Dataset demonstrativ (0 = Non-Spam, 1 = Spam)
mesaje = [
    "Castiga un iPhone gratis acum! Click aici pentru premiu",
    "Oferta exclusiva: credit rapid fara acte, aprobat in 5 minute",
    "Ai castigat 10000 de lei la loterie, revendica acum",
    "Promotie limitata la pastile de slabit, cumpara azi",
    "Felicitari! Contul tau a fost selectat pentru un voucher cadou",
    "Fa bani usor de acasa fara munca, detalii pe link",
    "Salut, la ce ora avem tutoriatul de POO maine?",
    "Am trimis pe mail prezentarea pentru proiectul de grupa",
    "Poti sa verifici te rog pull request-ul de pe GitHub?",
    "Ne vedem la 14:00 in laboratorul 302",
    "Ai reusit sa rezolvi exercitiul cu dynamic_cast?",
    "Sedinta de departament incepe la 10:00 in sala de conferinte",
]

etichete = [1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0]

# 2. Train / Test split
X_train, X_test, y_train, y_test = train_test_split(
    mesaje, etichete, test_size=0.25, random_state=42, stratify=etichete
)

# 3. Vectorizare + Antrenare
vectorizer = TfidfVectorizer(lowercase=True)
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

model = LogisticRegression()
model.fit(X_train_vec, y_train)

# 4. Predictii si Matricea de confuzie
y_pred = model.predict(X_test_vec)
cm = confusion_matrix(y_test, y_pred, labels=[0, 1])

# Extragem cele 4 valori clasice pentru clasificare binara
tn, fp, fn, tp = cm.ravel()

print("Matrice de confuzie (randuri = real, coloane = prezis):")
print(cm)
print(f"\nTN (Non-Spam corect): {tn}")
print(f"FP (Non-Spam marcat gresit Spam): {fp}")
print(f"FN (Spam scapat ca Non-Spam): {fn}")
print(f"TP (Spam corect): {tp}")

# 5. Afisare grafica a matricei de confuzie
disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=["Non-Spam", "Spam"])
disp.plot(cmap="Blues")
plt.title("Matricea de confuzie - Clasificare Spam")
plt.tight_layout()
plt.show()