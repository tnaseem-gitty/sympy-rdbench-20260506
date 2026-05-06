import sympy as sy

# Test case 1: Zero rows
M1 = sy.Matrix.zeros(0, 0)
M2 = sy.Matrix.zeros(0, 1)
M3 = sy.Matrix.zeros(0, 2)
M4 = sy.Matrix.zeros(0, 3)
result1 = sy.Matrix.hstack(M1, M2, M3, M4).shape
print("Test case 1 (Zero rows):", result1)

# Test case 2: One row
M1 = sy.Matrix.zeros(1, 0)
M2 = sy.Matrix.zeros(1, 1)
M3 = sy.Matrix.zeros(1, 2)
M4 = sy.Matrix.zeros(1, 3)
result2 = sy.Matrix.hstack(M1, M2, M3, M4).shape
print("Test case 2 (One row):", result2)

print("SymPy version:", sy.__version__)
