"""
Przykład 5. Pyomo: model zapisany w języku modelowania, solwer osobno.

Instalacja:  pip install pyomo highspy
(highspy to solwer HiGHS; nie trzeba osobno instalować GLPK)
"""
from pyomo.environ import (ConcreteModel, Var, Objective, Constraint, SolverFactory,
                           NonNegativeReals, NonNegativeIntegers, maximize, minimize, value)

# (a) zadanie liniowe z przykładu 1
model = ConcreteModel()
model.x = Var(domain=NonNegativeReals)
model.y = Var(domain=NonNegativeReals)
model.zysk = Objective(expr=40 * model.x + 30 * model.y, sense=maximize)
model.popyt = Constraint(expr=model.x <= 40)
model.pracaA = Constraint(expr=model.x + model.y <= 80)
model.pracaB = Constraint(expr=2 * model.x + model.y <= 100)

solver = SolverFactory("appsi_highs")      # albo SolverFactory("glpk"), jeśli jest GLPK
solver.solve(model)
print("(a) x =", value(model.x), " y =", value(model.y), " zysk =", value(model.zysk))

# (b) najmniejsza liczba monet o łącznej wartości 83 gr
monety = {"1 gr": 1, "2 gr": 2, "5 gr": 5, "10 gr": 10, "20 gr": 20, "50 gr": 50}
m = ConcreteModel()
m.x = Var(list(monety), domain=NonNegativeIntegers)
m.liczba = Objective(expr=sum(m.x[k] for k in monety), sense=minimize)
m.kwota = Constraint(expr=sum(monety[k] * m.x[k] for k in monety) == 83)
solver.solve(m)
print("(b)", {k: round(value(m.x[k])) for k in monety if value(m.x[k]) > 0.5},
      " liczba monet =", round(value(m.liczba)))
