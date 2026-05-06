from sympy import S
from sympy.stats import *

def test_arcsin():
    print("Arcsin CDF test:")
    result = cdf(Arcsin("x", 0, 3))(1)
    print(f"Result: {result}")

if __name__ == "__main__":
    test_arcsin()
    print("Test completed")
