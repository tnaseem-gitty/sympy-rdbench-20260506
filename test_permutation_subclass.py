from sympy.combinatorics.permutations import Permutation

class CustomPermutation(Permutation):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.custom_attribute = "Custom"

    def custom_method(self):
        return f"Custom method: {self.array_form}"

def test_custom_permutation():
    cp = CustomPermutation([1, 0, 2, 3])
    assert isinstance(cp, CustomPermutation)
    assert isinstance(cp, Permutation)
    assert cp.array_form == [1, 0, 2, 3]
    assert cp.custom_attribute == "Custom"
    assert cp.custom_method() == "Custom method: [1, 0, 2, 3]"

if __name__ == "__main__":
    test_custom_permutation()
    print("All tests passed successfully.")
