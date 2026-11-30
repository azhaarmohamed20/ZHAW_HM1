import numpy as np


def Berisha_Mohamed_S10_Aufg3a(A, b, x0, tol, opt):
    D = np.diag(np.diag(A))
    L = np.tril(A, -1)
    R = np.triu(A, 1)

    if opt == "Jacobi":
        D_inv = np.linalg.inv(D)
        B = -D_inv @ (L + R)
        c = D_inv @ b

        D_inv = 0

    elif opt == "Gauss-Seidel":
        DL_inv = np.linalg.inv(D + L)
        B = -DL_inv @ R
        c = DL_inv @ b

        DL_inv = 0

    else:
        raise ValueError("Verfahren {opt} nicht erkannt")

    D = 0
    L = 0
    R = 0


    q = np.linalg.norm(B, np.inf)

    if q >= 1:
        raise ValueError("Konvergenz nicht garantiert")

    xn = B @ x0 + c
    n = 1

    diff = np.linalg.norm(xn - x0, np.inf)

    if diff == 0:
        n2 = 0
    elif q == 0:
        n2 = 1
    else:
        n2 = int(np.ceil(
            np.log(tol * (1 - q) / diff) / np.log(q)
        ))
        n2 = max(0, n2)

    while q / (1 - q) * diff > tol:
        x_old = xn
        xn = B @ x_old + c
        n += 1

        diff = np.linalg.norm(xn - x_old, np.inf)

    return xn, n, n2