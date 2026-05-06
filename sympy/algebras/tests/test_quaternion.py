from sympy.algebras.quaternion import Quaternion
from sympy import symbols, re, im, Add, Mul, I, Abs
from sympy import cos, sin, sqrt, conjugate, exp, log, acos, E, pi
from sympy import Matrix
from sympy import diff, integrate, trigsimp
from sympy import S, Rational
import unittest
from sympy.utilities.pytest import raises

x, y, z, w = symbols("x y z w")

class TestQuaternion(unittest.TestCase):
    def setUp(self):
        self.x, self.y, self.z, self.w = symbols("x y z w")
    def test_quaternion_construction(self):
        q = Quaternion(self.x, self.y, self.z, self.w)
        self.assertEqual(q + q, Quaternion(2*self.x, 2*self.y, 2*self.z, 2*self.w))

        q2 = Quaternion.from_axis_angle((sqrt(3)/3, sqrt(3)/3, sqrt(3)/3), 2*pi/3)
        self.assertEqual(q2, Quaternion(Rational(1/2), Rational(1/2),
                                Rational(1/2), Rational(1,2)))

        M = Matrix([[cos(self.x), -sin(self.x), 0], [sin(self.x), cos(self.x), 0], [0, 0, 1]])
        q3 = trigsimp(Quaternion.from_rotation_matrix(M))
        self.assertEqual(q3, Quaternion(sqrt(2)*sqrt(cos(self.x) + 1)/2, 0, 0, sqrt(-2*cos(self.x) + 2)/2))

    def test_quaternion_complex_real_addition(self):
        a = symbols("a", complex=True)
        b = symbols("b", real=True)
        c = symbols("c", commutative=False)

        q = Quaternion(self.x, self.y, self.z, self.w)
        self.assertEqual(a + q, Quaternion(self.x + re(a), self.y + im(a), self.z, self.w))
        self.assertEqual(1 + q, Quaternion(1 + self.x, self.y, self.z, self.w))
        self.assertEqual(I + q, Quaternion(self.x, 1 + self.y, self.z, self.w))
        self.assertEqual(b + q, Quaternion(self.x + b, self.y, self.z, self.w))
        self.assertEqual(c + q, Add(c, Quaternion(self.x, self.y, self.z, self.w), evaluate=False))
        self.assertEqual(q * c, Mul(Quaternion(self.x, self.y, self.z, self.w), c, evaluate=False))
        self.assertEqual(c * q, Mul(c, Quaternion(self.x, self.y, self.z, self.w), evaluate=False))

        self.assertEqual(-q, Quaternion(-self.x, -self.y, -self.z, -self.w))

        q1 = Quaternion(3 + 4*I, 2 + 5*I, 0, 7 + 8*I, real_field = False)
        q2 = Quaternion(1, 4, 7, 8)

        self.assertEqual(q1 + (2 + 3*I), Quaternion(5 + 7*I, 2 + 5*I, 0, 7 + 8*I))
        self.assertEqual(q2 + (2 + 3*I), Quaternion(3, 7, 7, 8))
        self.assertEqual(q1 * (2 + 3*I), Quaternion((2 + 3*I)*(3 + 4*I), (2 + 3*I)*(2 + 5*I), 0, (2 + 3*I)*(7 + 8*I)))
        self.assertEqual(q2 * (2 + 3*I), Quaternion(-10, 11, 38, -5))

    def test_quaternion_functions(self):
        q = Quaternion(self.x, self.y, self.z, self.w)
        q1 = Quaternion(1, 2, 3, 4)
        q0 = Quaternion(0, 0, 0, 0)

        self.assertEqual(conjugate(q), Quaternion(self.x, -self.y, -self.z, -self.w))
        self.assertEqual(q.norm(), sqrt(self.w**2 + self.x**2 + self.y**2 + self.z**2))
        self.assertEqual(q.normalize(), Quaternion(self.x, self.y, self.z, self.w) / sqrt(self.w**2 + self.x**2 + self.y**2 + self.z**2))
        self.assertEqual(q.inverse(), Quaternion(self.x, -self.y, -self.z, -self.w) / (self.w**2 + self.x**2 + self.y**2 + self.z**2))
        with self.assertRaises(ValueError):
            q0.inverse()
        self.assertEqual(q.pow(2), Quaternion(-self.w**2 + self.x**2 - self.y**2 - self.z**2, 2*self.x*self.y, 2*self.x*self.z, 2*self.w*self.x))
        self.assertEqual(q1.pow(-2), Quaternion(-S(7)/225, -S(1)/225, -S(1)/150, -S(2)/225))
        self.assertEqual(q1.pow(-0.5), NotImplemented)

        self.assertEqual(q1.exp(), Quaternion(E * cos(sqrt(29)),
                   2 * sqrt(29) * E * sin(sqrt(29)) / 29,
                   3 * sqrt(29) * E * sin(sqrt(29)) / 29,
                   4 * sqrt(29) * E * sin(sqrt(29)) / 29))
        self.assertEqual(q1._ln(), Quaternion(log(sqrt(30)),
                   2 * sqrt(29) * acos(sqrt(30)/30) / 29,
                   3 * sqrt(29) * acos(sqrt(30)/30) / 29,
                   4 * sqrt(29) * acos(sqrt(30)/30) / 29))

        self.assertEqual(q1.pow_cos_sin(2), Quaternion(30 * cos(2 * acos(sqrt(30)/30)),
                   60 * sqrt(29) * sin(2 * acos(sqrt(30)/30)) / 29,
                   90 * sqrt(29) * sin(2 * acos(sqrt(30)/30)) / 29,
                   120 * sqrt(29) * sin(2 * acos(sqrt(30)/30)) / 29))

        self.assertEqual(diff(Quaternion(self.x, self.x, self.x, self.x), self.x), Quaternion(1, 1, 1, 1))

        self.assertEqual(integrate(Quaternion(self.x, self.x, self.x, self.x), self.x),
                         Quaternion(self.x**2 / 2, self.x**2 / 2, self.x**2 / 2, self.x**2 / 2))

        self.assertEqual(Quaternion.rotate_point((1, 1, 1), q1), (1 / 5, 1, 7 / 5))

    def test_quaternion_conversions(self):
        q1 = Quaternion(1, 2, 3, 4)

        self.assertEqual(q1.to_axis_angle(), ((2 * sqrt(29)/29,
                                       3 * sqrt(29)/29,
                                       4 * sqrt(29)/29),
                                       2 * acos(sqrt(30)/30)))

        self.assertEqual(q1.to_rotation_matrix(), Matrix([[-S(2)/3, S(2)/15, S(11)/15],
                                         [S(2)/3, -S(1)/3, S(14)/15],
                                         [S(1)/3, S(2)/3, S(2)/15]]))

if __name__ == '__main__':
    unittest.main()
