from sympy import Eq, S, rf, lambdify, Float, nsolve, Symbol
import inspect

x = Symbol('x')
eqn = Eq(rf(18,x), 77 + S(1)/3)
f = lambdify(x, eqn.lhs - eqn.rhs, 'mpmath')

print("Lambdified function source:")
print(inspect.getsource(f))

print("\nNsolve result:")
x0 = nsolve(eqn, Float('1.5', 64), prec=64)
print(x0)

print("\nEvaluated result:")
print(rf(18, x0).evalf(64))

print("\nScript completed successfully, no errors.")
