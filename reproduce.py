from sympy.physics.quantum.dagger import Dagger
from sympy.physics.quantum.operator import Operator, IdentityOperator

A = Operator('A')
Identity = IdentityOperator()

print("A * Identity:")
print(A * Identity)

print("\nIdentity * A:")
print(Identity * A)

B = Dagger(A)
print("\nB * Identity:")
print(B * Identity)

print("\nIdentity * B:")
print(Identity * B)

C = Operator('C')
D = B * C

print("\nD * Identity:")
print(D * Identity)

print("\nIdentity * D:")
print(Identity * D)

print("\nScript completed successfully, no errors.")
