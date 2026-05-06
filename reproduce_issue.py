from sympy import Eq, cos, sin, symbols, solveset, Reals
from sympy.sets import ConditionSet

n = symbols('n')

result = Eq(n*cos(n) - 3*sin(n), 0).as_set()
print("Result:", result)

expected_result = ConditionSet(n, Eq(n*cos(n) - 3*sin(n), 0), Reals)
print("Expected result:", expected_result)

print("Are the results equal?", result == expected_result)

print("Script completed successfully, no errors.")
