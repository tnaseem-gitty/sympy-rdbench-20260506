from sympy import symbols, sqf_list

x = symbols('x')

# Test case 1
expr1 = (x**2 + 1) * (x - 1)**2 * (x - 2)**3 * (x - 3)**3
result1 = sqf_list(expr1)
print("Test case 1:")
print(f"Input: {expr1}")
print(f"Output: {result1}")
print()

# Test case 2
expr2 = x**5 - 2*x**4 - 2*x**3 + 4*x**2 + x - 2
result2 = sqf_list(expr2)
print("Test case 2:")
print(f"Input: {expr2}")
print(f"Output: {result2}")

print("\nScript completed successfully, no errors.")
