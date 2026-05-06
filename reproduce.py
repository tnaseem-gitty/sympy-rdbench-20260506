from sympy import Poly, Symbol, S

x = Symbol('x')

print("Poly(x)*x:")
print(Poly(x)*x)
print("\nx*Poly(x):")
print(x*Poly(x))
print("\n-2*Poly(x):")
print(-2*Poly(x))
print("\nS(-2)*Poly(x):")
print(S(-2)*Poly(x))
print("\nPoly(x)*S(-2):")
print(Poly(x)*S(-2))

print("\nScript completed successfully, no errors.")

