from sympy import Eq, cos, sin, Symbol, solveset, Reals

n = Symbol('n')
equation = Eq(n*cos(n) - 3*sin(n), 0)
result = solveset(equation, n, domain=Reals)
print(result)
