from sympy import Rational

print("Testing Rational('0.5', '100'):")
result1 = Rational('0.5', '100')
print(result1)

print("\nTesting Rational(0.5, 100):")
result2 = Rational(0.5, 100)
print(result2)

print("\nChecking if results are equal:")
print(result1 == result2)

print("\nScript completed successfully, no errors.")
