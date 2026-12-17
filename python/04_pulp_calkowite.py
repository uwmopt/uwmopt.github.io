"""
Przykład 4. Programowanie całkowitoliczbowe w PuLP (solwer CBC,
metoda podziału i ograniczeń z odcięciami).

(a) z = 2x1 + 3x2 -> max, x1 + 2x2 <= 12, 5x1 + 5x2 <= 39, x1, x2 całkowite >= 0
(b) wybór projektów (zmienne binarne): koszty 4, 3, 5, 2, 6, zyski 7, 5, 9, 3, 10,
    budżet 12; z projektów 1, 2, 3 co najwyżej dwa; projekt 4 tylko razem z 1;
    projekty 2 i 5 wykluczają się.
"""
import pulp

# (a)
m = pulp.LpProblem("PC", pulp.LpMaximize)
x1 = pulp.LpVariable("x1", lowBound=0, cat="Integer")
x2 = pulp.LpVariable("x2", lowBound=0, cat="Integer")
m += 2 * x1 + 3 * x2
m += x1 + 2 * x2 <= 12
m += 5 * x1 + 5 * x2 <= 39
m.solve(pulp.PULP_CBC_CMD(msg=False))
print("(a)", pulp.LpStatus[m.status], x1.value(), x2.value(), pulp.value(m.objective))

# (b)
koszt = [4, 3, 5, 2, 6]
zysk = [7, 5, 9, 3, 10]
m = pulp.LpProblem("Projekty", pulp.LpMaximize)
y = [pulp.LpVariable(f"y{j+1}", cat="Binary") for j in range(5)]
m += pulp.lpSum(zysk[j] * y[j] for j in range(5))
m += pulp.lpSum(koszt[j] * y[j] for j in range(5)) <= 12, "budzet"
m += y[0] + y[1] + y[2] <= 2, "co_najwyzej_dwa"
m += y[3] <= y[0], "4_tylko_z_1"
m += y[1] + y[4] <= 1, "2_albo_5"
m.solve(pulp.PULP_CBC_CMD(msg=False))
print("(b) wybrane projekty:", [j + 1 for j in range(5) if y[j].value() > 0.5],
      " zysk =", pulp.value(m.objective))
