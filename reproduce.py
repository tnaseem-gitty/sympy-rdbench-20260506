from sympy import *

A = MatrixSymbol('A', 2, 2)
B = MatrixSymbol('B', 2, 2)

print("String representation:")
print(A - A*B - B)

print("\nPretty print representation:")
pprint(A - A*B - B)

print("\nLaTeX representation:")
print(latex(A - A*B - B))

print("\nScript completed successfully, no errors.")
