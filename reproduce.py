from sympy.parsing.latex import parse_latex

expression = "\\frac{\\frac{a^3+b}{c}}{\\frac{1}{c^2}}"
parsed_expression = parse_latex(expression)
print(parsed_expression)
