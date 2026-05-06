from sympy import Mul, Max, symbols

x, y = symbols('x y')

print(Mul(x, Max(0, y), evaluate=False).evalf())
print(Mul(Max(0, y), x, evaluate=False).evalf())
