from sympy import symbols, Max
from sympy.printing.mathematica import mathematica_code

x = symbols('x')
print(mathematica_code(Max(x, 2)))
