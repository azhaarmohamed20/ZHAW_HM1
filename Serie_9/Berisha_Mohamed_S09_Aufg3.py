import numpy as np
import matplotlib.pyplot as plt

from Berisha_Mohamed_S09_Aufg2 import Berisha_Mohamed_S09_Aufg2


dxmax_werte = np.zeros(1000)
dxobs_werte = np.zeros(1000)
verhaeltnis = np.zeros(1000)

for i in range(1000):
    A = np.random.rand(100, 100)
    b = np.random.rand(100, 1)

    A_tilde = A + np.random.rand(100, 100) / 10**5
    b_tilde = b + np.random.rand(100, 1) / 10**5

    x, x_tilde, dxmax, dxobs = Berisha_Mohamed_S09_Aufg2(A, A_tilde, b, b_tilde)

    dxmax_werte[i] = dxmax
    dxobs_werte[i] = dxobs
    verhaeltnis[i] = dxmax / dxobs

_gueltig = np.isfinite(dxmax_werte)
print("Gültige Abschätzungen:", np.sum(_gueltig), "von 1000")
print("Median des Verhältnisses dxmax / dxobs:", np.median(verhaeltnis[_gueltig]))
print("Obere Schranke eingehalten:", np.all(dxobs_werte[_gueltig] <= dxmax_werte[_gueltig]))

plt.semilogy(dxmax_werte, label="dxmax")
plt.semilogy(dxobs_werte, label="dxobs")
plt.semilogy(verhaeltnis, label="dxmax / dxobs")
plt.xlabel("Iteration")
plt.ylabel("Wert (logarithmische Skala)")
plt.title("Vergleich der relativen Fehler")
plt.legend()
plt.grid()
plt.show()


"""
Kommentar:

Die obere Schranke dxmax ist bei den gültigen Abschätzungen meist  deutlich grösser als der tatsächliche Fehler dxobs. Sie wird zwar eingehalten, ist aber in dieser Versuchsanordnung oft sehr ungenau. Somit ist dxmax eine sichere, aber nicht besonders realistische Abschätzung des tatsächlichen Fehlers. Bei einigen Matrizen wird die Bedingung für dxmax nicht erfüllt. Dort wird NaN ausgegeben.
"""