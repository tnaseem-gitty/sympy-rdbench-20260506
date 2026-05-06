from sympy import S
from sympy.stats import *

def test_gamma():
    print("Gamma CDF test:")
    result = cdf(Gamma("x", 0.1, 2))(3)
    print(f"Result: {result}")

if __name__ == "__main__":
    test_gamma()
    print("Test completed")
