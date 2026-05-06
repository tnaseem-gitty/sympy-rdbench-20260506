from sympy import polylog, Rational, expand_func, nsimplify, pi, log, exp_polar, I, diff, symbols

def test_polylog():
    print("Testing polylog(2, Rational(1,2)):")
    result = polylog(2, Rational(1,2))
    print(result)
    print(result.expand(func=True))
    
    print("\nTesting nsimplify of expanded polylog:")
    expanded = expand_func(polylog(2, Rational(1,2))).evalf()
    simplified = nsimplify(expanded, [pi**2, log(2)**2])
    print(simplified)
    
    print("\nTesting expansion of polylog(1, z):")
    z = symbols('z')
    expanded_polylog = expand_func(polylog(1, z))
    print(expanded_polylog)
    
    print("\nTesting derivative equality:")
    derivative_diff = expand_func(diff(polylog(1, z) + log(1 - z), z))
    print(f"Derivative difference: {derivative_diff}")
    
    print("\nTesting derivative with expand_func:")
    derivative_expand = expand_func(diff(polylog(1, z) - expand_func(polylog(1, z)), z))
    print(f"Derivative with expand_func: {derivative_expand}")

if __name__ == "__main__":
    test_polylog()
    print("Script completed successfully, no errors.")
