from sympy import *
from sympy.abc import n, k

def qpochhammer(a, q, n):
    return Product(1 - a * q**k, (k, 0, n-1))

print("Evaluating the product:")
p = Product(n + 1 / 2**k, (k, 0, n-1))
print("Product object:", p)
p_evaluated = p.eval_product_n_plus_half_pow()
print("Evaluated product:", p_evaluated)

print("\nSimplified expression:")
print(simplify(p_evaluated))

for test_n in [2, 3, 4]:
    print(f"\nTesting for n={test_n}:")
    result = p_evaluated.subs(n, test_n)
    print(f"Computed value: {result}")
    
    expected = Mul(*[test_n + 1/2**i for i in range(test_n)])
    print(f"Expected value: {expected}")
    
    print(f"Are they equal? {simplify(result - expected) == 0}")

print("\nUsing q-Pochhammer symbol:")
q_pochhammer_result = qpochhammer(S.Half, S.Half, n).doit()
print(q_pochhammer_result)

print("\nComparing with q-Pochhammer:")
print(f"Are they equal? {simplify(p_evaluated - q_pochhammer_result) == 0}")

print("\nScript completed successfully, no errors.")
