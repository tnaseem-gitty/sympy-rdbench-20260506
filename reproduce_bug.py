import sympy as sm

M = sm.eye(6)
print("Original M:")
print(M)

V = 2 * sm.ones(6, 2)
print("\nV:")
print(V)

result = M.col_insert(3, V)
print("\nResult of M.col_insert(3, V):")
print(result)

print("\nSymPy version:", sm.__version__)

print("\nScript completed successfully, no errors.")
