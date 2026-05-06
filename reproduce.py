from sympy.physics.vector import ReferenceFrame, Vector
from sympy import symbols

N = ReferenceFrame('N')
print(sum([N.x, (0 * N.x)]))
