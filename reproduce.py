from sympy import Eq, rf, S, symbols
from sympy.utilities.lambdify import lambdify
import inspect

x = symbols('x')
eqn = Eq(rf(18, x), 77 + S(1)/3)
f = lambdify(x, eqn.lhs - eqn.rhs, 'mpmath')
print(inspect.getsource(f))
