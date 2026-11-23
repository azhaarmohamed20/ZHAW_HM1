
import numpy as np


def Berisha_Mohamed_S09_Aufg2(A, A_tilde, b, b_tilde):
    x = np.linalg.solve(A, b)
    x_tilde = np.linalg.solve(A_tilde, b_tilde)

    cond_A = np.linalg.cond(A, np.inf)
    delta_A = np.linalg.norm(A - A_tilde, np.inf) / np.linalg.norm(A, np.inf)
    delta_b = np.linalg.norm(b - b_tilde, np.inf) / np.linalg.norm(b, np.inf)

    if cond_A * delta_A < 1:
        dxmax = cond_A / (1 - cond_A * delta_A) * (delta_A + delta_b)
    else:
        dxmax = np.nan

   
    dxobs = np.linalg.norm(x - x_tilde, np.inf) / np.linalg.norm(x, np.inf)

    return x, x_tilde, dxmax, dxobs


# Kontrolle mit Aufgabe 3 aus Serie 8
A = np.array([
    [20000, 30000, 10000],
    [10000, 17000, 6000],
    [2000, 3000, 2000]
], dtype=float)

b = np.array([5720000, 3300000, 836000], dtype=float)

A_tilde = A - 100
b_tilde = b + 100000

x, x_tilde, dxmax, dxobs = Berisha_Mohamed_S09_Aufg2(A, A_tilde, b, b_tilde)

print("Lösung x:", x)
print("Gestörte Lösung x_tilde:", x_tilde)
print("Obere Schranke dxmax:", dxmax)
print("Tatsächlicher relativer Fehler dxobs:", dxobs)
