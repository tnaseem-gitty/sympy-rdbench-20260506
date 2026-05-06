from sympy import *
from sympy.core.cache import clear_cache

def test_case(real_symbols=False):
    clear_cache()
    if real_symbols:
        x, y, z = symbols('x y z', real=True)
    else:
        x, y, z = symbols('x y z')
    
    expr = exp(sinh(Piecewise((x, y > x), (y, True)) / z))
    
    try:
        result = expr.subs({1: 1.0})
        print(f"{'Real' if real_symbols else 'Non-real'} symbols: Substitution successful")
    except Exception as e:
        print(f"{'Real' if real_symbols else 'Non-real'} symbols: Error - {type(e).__name__}: {str(e)}")

print("Testing with non-real symbols:")
test_case(False)

print("\nTesting with real symbols:")
test_case(True)

print("\nTesting with real symbols again (without clearing cache):")
test_case(True)

print("\nScript completed successfully.")
