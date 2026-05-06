from sympy import S
from sympy.stats import cdf, Arcsin

def test_arcsin_cdf():
    X = Arcsin('X', 0, 3)
    result = cdf(X)(1)
    print(f"Arcsin CDF test result: {result}")
    # We expect the result to be a symbolic expression, not an unevaluated integral
    if 'Integral' not in str(result):
        print("Test passed: CDF is not an unevaluated integral")
    else:
        print("Test failed: CDF is still an unevaluated integral")

if __name__ == "__main__":
    test_arcsin_cdf()
