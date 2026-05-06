from sympy.combinatorics import *
from sympy.combinatorics.homomorphisms import homomorphism

D3 = DihedralGroup(3)
T = homomorphism(D3, D3, D3.generators, D3.generators)

print("Script completed successfully, no errors.")
