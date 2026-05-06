import unittest
from sympy import symbols, exp, sinh, Piecewise, PolynomialError
from sympy.polys import Poly

class TestPiecewisePoly(unittest.TestCase):
    def test_piecewise_poly(self):
        x, y, z = symbols('x y z', real=True)
        
        # Test case from the original issue
        expr = exp(sinh(Piecewise((x, y > x), (y, True)) / z))
        
        try:
            result = Poly(expr)
            print(f"Poly(expr) result: {result}")
        except PolynomialError as e:
            print(f"PolynomialError: {str(e)}")
        
        # Test case where Piecewise can be evaluated
        expr2 = Piecewise((x, True), (y, False))
        self.assertEqual(Poly(expr2), Poly(x))
        
        # Test case where Piecewise cannot be evaluated
        expr3 = Piecewise((x, y > 0), (y, True))
        with self.assertRaises(PolynomialError) as context:
            Poly(expr3)
        self.assertEqual(str(context.exception), "Cannot create Poly from Piecewise expression")

if __name__ == '__main__':
    unittest.main()
