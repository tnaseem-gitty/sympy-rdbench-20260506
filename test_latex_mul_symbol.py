from sympy import symbols, latex
from sympy.printing.latex import LatexPrinter

def test_custom_mul_symbol():
    x, y = symbols('x y')
    expr = 3*x**2*y

    # Test default behavior
    assert latex(expr) == r'3 x^{2} y'

    # Test predefined symbols
    assert latex(expr, mul_symbol='dot') == r'3 \cdot x^{2} \cdot y'
    assert latex(expr, mul_symbol='times') == r'3 \times x^{2} \times y'

    # Test custom symbol
    custom_result = latex(expr, mul_symbol=r'\,')
    print(f"Custom symbol result: {custom_result}")
    assert custom_result == r'3 \, x^{2} \, y'
    print("All tests passed!")

if __name__ == '__main__':
    test_custom_mul_symbol()
