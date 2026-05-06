from sympy import Mod, lambdify, symbols, expand
import inspect

def test_lambdify(expr, x_val, y_val):
    print(f"Testing expression: {expr}")
    
    print("\nWith default modules:")
    f = lambdify([x, y], expr)
    print(f"Result: {f(x_val, y_val)}")
    print("Source code:")
    print(inspect.getsource(f))
    
    print("\nWith modules=[]:")
    g = lambdify([x, y], expr, modules=[])
    print(f"Result: {g(x_val, y_val)}")
    print("Source code:")
    print(inspect.getsource(g))
    
    print("\n" + "="*50 + "\n")

x, y = symbols('x y')

# Test cases
test_lambdify(-Mod(x, y), 3, 7)
test_lambdify(2*Mod(x, y), 3, 7)
test_lambdify(x*Mod(x, y), 3, 7)
test_lambdify(expand(x*Mod(x, y)), 3, 7)

print("Script completed successfully.")

x, y = symbols('x y')

# Test cases
test_lambdify(-Mod(x, y), 3, 7)
test_lambdify(2*Mod(x, y), 3, 7)
test_lambdify(x*Mod(x, y), 3, 7)
test_lambdify(expand(x*Mod(x, y)), 3, 7)

print("Script completed successfully.")

x, y = symbols('x y')

# Test cases
test_lambdify(-Mod(x, y), 3, 7)
test_lambdify(2*Mod(x, y), 3, 7)
test_lambdify(x*Mod(x, y), 3, 7)
test_lambdify(expand(x*Mod(x, y)), 3, 7)

print("Script completed successfully.")
