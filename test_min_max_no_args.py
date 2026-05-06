from sympy.functions.elementary.miscellaneous import Min, Max
from sympy import S, oo

def test_min_max_no_args():
    print("Min() =", Min())
    print("Max() =", Max())
    print("type(Min()) =", type(Min()))
    print("type(Max()) =", type(Max()))
    print("Min.__new__ =", Min.__new__)
    print("Max.__new__ =", Max.__new__)
    print("S.NegativeInfinity =", S.NegativeInfinity)
    print("S.Infinity =", S.Infinity)
    assert Min() == S.NegativeInfinity
    assert Max() == S.Infinity

def test_min_max_with_args():
    assert Min(1, 2, 3) == 1
    assert Max(1, 2, 3) == 3

def test_min_max_symbolic():
    from sympy import Symbol
    x = Symbol('x')
    assert Min(x) == x
    assert Max(x) == x

print("Running tests...")
test_min_max_no_args()
test_min_max_with_args()
test_min_max_symbolic()
print("All tests passed successfully!")
