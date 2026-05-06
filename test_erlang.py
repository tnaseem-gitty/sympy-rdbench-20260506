from sympy import S
from sympy.stats import *

def test_erlang():
    print("Erlang CDF test:")
    result = cdf(Erlang("x", 1, 1))(1)
    print(f"Result: {result}")

if __name__ == "__main__":
    test_erlang()
    print("Test completed")
