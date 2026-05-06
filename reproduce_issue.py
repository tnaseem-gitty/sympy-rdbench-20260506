from sympy import symbols, Abs, pi, asin, S, Rational, Lambda, ConditionSet, Contains, Interval, imageset
from sympy.solvers.solveset import solveset_real

x, y, z, n = symbols('x y z n')

# Example 1
result1 = solveset_real(Abs(x) - y, x)
print("Example 1:")
print(result1)
print(result1.subs(y, Rational(1,3)))
print()

# Example 2
result2 = imageset(Lambda(n, 2*n*pi + asin(y)), S.Integers)
print("Example 2:")
print(result2)
print()

# Example 3
result3 = ConditionSet(x, Contains(y, Interval(-1,1)), result2)
print("Example 3:")
print(result3)
print(result3.subs(y, Rational(1,3)))
print(result3.xreplace({y: Rational(1,3)}))
print(result3.subs({y: Rational(1,3)}, simultaneous=True))
print()

# Example 4
result4 = imageset(Lambda(n, 2*n*pi + asin(y)), S.Integers)
print("Example 4:")
print(result4)
print(result4.subs(y, Rational(1,3)))
print(result4.subs(y, z))

print("\nScript completed successfully, no errors.")
