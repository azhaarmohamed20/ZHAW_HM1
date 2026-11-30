import numpy as np
import matplotlib.pyplot as plt
import timeit

from Serie_10.Berisha_Mohamed_S10_Aufg3a import Berisha_Mohamed_S10_Aufg3a
from Serie_6.Berisha_Mohamed_S06_Aufg2 import Berisha_Mohamed_S06_Aufg2


# Aufgabe 3b

def measure_time(f, *args):
    start = timeit.default_timer()
    result = f(*args)
    end = timeit.default_timer()

    return result, end - start

dim = 3000
A = np.diag(np.diag(np.ones((dim, dim)) * 4000)) + np.ones((dim, dim))
dum1 = np.arange(1, int(dim / 2 + 1), dtype=np.float64).reshape((int(dim / 2), 1))
dum2 = np.arange(int(dim / 2), 0, -1, dtype=np.float64).reshape((int(dim / 2), 1))
x = np.append(dum1, dum2, axis=0)
b = A @ x
x0 = np.zeros((dim, 1))
tol = 1e-4


print("Starte Jacobi...", flush=True)
(x_jacobi, n_jacobi, n2_jacobi), time_jacobi = measure_time(Berisha_Mohamed_S10_Aufg3a, A, b, x0, tol, "Jacobi")


print("Starte Gauss-Seidel...", flush=True)
(x_seidel, n_seidel, n2_seidel), time_seidel = measure_time(Berisha_Mohamed_S10_Aufg3a, A, b, x0, tol, "Gauss-Seidel")


print("Starte Gauss...", flush=True)
(_, _, x_gauss), time_gauss = measure_time(Berisha_Mohamed_S06_Aufg2, A.tolist(), b.flatten().tolist())


print("Starte Numpy solve...", flush=True)
x_solve, time_solve = measure_time(np.linalg.solve, A, b)


print("\nLaufzeiten:")
print(f"Jacobi:       {time_jacobi:.4f} s")
print(f"Gauss-Seidel: {time_seidel:.4f} s")
print(f"Gauss:        {time_gauss:.4f} s")
print(f"Numpy solve:  {time_solve:.4f} s")


factor = time_gauss / time_seidel

print(f"\nGauss benötigt {factor:.2f}-mal so viel Zeit wie Gauss-Seidel.")


'''
Gemessene Laufzeiten:
Jacobi:       0.3345 s
Gauss-Seidel: 0.2829 s
Gauss:        235.2780 s
Numpy solve:  0.0856 s

Die Funktion np.linalg.solve() weist mit 0.0856 Sekunden die kürzeste Laufzeit auf. Das Gauss-Seidel-Verfahren ist mit 0.2829 Sekunden etwas schneller als das Jacobi-Verfahren mit 0.3345 Sekunden.

Die eigene Implementation des Gauss-Verfahrens benötigt rund 831.74-mal so viel Zeit wie das Gauss-Seidel-Verfahren. Die lange Laufzeit lässt sich insbesondere durch die drei verschachtelten Schleifen der eigenen Gauss-Implementation erklären.
'''


# Aufgabe 3c
def absolute_error(x, xn):
    return np.abs(np.asarray(x).flatten() - np.asarray(xn).flatten())


error_jacobi = absolute_error(x, x_jacobi)
error_seidel = absolute_error(x, x_seidel)
error_gauss = absolute_error(x, x_gauss)


print("\nMaximale absolute Fehler:")
print(f"Jacobi: {np.max(error_jacobi):.10e}")
print(f"Gauss-Seidel: {np.max(error_seidel):.10e}")
print(f"Gauss: {np.max(error_gauss):.10e}")


indices = np.arange(1, dim + 1)

plt.figure(figsize=(10, 6))

plt.plot(indices, error_jacobi, label="Jacobi")
plt.plot(indices, error_seidel, label="Gauss-Seidel")
plt.plot(indices, error_gauss, label="Gauss")

plt.axhline(tol, linestyle="--", color="black", label="Toleranz")

plt.yscale("symlog", linthresh=1e-13)

plt.xlabel("Vektorelement i")
plt.ylabel("Absoluter Fehler")
plt.title("Vergleich der absoluten Fehler")
plt.legend()
plt.grid()
plt.show()


'''
Interpretation:
Alle drei Verfahren halten die vorgegebene Fehlertoleranz von 1e-4 ein. Es lassen sich jedoch deutliche Unterschiede im Verlauf und in der Grösse der absoluten Fehler erkennen.

Beim Jacobi-Verfahren bleibt der absolute Fehler über alle Vektorelemente nahezu konstant. Beim Gauss-Seidel-Verfahren hingegen verändert sich der Fehler, da bereits neu berechnete Werte für die Berechnung der nächsten Vektorelemente verwendet werden. Auffällig ist der starke Rückgang des Fehlers bei ungefähr dem Vektorelement 1340. Dies lässt sich durch einen Vorzeichenwechsel des Fehlers erklären. Insgesamt erreicht das Gauss-Seidel-Verfahren eine höhere Genauigkeit als das Jacobi-Verfahren.

Beim Gauss-Verfahren ist der absolute Fehler deutlich kleiner als bei den beiden iterativen Verfahren. Der Fehlerverlauf ist jedoch unregelmässiger und weist mehrere kleine Schwankungen auf. Diese lassen sich durch Rundungsfehler erklären, die während der einzelnen Berechnungen entstehen. Bei einigen Vektorelementen ist der absolute Fehler sogar gleich null.

Obwohl das Gauss-Verfahren die genaueste Lösung liefert, benötigt unsere eigene Implementation deutlich mehr Zeit als die beiden iterativen Verfahren.
'''