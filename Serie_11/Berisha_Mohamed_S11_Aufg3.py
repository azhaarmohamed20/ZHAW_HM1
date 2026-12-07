import numpy as np
import matplotlib.pyplot as plt


def mandelbrot(x_min, x_max, y_min, y_max, iterations):
    detail = 1000
    a = np.linspace(x_min, x_max, detail, dtype=np.float64)
    b = np.linspace(y_min, y_max, detail, dtype=np.float64)

    B = np.zeros((detail, detail))

    [x, y] = np.meshgrid(a, b)
    C = np.array(x + y * 1j, np.complex128)

    Z = np.zeros(C.shape, np.complex128)

    for n in np.arange(1, iterations + 1):
        Z = Z**2 + C

        expl = np.where(np.abs(Z) > 2)

        Z[expl] = 0
        C[expl] = 0

        B[expl] = n

    return B


def plot_mandelbrot(x_min, x_max, y_min, y_max, iterations, title):

    B = mandelbrot(x_min, x_max, y_min, y_max, iterations)

    max_value = np.max(B)
    if max_value > 0:
        B = B / max_value

    plt.figure(figsize=(9, 8))
    plt.imshow(B,extent=[x_min, x_max, y_min, y_max],origin="lower",interpolation="bilinear",cmap="hot",vmin=0,vmax=1)
    plt.xlabel("Realteil")
    plt.ylabel("Imaginärteil")
    plt.title(title)
    plt.colorbar(label="Normierte Iterationszahl")
    plt.tight_layout()


maxit = 120
x_min = -2
x_max = 0.7
y_min = -1.4
y_max = 1.4

plot_mandelbrot(x_min, x_max, y_min, y_max, maxit,"Mandelbrotmenge")

plot_mandelbrot(-0.80, -0.70, 0.05, 0.15, 250,"Mandelbrotmenge - Zoom 1: Seahorse Valley")

plot_mandelbrot(-0.18, -0.12, 0.60, 0.68, 250,"Mandelbrotmenge - Zoom 2")

plot_mandelbrot(-1.30, -1.10, -0.10, 0.10, 250,"Mandelbrotmenge - Zoom 3")

plt.show()
