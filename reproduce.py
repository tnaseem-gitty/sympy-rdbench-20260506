from sympy import *
from sympy.abc import n, k

p = Product(n + 1 / 2**k, [k, 0, n-1]).doit()
print(simplify(p))
print(p.subs(n, 2))
