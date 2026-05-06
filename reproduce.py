import inspect
from sympy import lambdify

print("Single element tuple:")
print(inspect.getsource(lambdify([], tuple([1]))))

print("\nTwo element tuple:")
print(inspect.getsource(lambdify([], tuple([1, 2]))))

print("\nScript completed successfully, no errors.")
