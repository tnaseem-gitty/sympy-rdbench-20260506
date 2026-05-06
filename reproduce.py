from sympy import *
from sympy.physics.quantum import TensorProduct as tp
from sympy.physics.quantum import tensor_product_simp as tps
from sympy.physics.paulialgebra import Pauli
a = Symbol('a', commutative=False)

t1 = tp(1,1)*tp(1,1)
print(t1)
print(tps(t1))
print(t1.expand(tensorproduct=True))
print(tps(tp(1,1)*tp(1,a)).subs(a, 1))

t2 = tp(1,Pauli(3))*tp(1,Pauli(3))
print(t2)
print(tps(t2))
print(t2.expand(tensorproduct=True))
print(tps(tp(1,Pauli(3))*tp(1,a)).subs(a, Pauli(3)))
