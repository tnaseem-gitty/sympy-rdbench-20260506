import sympy

try:
    print(sympy.Symbol('s').__dict__)
except AttributeError as e:
    print(e)

print(sympy.Symbol('s').__slots__)
