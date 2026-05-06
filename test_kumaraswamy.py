from sympy import S
from sympy.stats import *

def test_kumaraswamy():
    print("Kumaraswamy CDF test:")
    result = cdf(Kumaraswamy("x", S(1)/123, 5))(S(1)/3)
    print(f"Result: {result}")

if __name__ == "__main__":
    test_kumaraswamy()
    print("Test completed")
