from sympy import srepr
from sympy.abc import x, y

print("List representation:")
print(srepr([x,y]))

print("\nTuple representation:")
print(srepr((x,y)))

print("\nSet representation:")
print(srepr({x, y}))

print("\nDict representation:")
print(srepr({x: y}))

print("\nScript completed successfully, no errors.")
