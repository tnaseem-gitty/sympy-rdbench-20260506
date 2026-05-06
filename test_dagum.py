from sympy import S
from sympy.stats import *

def test_dagum():
    print("Dagum CDF test:")
    result = cdf(Dagum("x", S(1)/3, S(1)/5, 2))(3)
    print(f"Result: {result}")

if __name__ == "__main__":
    test_dagum()
    print("Test completed")
