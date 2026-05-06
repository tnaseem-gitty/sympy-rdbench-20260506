from sympy import Mod, lambdify, symbols
import inspect

x, y = symbols('x y')
expr = -Mod(x, y)

f = lambdify([x, y], expr)
print(f(3, 7))
print(inspect.getsource(f))

g = lambdify([x, y], expr, modules=[])
print(g(3, 7))
print(inspect.getsource(g))
