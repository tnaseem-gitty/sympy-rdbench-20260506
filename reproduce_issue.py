from sympy.physics.vector import ReferenceFrame, Vector
from sympy import symbols

N = ReferenceFrame('N')
result = sum([N.x, (0 * N.x)])
print(result)

print("Script completed successfully, no errors.")
