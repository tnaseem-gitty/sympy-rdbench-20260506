from sympy import expand, factor, I, symbols

x, y = symbols('x y')

z = expand((x-1)*(y-1))
print("Expanded expression:", z)

factored = factor(z)
print("Factored without extension:", factored)

factored_with_extension = factor(z, extension=[I])
print("Factored with extension=[I]:", factored_with_extension)

print("Script completed successfully, no errors.")
