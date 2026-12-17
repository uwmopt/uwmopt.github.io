"""
Przykład 8. Optymalizacja nieliniowa z ograniczeniami równościowymi.

(a) Numerycznie: scipy.optimize.minimize (metoda SLSQP).
    Pudełko bez wieczka: V = xyz -> max,  xy + 2xz + 2yz = 12.
(b) Symbolicznie: układ warunków koniecznych Lagrange'a w SymPy.
    f = x^2 + y^2 + z^2 -> min,  x + 2y + 2z = 9.

Instalacja:  pip install scipy sympy
"""
import numpy as np
from scipy.optimize import minimize
import sympy as sp

# (a)
cel = lambda v: -v[0] * v[1] * v[2]                       # maksimum V = minimum -V
ogr = {"type": "eq", "fun": lambda v: v[0]*v[1] + 2*v[0]*v[2] + 2*v[1]*v[2] - 12}
res = minimize(cel, x0=[1, 1, 1], method="SLSQP", constraints=[ogr],
               bounds=[(0, None)] * 3)
print("(a)", res.message, " x, y, z =", np.round(res.x, 4), " V =", round(-res.fun, 4))

# (b)
x, y, z, lam = sp.symbols("x y z lambda")
f = x**2 + y**2 + z**2
L = f + lam * (9 - x - 2*y - 2*z)
rown = [sp.diff(L, v) for v in (x, y, z, lam)]
print("(b)", sp.solve(rown, [x, y, z, lam], dict=True))
