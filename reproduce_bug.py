from sympy import *

def test_bug():
    n = Symbol('n')
    S1 = imageset(Lambda(n, n + (n - 1)*(n + 1)*I), S.Integers)
    print("S1:", S1)
    print("2 in S1:", 2 in S1)
    print("2 in S1.intersect(Reals):", 2 in S1.intersect(Reals))
    
    S2 = Reals
    print("S1.intersect(S2):", S1.intersect(S2))

if __name__ == "__main__":
    test_bug()
    print("Script completed successfully, no errors.")
