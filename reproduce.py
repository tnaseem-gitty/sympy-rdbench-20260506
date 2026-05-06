from sympy import *
from sympy.printing import sstr, print_python

x, y = symbols('x y')

print("Test 1:")
print(sstr(x + S(1)/2, sympy_integers=True))
print(sstr(Eq(x, S(1)/2), sympy_integers=True))

print("\nTest 2:")
print(sstr(Limit(x, x, S(1)/2), sympy_integers=True))

print("\nTest 3:")
print(sstr(Eq(x, y)))
print_python(Eq(x, y))

print("\nScript completed successfully, no errors.")
