import signal
from sympy import S
from sympy.stats import *
import multiprocessing
import time

def test_arcsin():
    print("Arcsin CDF test:")
    return cdf(Arcsin("x", 0, 3))(1)

def test_dagum():
    print("Dagum CDF test:")
    return cdf(Dagum("x", S(1)/3, S(1)/5, 2))(3)

def test_erlang():
    print("Erlang CDF test:")
    return cdf(Erlang("x", 1, 1))(1)

def test_frechet():
    print("Frechet CDF test:")
    return cdf(Frechet("x", S(4)/3, 1, 2))(3)

def test_gamma():
    print("Gamma CDF test:")
    return cdf(Gamma("x", 0.1, 2))(3)

def test_gamma_inverse():
    print("Gamma Inverse CDF test:")
    return cdf(GammaInverse("x", S(5)/7, 2))(3)

def test_kumaraswamy():
    print("Kumaraswamy CDF test:")
    return cdf(Kumaraswamy("x", S(1)/123, 5))(S(1)/3)

def test_laplace():
    print("Laplace CDF test:")
    return cdf(Laplace("x", 2, 3))(5)

def test_logistic():
    print("Logistic CDF test:")
    return cdf(Logistic("x", 1, 0.1))(2)

def test_nakagami():
    print("Nakagami CDF test:")
    return cdf(Nakagami("x", S(7)/3, 1))(2)

def test_student_t():
    print("Student T CDF test:")
    return cdf(StudentT("x", 10))(2)

def test_uniform_sum():
    print("Uniform Sum CDF test:")
    return cdf(UniformSum("x", 5))(2)

def run_test(test_func):
    try:
        result = test_func()
        return f"{test_func.__name__}: Success - Result: {result}"
    except Exception as e:
        return f"{test_func.__name__}: Failed - Error: {str(e)}"

if __name__ == "__main__":
    tests = [
        test_arcsin, test_dagum, test_erlang, test_frechet, test_gamma,
        test_gamma_inverse, test_kumaraswamy, test_laplace, test_logistic,
        test_nakagami, test_student_t, test_uniform_sum
    ]

    pool = multiprocessing.Pool(processes=len(tests))
    results = []

    for test in tests:
        result = pool.apply_async(run_test, (test,))
        results.append(result)

    pool.close()

    timeout = 60  # Set a 60-second timeout for all tests combined
    start_time = time.time()

    while time.time() - start_time < timeout and not all(result.ready() for result in results):
        time.sleep(0.1)

    for result in results:
        if result.ready():
            print(result.get())
        else:
            print(f"Test timed out: {result._job}")

    pool.terminate()
    pool.join()

    print("\nAll tests completed")
