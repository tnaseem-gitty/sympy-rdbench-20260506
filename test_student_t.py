from sympy import S
from sympy.stats import *

def test_student_t():
    print("StudentT CDF test:")
    result = cdf(StudentT("x", 10))(2)
    print(f"Result: {result}")

if __name__ == "__main__":
    test_student_t()
    print("Test completed")
