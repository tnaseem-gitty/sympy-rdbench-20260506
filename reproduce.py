from sympy import *
a = MatrixSymbol("a", 2, 2)
z = ZeroMatrix(2, 2)
b = BlockMatrix([[a, z], [z, z]])

print(block_collapse(b * b))
print(b._blockmul(b))
print(block_collapse(b * b * b))
print(b._blockmul(b)._blockmul(b))
