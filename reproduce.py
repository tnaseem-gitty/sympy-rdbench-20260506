from sympy.parsing.sympy_parser import parse_expr
from sympy import Lt

print("Test 1 (Original issue):")
result = parse_expr('1 < 2', evaluate=False)
print(result)
print(type(result))

print("\nTest 2 (Expected behavior):")
expected = Lt(1, 2, evaluate=False)
print(expected)
print(type(expected))

print("\nAre they equal?")
print(result == expected)

print("\nTest 3 (Another test case):")
result2 = parse_expr('x < y', evaluate=False)
print(result2)
print(type(result2))

print("\nTest 4 (Non-relational expression):")
result3 = parse_expr('1 + 2', evaluate=False)
print(result3)
print(type(result3))
