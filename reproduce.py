from sympy import symbols, I, expand, factor

x, y = symbols('x y')
z = expand((x-1)*(y-1))

print("Expanded form:", z)
print("Factored form:", factor(z))
print("Factored form with extension:", factor(z, extension=[I]))
