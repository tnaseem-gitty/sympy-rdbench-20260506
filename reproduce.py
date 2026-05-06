from sympy.geometry import Point

p1 = Point(2, 0)
p2 = Point(1, 0, 2)

distance = p1.distance(p2)
print(f"Calculated distance: {distance}")
print(f"Expected distance: {(5**0.5)}")
print(f"Are they equal? {abs(distance - (5**0.5)) < 1e-10}")
