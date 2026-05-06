from sympy import S
from sympy.stats import *

def test_gamma_inverse():
    print("Gamma Inverse CDF test:")
    result = cdf(GammaInverse("x", S(5)/7, 2))(3)
    print(f"Result: {result}")

if __name__ == "__main__":
    test_gamma_inverse()
    print("Test completed")
