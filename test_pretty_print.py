from sympy import Symbol, pprint, init_printing
from sympy.printing.pretty.pretty import pretty

# Initialize pretty printing
init_printing(use_unicode=True)

# Define symbols
t0 = Symbol('t_0')
t1 = Symbol('t_1')
t2 = Symbol('t_2')
w0 = Symbol('ω_0')

# Create the expression
expr = [-t0 * w0, -t1 * w0, -t2 * w0]

# Print the expression
print("Pretty printed expression:")
pprint(expr)

# Print using the pretty function directly
print("\nUsing pretty function:")
print(pretty(expr))

print("\nScript completed successfully, no errors.")
