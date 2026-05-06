from sympy.combinatorics import DihedralGroup, PermutationGroup, Permutation

def test_sylow_subgroup(n):
    G = DihedralGroup(n)
    try:
        S2 = G.sylow_subgroup(p=2)
        print(f"Sylow 2-subgroup for D{n} found successfully.")
    except Exception as e:
        print(f"Error for D{n}: {str(e)}")

test_sylow_subgroup(18)
test_sylow_subgroup(2*25)

print("If you see this, all tests completed.")
