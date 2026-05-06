from sympy.parsing.latex import parse_latex
from sympy import pretty

latex_expr = r"\frac{\frac{a^3+b}{c}}{\frac{1}{c^2}}"
parsed_expr = parse_latex(latex_expr)

print(f"Parsed expression: {parsed_expr}")
print(f"Pretty printed expression:")
print(pretty(parsed_expr))
print(f"Expected: ((a**3 + b)/c)/(1/(c**2))")
print("Script completed successfully, no errors.")
