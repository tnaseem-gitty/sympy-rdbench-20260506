from sympy import symbols, Max
from sympy.printing.mathematica import mathematica_code

x = symbols('x')
expr = Max(x, 2)
print(f"Expression type: {type(expr)}")
print(f"Expression: {expr}")
result = mathematica_code(expr)
print(f"Result: {result}")
print("Expected: 'Max[x,2]'")
print("Script completed successfully, no errors.")
