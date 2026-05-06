from sympy import S
from sympy.stats import *

def test_frechet():
    print("Frechet CDF test:")
    result = cdf(Frechet("x", S(4)/3, 1, 2))(3)
    print(f"Result: {result}")

if __name__ == "__main__":
    test_frechet()
    print("Test completed")
