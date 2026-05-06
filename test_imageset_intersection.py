from sympy import *

def test_imageset_intersection():
    n = Symbol('n')
    S1 = imageset(Lambda(n, n + (n - 1)*(n + 1)*I), S.Integers)
    print("S1:", S1)
    print("2 in S1:", 2 in S1)
    print("2 in S1.intersect(Reals):", 2 in S1.intersect(Reals))
    
    S2 = Reals
    intersection = S1.intersect(S2)
    print("S1.intersect(S2):", intersection)
    print("Type of intersection:", type(intersection))
    print("Is intersection an Intersection?", isinstance(intersection, Intersection))
    print("Is intersection a FiniteSet?", isinstance(intersection, FiniteSet))
    print("Elements in intersection:")
    if isinstance(intersection, FiniteSet):
        print(intersection)
    else:
        for i in range(-5, 6):
            if i in intersection:
                print(i)

if __name__ == "__main__":
    test_imageset_intersection()
    print("Script completed successfully, no errors.")
