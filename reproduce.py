from sympy import *
from sympy.abc import a

def f(n):
    matrix = Matrix([[i + a*j for i in range(n)] for j in range(n)])
    print(f"Matrix({n}x{n}):")
    print(matrix)
    print("Contains symbolic elements:", any(isinstance(e, Symbol) for e in matrix))
    return det(matrix)

for n in range(1, 7):
    print(f"\nf({n}):")
    result = f(n)
    print("Result:", result)

print("\nScript completed successfully, no errors.")
