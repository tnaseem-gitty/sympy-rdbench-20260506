from sympy import *
from sympy.physics.quantum import TensorProduct as tp
from sympy.physics.quantum import tensor_product_simp as tps
from sympy.physics.paulialgebra import Pauli
a = Symbol('a', commutative=False)

print("Test 1:")
t1 = tp(1,1)*tp(1,1)
print(f"t1 = {t1}")
print(f"tps(t1) = {tps(t1)}")
print(f"t1.expand(tensorproduct=True) = {t1.expand(tensorproduct=True)}")
print(f"tps(tp(1,1)*tp(1,a)).subs(a, 1) = {tps(tp(1,1)*tp(1,a)).subs(a, 1)}")

print("\nTest 2:")
t2 = tp(1,Pauli(3))*tp(1,Pauli(3))
print(f"t2 = {t2}")
print(f"tps(t2) = {tps(t2)}")
print(f"t2.expand(tensorproduct=True) = {t2.expand(tensorproduct=True)}")
print(f"tps(tp(1,Pauli(3))*tp(1,a)).subs(a, Pauli(3)) = {tps(tp(1,Pauli(3))*tp(1,a)).subs(a, Pauli(3))}")

print("\nScript completed successfully, no errors.")
