from sympy.sets.sets import FiniteSet, ProductSet
from sympy.core.relational import Eq

a = FiniteSet(1, 2)
b = ProductSet(a, a)
c = FiniteSet((1, 1), (1, 2), (2, 1), (2, 2))

print(b.intersection(c) == c.intersection(b))
print(b.is_subset(c))
print(c.is_subset(b))

try:
    print(Eq(b, c).simplify())
except AttributeError as e:
    print(f"Error: {e}")

print(b.rewrite(FiniteSet))
from sympy.core.relational import Eq

a = FiniteSet(1, 2)
b = ProductSet(a, a)
c = FiniteSet((1, 1), (1, 2), (2, 1), (2, 2))

print(b.intersection(c) == c.intersection(b))
print(b.is_subset(c))
print(c.is_subset(b))

try:
    print(Eq(b, c).simplify())
except AttributeError as e:
    print(f"Error: {e}")

print(b.rewrite(FiniteSet))
from sympy.core.relational import Eq

a = FiniteSet(1, 2)
b = ProductSet(a, a)
c = FiniteSet((1, 1), (1, 2), (2, 1), (2, 2))

print(b.intersection(c) == c.intersection(b))
print(b.is_subset(c))
print(c.is_subset(b))

try:
    print(Eq(b, c).simplify())
except AttributeError as e:
    print(f"Error: {e}")

print(b.rewrite(FiniteSet))

a = FiniteSet(1, 2)
b = ProductSet(a, a)
c = FiniteSet((1, 1), (1, 2), (2, 1), (2, 2))

print(b.intersection(c) == c.intersection(b))
print(b.is_subset(c))
print(c.is_subset(b))

try:
    print(Eq(b, c).simplify())
except AttributeError as e:
    print(f"Error: {e}")

print(b.rewrite(FiniteSet))
