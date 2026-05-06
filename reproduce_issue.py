from sympy import geometry as ge
import sympy

point1 = ge.Point(0,0)
point2 = ge.Point(1,1)

print("Test 1:")
try:
    result = point1 + point2 * sympy.sympify(2.0)
    print("Success:", result)
except Exception as e:
    print("Error:", str(e))

print("\nTest 2:")
try:
    result = point1 + sympy.sympify(2.0) * point2
    print("Success:", result)
except Exception as e:
    print("Error:", str(e))

print("\nScript completed.")
