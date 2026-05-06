from sympy import symbols, Min, Max, pycode

a, b = symbols("a b")
c = Min(a,b)
d = Max(a,b)
print("Min result:")
print(pycode(c))
print("\nMax result:")
print(pycode(d))

print("\nScript completed successfully, no errors.")
