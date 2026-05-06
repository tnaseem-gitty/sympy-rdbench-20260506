from sympy import FiniteSet, Interval, Complement, symbols, init_printing

init_printing()

x, y = symbols('x y')
a = FiniteSet(x, y, 2)
b = Interval(-10, 10)
result = Complement(a, b)
print(f"Result: {result}")
print(f"Expected: {{x, y}} \\ [-10, 10]")
print("Script completed successfully, no errors.")
