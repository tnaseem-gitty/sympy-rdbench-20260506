import unittest
import os
import sys
import inspect

os.chdir('/sympy__sympy')
test_file = 'sympy/core/tests/test_basic.py'

print(f"Current working directory: {os.getcwd()}")
print(f"Test file path: {os.path.abspath(test_file)}")
print(f"Test file exists: {os.path.exists(test_file)}")

if os.path.exists(test_file):
    with open(test_file, 'r') as f:
        print(f"First 10 lines of {test_file}:")
        for i, line in enumerate(f):
            if i < 10:
                print(line.strip())
            else:
                break

sys.path.append(os.getcwd())
from sympy.core.tests import test_basic

# Find test functions
test_functions = [
    func for name, func in inspect.getmembers(test_basic)
    if name.startswith('test_') and callable(func)
]

print(f"Found {len(test_functions)} test functions")
for func in test_functions:
    print(func.__name__)

# Create a test suite with these functions
suite = unittest.TestSuite()
for func in test_functions:
    suite.addTest(unittest.FunctionTestCase(func))

# Run the tests
result = unittest.TextTestRunner(verbosity=2).run(suite)
print(f"Tests completed. Ran {result.testsRun} tests.")
print(f"Failures: {len(result.failures)}, Errors: {len(result.errors)}")
