from sympy import Rational

# Reproducing the issue
r1 = Rational('0.5', '100')
r2 = Rational(0.5, 100)

print(f"Rational('0.5', '100') = {r1}")
print(f"Rational(0.5, 100) = {r2}")
