import sympy

# Test scalar (rank-0) array
a = sympy.Array(3)
print("Scalar array:")
print("len(a):", len(a))
print("len(list(a)):", len(list(a)))

# Test higher-rank array
b = sympy.Array([1, 2, 3, 4], (2, 2))
print("\nHigher-rank array:")
print("len(b):", len(b))
print("len(list(b)):", len(list(b)))

print("Script completed successfully, no errors.")
