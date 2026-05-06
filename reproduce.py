from sympy import *

x, y = symbols('x y')

print("Test 1:")
print(Mul(x, Max(0, y), evaluate=False).evalf())

print("\nTest 2:")
print(Mul(Max(0, y), x, evaluate=False).evalf())

print("\nScript completed successfully.")
