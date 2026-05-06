from sympy import geometry as ge
import sympy

point1 = ge.Point(0,0)
point2 = ge.Point(1,1)

# This line works fine
print(point1 + point2 * sympy.sympify(2.0))

# This line raises an exception
print(point1 + sympy.sympify(2.0) * point2)
