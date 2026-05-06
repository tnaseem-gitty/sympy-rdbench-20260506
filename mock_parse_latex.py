import sympy

def mock_parse_latex(expression):
    # Simulate the expected behavior for the given LaTeX expression
    lh = sympy.Add(sympy.Pow(sympy.Symbol('a'), 3), sympy.Symbol('b'))
    rh = sympy.Symbol('c')
    numerator = sympy.Mul(lh, sympy.Pow(rh, -1, evaluate=False), evaluate=False)
    denominator = sympy.Pow(sympy.Symbol('c'), 2)
    return sympy.Mul(numerator, sympy.Pow(sympy.Pow(denominator, -1, evaluate=False), -1, evaluate=False), evaluate=False)

expression = "\\frac{\\frac{a^3+b}{c}}{\\frac{1}{c^2}}"
parsed_expression = mock_parse_latex(expression)
print(parsed_expression)
