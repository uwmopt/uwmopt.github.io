"""
Przykład 7. Programowanie ilorazowe: przekształcenie Charnesa-Coopera.

    z = (x1 + 3x2 + 1) / (2x1 + x2 + 4) -> max
    x1 + x2 <= 4,  x1 - x2 <= 2,  -x1 + 2x2 <= 4,  x1, x2 >= 0

Podstawienie t = 1/(2x1 + x2 + 4), y = t x daje zadanie liniowe:
    y1 + 3y2 + t -> max,   A y - b t <= 0,   2y1 + y2 + 4t = 1,   y, t >= 0.
"""
import numpy as np
from scipy.optimize import linprog

A = np.array([[1, 1], [1, -1], [-1, 2]])
b = np.array([4, 2, 4])
c, c0 = np.array([1, 3]), 1
d, d0 = np.array([2, 1]), 4

# zmienne: y1, y2, t
res = linprog(c=-np.r_[c, c0],
              A_ub=np.c_[A, -b], b_ub=np.zeros(3),
              A_eq=[np.r_[d, d0]], b_eq=[1],
              bounds=[(0, None)] * 3, method="highs")
y, t = res.x[:2], res.x[2]
x = y / t
print("y =", y, " t =", t)
print("x* =", x, " z_max =", -res.fun)
print("sprawdzenie:", (c @ x + c0) / (d @ x + d0))
