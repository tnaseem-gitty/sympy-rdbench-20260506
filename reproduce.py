from sympy import FiniteSet, Interval, Symbol

x = Symbol('x')
y = Symbol('y')
a = FiniteSet(x, y, 2)
b = Interval(-10, 10)
result = a - b
print(result)
