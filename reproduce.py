from sympy import I, simplify

e = -2*I + (1 + I)**2
print("e =", e)
print("e.is_zero =", e.is_zero)
print("simplify(e).is_zero =", simplify(e).is_zero)

print("\nScript completed successfully, no errors.")
