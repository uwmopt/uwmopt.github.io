"""
Przykład 6. Gra macierzowa sprowadzona do programowania liniowego
("wojna sklepów", macierz wypłat gracza A, 3 x 2).

Gracz A: v -> max,  sum_i a_ij p_i >= v (j = 1, ..., n),  sum_i p_i = 1,  p >= 0.
Zmienna v może mieć dowolny znak.
"""
import numpy as np
from scipy.optimize import linprog

A = np.array([[70, 30],
              [40, 35],
              [35, 65]])
m, n = A.shape

# zmienne: p_1, ..., p_m, v ;  minimalizujemy -v
c = np.r_[np.zeros(m), -1]
A_ub = np.c_[-A.T, np.ones(n)]          # v - sum_i a_ij p_i <= 0
b_ub = np.zeros(n)
A_eq = np.r_[np.ones(m), 0].reshape(1, -1)
b_eq = [1]
bounds = [(0, None)] * m + [(None, None)]
res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method="highs")
p, v = res.x[:m], res.x[m]
print("strategia gracza A:", np.round(p, 4), " wartość gry v =", round(v, 4))
# Strategia gracza B: ceny dualne ograniczeń A_ub (ze znakiem minus)
print("strategia gracza B:", np.round(-res.ineqlin.marginals, 4))
