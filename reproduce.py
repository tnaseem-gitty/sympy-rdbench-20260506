from sympy import S
from sympy.stats import *

print(cdf(Arcsin("x", 0, 3))(1))
print(cdf(Dagum("x", S(1)/3, S(1)/5, 2))(3))
print(cdf(Erlang("x", 1, 1))(1))
print(cdf(Frechet("x", S(4)/3, 1, 2))(3))
print(cdf(Gamma("x", 0.1, 2))(3))
print(cdf(GammaInverse("x", S(5)/7, 2))(3))
print(cdf(Kumaraswamy("x", S(1)/123, 5))(S(1)/3))
print(cdf(Laplace("x", 2, 3))(5))
print(cdf(Logistic("x", 1, 0.1))(2))
print(cdf(Nakagami("x", S(7)/3, 1))(2))
print(cdf(StudentT("x", 10))(2))
print(cdf(UniformSum("x", 5))(2))

print("Script completed successfully, no errors.")
