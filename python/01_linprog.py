"""
Przykład 1. Programowanie liniowe w SciPy (funkcja linprog).

    z = 40x + 30y -> max
        x       <= 40     (popyt)
        x +  y  <= 80     (praca A)
       2x +  y  <= 100    (praca B)
        x, y >= 0

linprog zawsze MINIMALIZUJE, więc podajemy -c, a wynik mnożymy przez -1.
"""
from scipy.optimize import linprog

c = [40, 30]
A_ub = [[1, 0],
        [1, 1],
        [2, 1]]
b_ub = [40, 80, 100]

res = linprog(c=[-ci for ci in c], A_ub=A_ub, b_ub=b_ub,
              bounds=[(0, None), (0, None)], method="highs")

print(res.message)
print("x, y   =", res.x)
print("z_max  =", -res.fun)
# Ceny dualne (ceny cienia) ograniczeń; znak minus, bo minimalizowaliśmy -z
print("ceny dualne =", [-m for m in res.ineqlin.marginals])
