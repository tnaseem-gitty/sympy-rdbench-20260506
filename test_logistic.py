from sympy import S
from sympy.stats import *

def test_logistic():
    print("Logistic CDF test:")
    result = cdf(Logistic("x", 1, S(1)/10))(2)
    print(f"Result: {result}")

if __name__ == "__main__":
    test_logistic()
    print("Test completed")
