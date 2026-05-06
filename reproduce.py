from sympy.parsing.sympy_parser import parse_expr
from sympy import Lt

result = parse_expr('1 < 2', evaluate=False)
print(result)
