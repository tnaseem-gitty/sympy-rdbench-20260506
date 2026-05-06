import sympy
print('Sympy version: ', sympy.__version__)

from sympy import *
x = symbols('x')
q = Quaternion(cos(x/2), sin(x/2), 0, 0)
result = trigsimp(q.to_rotation_matrix())
print("Resulting rotation matrix:")
print(result)

print("Script completed successfully, no errors.")
