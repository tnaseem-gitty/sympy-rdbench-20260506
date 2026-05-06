from sympy.combinatorics.permutations import Permutation

class CustomPermutation(Permutation):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.custom_attribute = "Custom"

    def custom_method(self):
        return f"Custom method: {self.array_form}"

def test_permutation():
    p = Permutation([1, 0, 2, 3])
    assert p.array_form == [1, 0, 2, 3]
    print("Basic Permutation test passed")

def test_custom_permutation():
    cp = CustomPermutation([1, 0, 2, 3])
    assert isinstance(cp, CustomPermutation)
    assert isinstance(cp, Permutation)
    assert cp.array_form == [1, 0, 2, 3]
    assert cp.custom_attribute == "Custom"
    assert cp.custom_method() == "Custom method: [1, 0, 2, 3]"
    print("Custom Permutation test passed")

if __name__ == "__main__":
    test_permutation()
    test_custom_permutation()
    print("All tests passed successfully.")
