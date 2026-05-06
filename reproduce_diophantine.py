from sympy import symbols, diophantine

m, n = symbols('m n')

print("Case 1: syms=(m,n)")
result1 = diophantine(n**4 + m**4 - 2**4 - 3**4, syms=(m,n), permute=True)
print(result1)

print("\nCase 2: syms=(n,m)")
result2 = diophantine(n**4 + m**4 - 2**4 - 3**4, syms=(n,m), permute=True)
print(result2)

print("\nScript completed successfully, no errors.")
