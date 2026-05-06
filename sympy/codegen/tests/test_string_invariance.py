from sympy.codegen.ast import String
from sympy.testing.pytest import raises

def test_string_invariance():
    s = String('test')
    assert s.func(*s.args) == s
    assert s == String('test')
    assert s != String('other')
    
    # Test that comparison with non-String objects returns NotImplemented
    assert s.__eq__(5) is NotImplemented

    # Test String() without arguments
    empty_string = String()
    assert empty_string.text == ''
    assert empty_string.func(*empty_string.args) == empty_string

    # Test String with non-string argument
    num_string = String(42)
    assert num_string.text == '42'
    assert num_string.func(*num_string.args) == num_string

if __name__ == "__main__":
    test_string_invariance()
    print("All tests passed successfully.")
