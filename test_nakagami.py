from sympy import S
from sympy.stats import *

def test_nakagami():
    print("Nakagami CDF test:")
    result = cdf(Nakagami("x", S(7)/3, 1))(2)
    print(f"Result: {result}")

if __name__ == "__main__":
    test_nakagami()
    print("Test completed")
