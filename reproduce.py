from sympy import *
from sympy.core.cache import clear_cache

x, y, z = symbols('x y z')

clear_cache()
expr = exp(sinh(Piecewise((x, y > x), (y, True)) / z))
# This works fine
print(expr.subs({1: 1.0}))

clear_cache()
x, y, z = symbols('x y z', real=True)
expr = exp(sinh(Piecewise((x, y > x), (y, True)) / z))
# This fails with "PolynomialError: Piecewise generators do not make sense"
print(expr.subs({1: 1.0}))  # error
# Now run it again (isympy...) w/o clearing cache and everything works as expected without error
print(expr.subs({1: 1.0}))
