from sympy import S, I, Lambda, symbols
from sympy.sets import imageset, Reals

n = symbols('n')
S1 = imageset(Lambda(n, n + (n - 1)*(n + 1)*I), S.Integers)

print(2 in S1)  # Expected: False
print(2 in S1.intersect(Reals))  # Expected: False

S2 = Reals
print(S1.intersect(S2))  # Expected: {-1, 1}
