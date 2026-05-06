from sympy import S
from sympy.stats import *

def test_uniform_sum():
    print("UniformSum CDF test:")
    result = cdf(UniformSum("x", 5))(2)
    print(f"Result: {result}")

if __name__ == "__main__":
    test_uniform_sum()
    print("Test completed")
