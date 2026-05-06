from sympy import S
from sympy.stats import *

def test_laplace():
    print("Laplace CDF test:")
    result = cdf(Laplace("x", 2, 3))(5)
    print(f"Result: {result}")

if __name__ == "__main__":
    test_laplace()
    print("Test completed")
