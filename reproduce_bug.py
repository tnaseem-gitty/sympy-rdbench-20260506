from sympy import Matrix, ZZ
from sympy.polys.matrices import DomainMatrix
from sympy.matrices.normalforms import hermite_normal_form

def flip(matrix):
    return Matrix(list(reversed(matrix.tolist())))

def print_matrix_info(name, matrix):
    print(f"\n{name}:")
    print(f"Shape: {matrix.shape}")
    print(matrix)

# Reproduce the bug
input_matrix = Matrix([[5, 8, 12], [0, 0, 1]])
print_matrix_info("Input matrix", input_matrix)

flipped_input = flip(input_matrix)
print_matrix_info("Flipped input", flipped_input)

domain_matrix = DomainMatrix.from_Matrix(flipped_input)
print("\nDomain matrix:")
print(f"Shape: {domain_matrix.shape}")
print(domain_matrix)

# Try without D
hnf_result = hermite_normal_form(domain_matrix.to_Matrix())
print_matrix_info("HNF result (without D)", hnf_result)

result = flip(hnf_result)
print_matrix_info("Final result (without D)", result)

# Try with D (using a large value to ensure it's a multiple of det(W))
D = 1000000
hnf_result_with_D = hermite_normal_form(domain_matrix.to_Matrix(), D=D)
print_matrix_info("HNF result (with D)", hnf_result_with_D)

result_with_D = flip(hnf_result_with_D)
print_matrix_info("Final result (with D)", result_with_D)

# Expected result
expected = Matrix([[5, 8, 0], [0, 0, 1]])
print_matrix_info("Expected", expected)

# Check if either result matches the expected output
if result == expected:
    print("\nTest passed: The result (without D) matches the expected output.")
elif result_with_D == expected:
    print("\nTest passed: The result (with D) matches the expected output.")
else:
    print("\nTest failed: Neither result matches the expected output.")
    print("Shapes do not match:") if result.shape != expected.shape and result_with_D.shape != expected.shape else print("Shapes match but values differ:")
    print(f"Result shape (without D): {result.shape}, Result shape (with D): {result_with_D.shape}, Expected shape: {expected.shape}")

print("\nScript completed successfully, no errors.")
