from sympy import S
from sympy.stats import cdf, Dagum

def test_dagum_cdf():
    X = Dagum('X', S(1)/3, S(1)/5, 2)
    result = cdf(X)(3)
    print(f"Dagum CDF test result: {result}")
    # We expect the result to be a symbolic expression, not an unevaluated integral
    if 'Integral' not in str(result):
        print("Test passed: CDF is not an unevaluated integral")
    else:
        print("Test failed: CDF is still an unevaluated integral")

if __name__ == "__main__":
    test_dagum_cdf()
