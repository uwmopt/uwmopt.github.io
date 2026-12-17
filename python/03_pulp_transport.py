"""
Przykład 3. Zagadnienie transportowe w PuLP.

Trzech dostawców (podaż 50, 70, 30), czterech odbiorców (popyt 40, 60, 30, 30).
Łączna podaż 150 < łączny popyt 160: zadanie niezbilansowane.
Nie trzeba dodawać fikcyjnego dostawcy: warunki popytu zapisujemy jako "<=".

Instalacja:  pip install "pulp<4"
(wersja 4.x ma zupełnie nowy sposób tworzenia zmiennych i nie działa
 z przykładami z większości podręczników i stron internetowych)
"""
import pulp

podaz = {"A1": 50, "A2": 70, "A3": 30}
popyt = {"B1": 40, "B2": 60, "B3": 30, "B4": 30}
koszt = {"A1": {"B1": 4, "B2": 6, "B3": 9, "B4": 5},
         "A2": {"B1": 7, "B2": 3, "B3": 4, "B4": 8},
         "A3": {"B1": 5, "B2": 8, "B3": 6, "B4": 2}}

model = pulp.LpProblem("Transport", pulp.LpMinimize)
x = pulp.LpVariable.dicts("x", (podaz, popyt), lowBound=0)

model += pulp.lpSum(koszt[i][j] * x[i][j] for i in podaz for j in popyt)
for i in podaz:                      # cała podaż musi być wywieziona
    model += pulp.lpSum(x[i][j] for j in popyt) == podaz[i], f"podaz_{i}"
for j in popyt:                      # popytu nie da się w pełni pokryć
    model += pulp.lpSum(x[i][j] for i in podaz) <= popyt[j], f"popyt_{j}"

model.solve(pulp.PULP_CBC_CMD(msg=False))
print("Status:", pulp.LpStatus[model.status])
for i in podaz:
    print(i, [x[i][j].value() for j in popyt])
print("Koszt całkowity:", pulp.value(model.objective))
for j in popyt:
    niedobor = popyt[j] - sum(x[i][j].value() for i in podaz)
    if niedobor > 0:
        print(f"Odbiorca {j} nie otrzyma {niedobor:g} jednostek")
