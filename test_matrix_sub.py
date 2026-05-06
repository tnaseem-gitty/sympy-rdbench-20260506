from sympy import *

def test_matrix_subtraction():
    A = MatrixSymbol('A', 2, 2)
    B = MatrixSymbol('B', 2, 2)
    
    result = A - A*B - B
    
    print("String representation:")
    print(str(result))
    
    print("\nPretty print representation:")
    print(pretty(result))
    
    print("\nLaTeX representation:")
    print(latex(result))

if __name__ == "__main__":
    test_matrix_subtraction()
    print("\nTest completed successfully.")
