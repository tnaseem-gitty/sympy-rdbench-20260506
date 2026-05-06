from sympy import expand, I, symbols
from sympy.polys.polytools import factor_complex

def test_complex_factor():
    x, y = symbols('x y')
    
    # Test case from the original issue
    z = expand((x-1)*(y-1))
    result = factor_complex(z)
    print("Original issue test:")
    print(f"Input: {z}")
    print(f"Factored result: {result}")
    assert str(result) == "(x - 1)*(y - 1)", f"Expected (x - 1)*(y - 1), but got {result}"

    # Additional test cases
    z1 = expand((x-I)*(y-2*I))
    result1 = factor_complex(z1)
    print("\nAdditional test 1:")
    print(f"Input: {z1}")
    print(f"Factored result: {result1}")
    assert str(result1) == "(x - I)*(y - 2*I)", f"Expected (x - I)*(y - 2*I), but got {result1}"

    z2 = expand((x-1+I)*(y-1-I))
    result2 = factor_complex(z2)
    print("\nAdditional test 2:")
    print(f"Input: {z2}")
    print(f"Factored result: {result2}")
    assert str(result2) == "(x - 1 + I)*(y - 1 - I)", f"Expected (x - 1 + I)*(y - 1 - I), but got {result2}"

    print("\nAll tests passed successfully!")

if __name__ == "__main__":
    test_complex_factor()
