from sympy import *

x = Symbol('x')
e = coth(log(tan(x)))

problematic_values = [2, 3, 5, 6, 8, 9, 11, 12, 13, 15, 18]

for value in problematic_values:
    try:
        result = e.subs(x, value)
        print(f"x = {value}: {result}")
    except NameError as error:
        if str(error) == "name 'cotm' is not defined":
            print(f"NameError occurred for x = {value}: {error}")
        else:
            raise

print("Script completed.")
