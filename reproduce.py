from sympy import Subs, latex
from sympy.abc import x, y

expr = 3*Subs(-x+y, (x,), (1,))

print("Expression:")
print(expr)

print("\nLaTeX representation:")
print(latex(expr))

print("\nLaTeX representation (second time):")
print(latex(expr))

print("\nScript completed successfully, no errors.")
