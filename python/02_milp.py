"""
Przykład 2. Programowanie całkowitoliczbowe w SciPy (funkcja milp).

(a) Firma Telfa: z = 8x1 + 5x2 -> max, x1 + x2 <= 6, 9x1 + 5x2 <= 45,
    x1, x2 >= 0 całkowite.
(b) Problem plecakowy: budżet 10, koszty (4, 6, 3, 5), zyski (40, 42, 25, 30).
"""
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

# (a)
c = np.array([8, 5])
A = np.array([[1, 1], [9, 5]])
b = np.array([6, 45])
res = milp(-c, constraints=LinearConstraint(A, -np.inf, b),
           integrality=np.ones(2), bounds=Bounds(0, np.inf))
print("(a) x =", res.x + 0.0, " z_max =", -res.fun)

# (b) zmienne binarne: całkowite z przedziału [0, 1]
koszt = np.array([4, 6, 3, 5])
zysk = np.array([40, 42, 25, 30])
res = milp(-zysk, constraints=LinearConstraint(koszt[np.newaxis, :], -np.inf, 10),
           integrality=np.ones(4), bounds=Bounds(0, 1))
print("(b) x =", res.x + 0.0, " zysk =", -res.fun)
