import sympy as sm

M = sm.eye(6)
print("Original M:")
print(M)
print("Type of M:", type(M))
print("Shape of M:", M.shape)

V = 2 * sm.ones(6, 2)
print("\nV:")
print(V)
print("Type of V:", type(V))
print("Shape of V:", V.shape)

result = M.col_insert(3, V)
print("\nResult of M.col_insert(3, V):")
print(result)
print("Type of result:", type(result))
print("Shape of result:", result.shape)

print("\nDebug: Checking individual elements of result:")
for i in range(result.rows):
    for j in range(result.cols):
        print(f"result[{i},{j}] = {result[i,j]}")

# Check if the identity matrix part is preserved correctly
for i in range(6):
    for j in range(6):
        if i == j:
            assert result[i, j if j < 3 else j + 2] == 1, f"Identity not preserved at [{i}, {j if j < 3 else j + 2}]"
        else:
            assert result[i, j if j < 3 else j + 2] == 0, f"Non-zero value at [{i}, {j if j < 3 else j + 2}]"

print("\nAll assertions passed. The identity matrix part is preserved correctly.")

print("\nSymPy version:", sm.__version__)
